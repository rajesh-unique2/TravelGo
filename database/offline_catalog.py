from __future__ import annotations

from typing import Any, Dict, List

from .dynamodb_seed import get_seed_plans_data


def get_offline_hotels(destination: str = "", price_range: str = "moderate") -> List[Dict[str, Any]]:
    hotels = [
        {
            "id": "hotel-luxury-palace-paris",
            "name": "Luxury Palace Hotel",
            "destination": "Paris",
            "price": "INR 20,750",
            "rating": "4.8",
            "image_url": "https://images.unsplash.com/photo-1445019980597-93fa8acb246c?auto=format&fit=crop&w=1200&q=80",
            "beds": "1 King Bed",
            "amenities": "WiFi, Pool, Spa, Restaurant",
            "budget": "premium",
        },
        {
            "id": "hotel-ocean-view-maldives",
            "name": "Ocean View Resort",
            "destination": "Maldives",
            "price": "INR 14,940",
            "rating": "4.9",
            "image_url": "https://images.unsplash.com/photo-1571003123894-1f0594d2b5d9?auto=format&fit=crop&w=1200&q=80",
            "beds": "1 Double Bed",
            "amenities": "Beach Access, Water Sports, WiFi",
            "budget": "luxury",
        },
        {
            "id": "hotel-mountain-lodge-swiss",
            "name": "Mountain Lodge",
            "destination": "Swiss Alps",
            "price": "INR 12,450",
            "rating": "4.7",
            "image_url": "https://images.unsplash.com/photo-1512918728675-ed5a9ecdebfd?auto=format&fit=crop&w=1200&q=80",
            "beds": "2 Single Beds",
            "amenities": "Mountain View, Fireplace, Restaurant",
            "budget": "moderate",
        },
        {
            "id": "hotel-city-center-tokyo",
            "name": "City Center Inn",
            "destination": "Tokyo",
            "price": "INR 9,960",
            "rating": "4.6",
            "image_url": "https://images.unsplash.com/photo-1551882547-ff40c63fe5fa?auto=format&fit=crop&w=1200&q=80",
            "beds": "1 Twin Bed",
            "amenities": "WiFi, Restaurant, Business Center",
            "budget": "budget",
        },
    ]

    filtered = hotels
    if destination.strip():
        needle = destination.strip().lower()
        filtered = [item for item in filtered if needle in item.get("destination", "").lower()]

    if price_range.strip():
        budget = price_range.strip().lower()
        if budget in {"budget", "moderate", "premium", "luxury"}:
            filtered = [item for item in filtered if item.get("budget", "").lower() == budget]

    return filtered


def get_offline_flights(from_city: str = "", to_city: str = "") -> List[Dict[str, Any]]:
    origin = from_city.strip() or "New York"
    destination = to_city.strip() or "London"

    return [
        {
            "id": "flight-sky-airlines-1030",
            "airline": "Sky Airlines",
            "from": origin,
            "to": destination,
            "departure": "10:30 AM",
            "arrival": "11:00 PM",
            "duration": "7h 30m",
            "price": "INR 37,350",
            "seats": "145",
            "rating": "4.5",
            "stops": "Non-stop",
        },
        {
            "id": "flight-global-airways-1415",
            "airline": "Global Airways",
            "from": origin,
            "to": destination,
            "departure": "2:15 PM",
            "arrival": "1:45 AM",
            "duration": "7h 30m",
            "price": "INR 31,540",
            "seats": "89",
            "rating": "4.3",
            "stops": "Non-stop",
        },
        {
            "id": "flight-premium-air-1800",
            "airline": "Premium Air",
            "from": origin,
            "to": destination,
            "departure": "6:00 PM",
            "arrival": "5:30 AM",
            "duration": "7h 30m",
            "price": "INR 43,160",
            "seats": "220",
            "rating": "4.8",
            "stops": "Non-stop",
        },
    ]


def get_offline_vehicles() -> List[Dict[str, Any]]:
    return [
        {
            "id": "toyota-corolla",
            "name": "Toyota Corolla",
            "type": "Economy",
            "price": "INR 2,905",
            "price_per_day": "INR 2,905",
            "image_url": "https://images.unsplash.com/photo-1552519507-da3b142c6e3d?auto=format&fit=crop&w=1200&q=80",
            "transmission": "Automatic",
            "passengers": "5",
            "luggage": "2 bags",
            "fuel": "Petrol",
            "rating": "4.7",
            "mileage": "Unlimited",
            "description": "A practical city sedan with excellent fuel efficiency and smooth handling.",
            "features": ["Air Conditioning", "ABS Brakes", "Bluetooth Audio", "USB Charging"],
            "insurance": "Full coverage",
            "cancellation": "Free cancellation up to 24 hours",
            "pickup_locations": ["Airport", "City Center", "Railway Station"],
            "reviews": [
                {"user": "John D.", "rating": "5", "text": "Very clean and easy to drive in city traffic."},
                {"user": "Sarah M.", "rating": "4", "text": "Great value and smooth pickup process."},
            ],
        },
        {
            "id": "bmw-3-series",
            "name": "BMW 3 Series",
            "type": "Luxury",
            "price": "INR 7,055",
            "price_per_day": "INR 7,055",
            "image_url": "https://images.unsplash.com/photo-1616455579100-2ceaa4eb2d37?auto=format&fit=crop&w=1200&q=80",
            "transmission": "Automatic",
            "passengers": "5",
            "luggage": "3 bags",
            "fuel": "Petrol",
            "rating": "4.9",
            "mileage": "Unlimited",
            "description": "A sporty luxury sedan with premium interiors and refined ride quality.",
            "features": ["Leather Seats", "Sunroof", "Cruise Control", "Lane Assist"],
            "insurance": "Premium coverage",
            "cancellation": "Free cancellation up to 48 hours",
            "pickup_locations": ["Airport", "Downtown", "Business District"],
            "reviews": [
                {"user": "Alex T.", "rating": "5", "text": "Excellent condition and fantastic drive quality."},
                {"user": "Priya K.", "rating": "5", "text": "Perfect for a premium city and highway trip."},
            ],
        },
        {
            "id": "honda-crv",
            "name": "Honda CR-V",
            "type": "SUV",
            "price": "INR 5,810",
            "price_per_day": "INR 5,810",
            "image_url": "https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?auto=format&fit=crop&w=1200&q=80",
            "transmission": "Automatic",
            "passengers": "7",
            "luggage": "4 bags",
            "fuel": "Petrol",
            "rating": "4.8",
            "mileage": "Unlimited",
            "description": "A family-friendly SUV with roomy seating and strong highway comfort.",
            "features": ["7-Seater", "Rear AC", "Cargo Space", "Reverse Camera"],
            "insurance": "Comprehensive coverage",
            "cancellation": "Free cancellation up to 24 hours",
            "pickup_locations": ["Airport", "City Center", "Resort Pickup"],
            "reviews": [
                {"user": "Kabir V.", "rating": "5", "text": "Perfect SUV for a family road trip."},
                {"user": "Maya L.", "rating": "4", "text": "Spacious and easy to handle."},
            ],
        },
        {
            "id": "volvo-9400-bus",
            "name": "Volvo 9400 Intercity",
            "type": "Bus",
            "price": "INR 1,245",
            "price_per_day": "INR 1,245",
            "pricing_unit": "/seat",
            "image_url": "https://images.unsplash.com/photo-1544620347-c4fd4a3d5957?auto=format&fit=crop&w=1200&q=80",
            "transmission": "Automatic",
            "passengers": "40",
            "luggage": "15 kg per seat",
            "fuel": "Diesel",
            "rating": "4.6",
            "mileage": "Point-to-point route",
            "description": "Comfortable intercity coach with reclining seats and onboard WiFi.",
            "features": ["Recliner Seats", "Onboard WiFi", "Charging", "GPS Tracking"],
            "insurance": "Passenger travel coverage",
            "cancellation": "Free cancellation up to 12 hours",
            "pickup_locations": ["Main Bus Terminal", "Airport Bus Bay", "City Pickup Point"],
            "reviews": [
                {"user": "Rahul S.", "rating": "5", "text": "Clean bus and comfortable seats."},
                {"user": "Neha P.", "rating": "4", "text": "Smooth journey and easy booking."},
            ],
        },
        {
            "id": "vistadome-express-train",
            "name": "Vistadome Express",
            "type": "Train",
            "price": "INR 1,780",
            "price_per_day": "INR 1,780",
            "pricing_unit": "/seat",
            "image_url": "https://images.unsplash.com/photo-1474487548417-781cb71495f3?auto=format&fit=crop&w=1200&q=80",
            "transmission": "Electric",
            "passengers": "72",
            "luggage": "20 kg per seat",
            "fuel": "Electric",
            "rating": "4.8",
            "mileage": "Intercity express route",
            "description": "Premium scenic train with panoramic windows and wider seats.",
            "features": ["Panoramic Windows", "Recliner Seats", "Charging Ports", "Route Updates"],
            "insurance": "Rail passenger coverage",
            "cancellation": "Free cancellation up to 24 hours",
            "pickup_locations": ["Central Station", "North Junction", "Airport Rail Link"],
            "reviews": [
                {"user": "Karan B.", "rating": "5", "text": "Scenic and comfortable train journey."},
                {"user": "Aditi M.", "rating": "4", "text": "Excellent service and on-time arrival."},
            ],
        },
    ]


def get_offline_travel_catalog(from_city: str = "", to_city: str = "") -> Dict[str, List[Dict[str, Any]]]:
    """Single fallback object used when DynamoDB is unavailable."""
    return {
        "plans": get_seed_plans_data(),
        "hotels": get_offline_hotels(),
        "flights": get_offline_flights(from_city=from_city, to_city=to_city),
        "vehicles": get_offline_vehicles(),
    }
