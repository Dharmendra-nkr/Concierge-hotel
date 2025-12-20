from datetime import date
from typing import Optional, List

from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import text

from .db import get_db

app = FastAPI(title="Marvis Backend API")

# ===========================
# CORS (allow frontend to call backend)
# ===========================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # later you can restrict: ["http://localhost:5173"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===========================
# BASIC ROUTES
# ===========================
@app.get("/")
def root():
    return {"message": "Marvis backend running", "db": "CL_ConcDB"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/health/db")
def db_health(db: Session = Depends(get_db)):
    # SQLAlchemy 2.x needs text()
    result = db.execute(text("SELECT 1")).scalar()
    return {"db": "connected", "result": result}


# ===========================
# ROOM TYPES
# ===========================
@app.get("/room-types")
def get_room_types(db: Session = Depends(get_db)):
    """
    Returns all room types for The Grand Meridian Resort.
    """
    resort_row = db.execute(
        text(
            """
            SELECT resort_id
            FROM resorts
            WHERE lower(name) = lower(:name)
            LIMIT 1
            """
        ),
        {"name": "The Grand Meridian Resort"},
    ).first()

    if not resort_row:
        raise HTTPException(status_code=404, detail="Resort not found")

    resort_id = resort_row.resort_id

    rows = db.execute(
        text(
            """
            SELECT room_type_id, code, name, description, capacity, base_rate, amenities
            FROM room_types
            WHERE resort_id = :resort_id
            ORDER BY code
            """
        ),
        {"resort_id": resort_id},
    ).fetchall()

    room_types = []
    for r in rows:
        room_types.append(
            {
                "room_type_id": str(r.room_type_id),
                "code": r.code,
                "name": r.name,
                "description": r.description,
                "capacity": r.capacity,
                "base_rate": float(r.base_rate) if r.base_rate is not None else None,
                "amenities": r.amenities,
            }
        )

    return {
        "resort_id": str(resort_id),
        "resort_name": "The Grand Meridian Resort",
        "room_types": room_types,
    }


# ===========================
# ROOMS LIST
# ===========================
@app.get("/rooms")
def get_rooms(
    room_type_code: Optional[str] = Query(None),
    status: Optional[str] = Query(None, description="available, occupied, cleaning..."),
    db: Session = Depends(get_db),
):
    """
    List rooms in The Grand Meridian Resort, with optional filters.
    """
    sql = """
        SELECT
            rm.room_id,
            rm.room_number,
            rm.status,
            rm.current_rate,
            rm.features,
            rt.code AS room_type_code,
            rt.name AS room_type_name,
            rt.capacity
        FROM rooms rm
        JOIN room_types rt ON rm.room_type_id = rt.room_type_id
        JOIN resorts r ON r.resort_id = rm.resort_id
        WHERE lower(r.name) = lower(:resort_name)
    """

    params = {"resort_name": "The Grand Meridian Resort"}

    if room_type_code:
        sql += " AND rt.code = :room_type_code"
        params["room_type_code"] = room_type_code

    if status:
        sql += " AND rm.status = :status"
        params["status"] = status

    sql += " ORDER BY rt.code, rm.room_number"

    rows = db.execute(text(sql), params).fetchall()

    rooms = []
    for r in rows:
        rooms.append(
            {
                "room_id": str(r.room_id),
                "room_number": r.room_number,
                "status": r.status,
                "rate": float(r.current_rate) if r.current_rate is not None else None,
                "features": r.features,
                "room_type_code": r.room_type_code,
                "room_type_name": r.room_type_name,
                "capacity": r.capacity,
            }
        )

    return {"rooms": rooms, "count": len(rooms)}


# ===========================
# AVAILABLE ROOMS
# ===========================
@app.get("/available-rooms")
def available_rooms(
    checkin: date = Query(..., description="Check-in date (YYYY-MM-DD)"),
    checkout: date = Query(..., description="Check-out date (YYYY-MM-DD)"),
    guests: int = Query(1, ge=1),
    room_type_code: Optional[str] = Query(
        None, description="Filter by type (e.g. DELUXE, SUITE)"
    ),
    db: Session = Depends(get_db),
):
    """
    Rooms that are NOT booked between [checkin, checkout).
    Uses reservations + reservation_rooms for conflict detection.
    """
    if checkout <= checkin:
        raise HTTPException(
            status_code=400, detail="checkout must be after checkin"
        )

    sql = """
        SELECT
            rm.room_id,
            rm.room_number,
            rm.status,
            rm.current_rate,
            rm.features,
            rt.code AS room_type_code,
            rt.name AS room_type_name,
            rt.capacity
        FROM rooms rm
        JOIN room_types rt ON rm.room_type_id = rt.room_type_id
        JOIN resorts r ON rm.resort_id = r.resort_id
        WHERE lower(r.name) = lower(:resort_name)
          AND rm.status = 'available'
    """

    params = {
        "resort_name": "The Grand Meridian Resort",
        "checkin": checkin,
        "checkout": checkout,
    }

    if room_type_code:
        sql += " AND rt.code = :room_type_code"
        params["room_type_code"] = room_type_code

    sql += """
        AND NOT EXISTS (
            SELECT 1
            FROM reservation_rooms rr
            JOIN reservations res ON res.reservation_id = rr.reservation_id
            WHERE rr.room_id = rm.room_id
              AND res.status IN ('pending','confirmed','checked_in')
              AND daterange(res.checkin_date, res.checkout_date, '[)')
                  && daterange(:checkin, :checkout, '[)')
        )
        ORDER BY rt.code, rm.room_number
    """

    rows = db.execute(text(sql), params).fetchall()

    available = []
    for r in rows:
        if r.capacity is not None and guests > r.capacity:
            continue
        available.append(
            {
                "room_id": str(r.room_id),
                "room_number": r.room_number,
                "room_type_code": r.room_type_code,
                "room_type_name": r.room_type_name,
                "capacity": r.capacity,
                "rate": float(r.current_rate) if r.current_rate is not None else None,
                "features": r.features,
            }
        )

    return {
        "checkin": str(checkin),
        "checkout": str(checkout),
        "guests": guests,
        "room_type_code": room_type_code,
        "available_rooms": available,
        "available_count": len(available),
    }


# ===========================
# BOOKING
# ===========================
class BookingRequest(BaseModel):
    first_name: str
    last_name: str
    email: str
    phone: Optional[str] = None
    checkin: date
    checkout: date
    guests: int = 1
    room_type_code: str  # e.g. "DELUXE"
    special_requests: Optional[str] = None


@app.post("/book-room")
def book_room(payload: BookingRequest, db: Session = Depends(get_db)):
    """
    Creates a customer (if not exists), finds an available room,
    creates a reservation + reservation_rooms record.
    """
    if payload.checkout <= payload.checkin:
        raise HTTPException(
            status_code=400, detail="checkout must be after checkin"
        )

    # 1) find or create customer
    customer_row = db.execute(
        text(
            """
            SELECT customer_id
            FROM customers
            WHERE email_lower = lower(:email)
            LIMIT 1
            """
        ),
        {"email": payload.email},
    ).first()

    if customer_row:
        customer_id = customer_row.customer_id
    else:
        result = db.execute(
            text(
                """
                INSERT INTO customers (first_name, last_name, email, phone, created_at, updated_at)
                VALUES (:first_name, :last_name, :email, :phone, now(), now())
                RETURNING customer_id
                """
            ),
            {
                "first_name": payload.first_name,
                "last_name": payload.last_name,
                "email": payload.email,
                "phone": payload.phone,
            },
        )
        customer_id = result.scalar()

    # 2) find resort
    resort_row = db.execute(
        text(
            """
            SELECT resort_id
            FROM resorts
            WHERE lower(name) = lower(:name)
            LIMIT 1
            """
        ),
        {"name": "The Grand Meridian Resort"},
    ).first()

    if not resort_row:
        raise HTTPException(status_code=404, detail="Resort not found")

    resort_id = resort_row.resort_id

    # 3) find free room of requested type
    room_row = db.execute(
        text(
            """
            SELECT
                rm.room_id,
                rm.room_number,
                rt.base_rate
            FROM rooms rm
            JOIN room_types rt ON rm.room_type_id = rt.room_type_id
            WHERE rm.resort_id = :resort_id
              AND rt.code = :room_type_code
              AND rm.status = 'available'
              AND NOT EXISTS (
                  SELECT 1
                  FROM reservation_rooms rr
                  JOIN reservations res ON res.reservation_id = rr.reservation_id
                  WHERE rr.room_id = rm.room_id
                    AND res.status IN ('pending','confirmed','checked_in')
                    AND daterange(res.checkin_date, res.checkout_date, '[)')
                        && daterange(:checkin, :checkout, '[)')
              )
            ORDER BY rm.room_number
            LIMIT 1
            """
        ),
        {
            "resort_id": resort_id,
            "room_type_code": payload.room_type_code,
            "checkin": payload.checkin,
            "checkout": payload.checkout,
        },
    ).first()

    if not room_row:
        raise HTTPException(
            status_code=409,
            detail=f"No available {payload.room_type_code} rooms for these dates",
        )

    room_id = room_row.room_id
    room_number = room_row.room_number
    base_rate = float(room_row.base_rate) if room_row.base_rate is not None else 0.0

    nights = (payload.checkout - payload.checkin).days
    total_amount = nights * base_rate

    # 4) create reservation
    res_result = db.execute(
        text(
            """
            INSERT INTO reservations (
                customer_id, resort_id, status,
                checkin_date, checkout_date, booking_datetime,
                num_guests, special_requests, total_amount, currency, source,
                created_at, updated_at
            )
            VALUES (
                :customer_id, :resort_id, 'confirmed',
                :checkin, :checkout, now(),
                :guests, :special_requests, :total_amount, 'INR', 'web',
                now(), now()
            )
            RETURNING reservation_id
            """
        ),
        {
            "customer_id": customer_id,
            "resort_id": resort_id,
            "checkin": payload.checkin,
            "checkout": payload.checkout,
            "guests": payload.guests,
            "special_requests": payload.special_requests,
            "total_amount": total_amount,
        },
    )

    reservation_id = res_result.scalar()

    # 5) link reservation ↔ room
    db.execute(
        text(
            """
            INSERT INTO reservation_rooms (
                reservation_id, room_id, assigned, assigned_at, created_at, updated_at
            )
            VALUES (:reservation_id, :room_id, true, now(), now(), now())
            """
        ),
        {"reservation_id": reservation_id, "room_id": room_id},
    )

    db.commit()

    return {
        "status": "confirmed",
        "reservation_id": str(reservation_id),
        "customer_id": str(customer_id),
        "room_number": room_number,
        "room_type_code": payload.room_type_code,
        "checkin": str(payload.checkin),
        "checkout": str(payload.checkout),
        "nights": nights,
        "total_amount": total_amount,
        "currency": "INR",
    }


# ===========================
# RESERVATIONS: GET + CANCEL + BY CUSTOMER
# ===========================
@app.get("/reservations/{reservation_id}")
def get_reservation(reservation_id: str, db: Session = Depends(get_db)):
    """
    Get reservation details by ID.
    """
    row = db.execute(
        text(
            """
            SELECT
                res.reservation_id,
                res.checkin_date,
                res.checkout_date,
                res.status,
                res.num_guests,
                res.total_amount,
                res.currency,
                c.first_name,
                c.last_name,
                c.email,
                rm.room_number,
                rt.code AS room_type_code
            FROM reservations res
            JOIN customers c ON c.customer_id = res.customer_id
            LEFT JOIN reservation_rooms rr ON rr.reservation_id = res.reservation_id
            LEFT JOIN rooms rm ON rm.room_id = rr.room_id
            LEFT JOIN room_types rt ON rt.room_type_id = rm.room_type_id
            WHERE res.reservation_id = :reservation_id
            """
        ),
        {"reservation_id": reservation_id},
    ).first()

    if not row:
        raise HTTPException(status_code=404, detail="Reservation not found")

    return {
        "reservation_id": str(row.reservation_id),
        "status": row.status,
        "checkin": str(row.checkin_date),
        "checkout": str(row.checkout_date),
        "num_guests": row.num_guests,
        "total_amount": float(row.total_amount) if row.total_amount is not None else None,
        "currency": row.currency,
        "customer": {
            "first_name": row.first_name,
            "last_name": row.last_name,
            "email": row.email,
        },
        "room": {
            "room_number": row.room_number,
            "room_type_code": row.room_type_code,
        },
    }


@app.delete("/reservations/{reservation_id}")
def cancel_reservation(reservation_id: str, db: Session = Depends(get_db)):
    """
    Cancel a reservation (sets status to 'cancelled').
    """
    # confirm exists
    row = db.execute(
        text(
            "SELECT status FROM reservations WHERE reservation_id = :reservation_id"
        ),
        {"reservation_id": reservation_id},
    ).first()

    if not row:
        raise HTTPException(status_code=404, detail="Reservation not found")

    if row.status == "cancelled":
        return {"status": "already_cancelled", "reservation_id": reservation_id}

    db.execute(
        text(
            """
            UPDATE reservations
            SET status = 'cancelled', updated_at = now()
            WHERE reservation_id = :reservation_id
            """
        ),
        {"reservation_id": reservation_id},
    )
    db.commit()

    return {"status": "cancelled", "reservation_id": reservation_id}


@app.get("/customer-reservations")
def customer_reservations(
    email: str = Query(...),
    db: Session = Depends(get_db),
):
    """
    List reservations by customer email.
    """
    rows = db.execute(
        text(
            """
            SELECT
                res.reservation_id,
                res.checkin_date,
                res.checkout_date,
                res.status,
                res.total_amount,
                res.currency,
                rm.room_number,
                rt.code AS room_type_code
            FROM reservations res
            JOIN customers c ON c.customer_id = res.customer_id
            LEFT JOIN reservation_rooms rr ON rr.reservation_id = res.reservation_id
            LEFT JOIN rooms rm ON rm.room_id = rr.room_id
            LEFT JOIN room_types rt ON rt.room_type_id = rm.room_type_id
            WHERE c.email_lower = lower(:email)
            ORDER BY res.checkin_date
            """
        ),
        {"email": email},
    ).fetchall()

    reservations = []
    for r in rows:
        reservations.append(
            {
                "reservation_id": str(r.reservation_id),
                "status": r.status,
                "checkin": str(r.checkin_date),
                "checkout": str(r.checkout_date),
                "total_amount": float(r.total_amount) if r.total_amount is not None else None,
                "currency": r.currency,
                "room_number": r.room_number,
                "room_type_code": r.room_type_code,
            }
        )

    return {"email": email, "reservations": reservations, "count": len(reservations)}


# ===========================
# ANALYTICS (MANAGER)
# ===========================
@app.get("/analytics/occupancy")
def occupancy_analytics(
    from_date: date = Query(...),
    to_date: date = Query(...),
    db: Session = Depends(get_db),
):
    """
    Simple occupancy by room type: how many rooms are booked in date range.
    """
    if to_date <= from_date:
        raise HTTPException(
            status_code=400, detail="to_date must be after from_date"
        )

    sql = """
        SELECT
            rt.code AS room_type_code,
            rt.name AS room_type_name,
            COUNT(DISTINCT rr.room_id) AS rooms_booked
        FROM reservations res
        JOIN reservation_rooms rr ON rr.reservation_id = res.reservation_id
        JOIN rooms rm ON rm.room_id = rr.room_id
        JOIN room_types rt ON rt.room_type_id = rm.room_type_id
        JOIN resorts r ON r.resort_id = res.resort_id
        WHERE lower(r.name) = lower(:resort_name)
          AND res.status IN ('confirmed','checked_in')
          AND daterange(res.checkin_date, res.checkout_date, '[)')
              && daterange(:from_date, :to_date, '[)')
        GROUP BY rt.code, rt.name
        ORDER BY rt.code
    """

    rows = db.execute(
        text(sql),
        {
            "resort_name": "The Grand Meridian Resort",
            "from_date": from_date,
            "to_date": to_date,
        },
    ).fetchall()

    data = []
    for r in rows:
        data.append(
            {
                "room_type_code": r.room_type_code,
                "room_type_name": r.room_type_name,
                "rooms_booked": r.rooms_booked,
            }
        )

    return {
        "from_date": str(from_date),
        "to_date": str(to_date),
        "occupancy_by_room_type": data,
    }


# ===========================
# CHAT (Marvis placeholder)
# ===========================
class ChatRequest(BaseModel):
    role: str = "guest"  # "guest" or "manager"
    message: str


@app.post("/chat")
def chat_endpoint(payload: ChatRequest):
    """
    Placeholder chat endpoint.
    Later you will:
      - classify intent (FAQ / booking / modify / cancel / analytics)
      - call DB helper functions
      - call LLM with RAG + KG
    """
    return {
        "role": payload.role,
        "reply": f"(Marvis placeholder) You said: {payload.message}",
    }
