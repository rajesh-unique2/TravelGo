from __future__ import annotations

import uuid
import importlib
import os
from datetime import datetime
from decimal import Decimal
from typing import Any, Dict, List


def get_seed_plans_data() -> List[Dict[str, Any]]:
    """Return default TravelGo plans used for DynamoDB seeding."""
    return [
        {
            "plan_id": str(uuid.uuid4()),
            "name": "Parisian Romance",
            "destination": "Paris, France",
            "source": "Any City",
            "duration": "5 Days / 4 Nights",
            "price": 1200,
            "category": "culture",
            "budget": "premium",
            "max_travelers": 6,
            "rating": 4.9,
            "icon": "🗼",
            "image_url": "https://images.unsplash.com/photo-1431274172761-fca41d930114?auto=format&fit=crop&w=1200&q=80",
            "highlights": ["Eiffel Tower", "Louvre Museum", "Seine River Cruise", "Montmartre"],
            "includes": ["Hotel", "Breakfast", "City Tour", "Airport Transfer"],
            "image_emoji": "🇫🇷"
        },
        {
            "plan_id": str(uuid.uuid4()),
            "name": "Tropical Bali Escape",
            "destination": "Bali, Indonesia",
            "source": "Any City",
            "duration": "7 Days / 6 Nights",
            "price": 950,
            "category": "beach",
            "budget": "moderate",
            "max_travelers": 8,
            "rating": 4.8,
            "icon": "🏝️",
            "image_url": "https://images.unsplash.com/photo-1537996194471-e657df975ab4?auto=format&fit=crop&w=1200&q=80",
            "highlights": ["Ubud Terraces", "Tanah Lot Temple", "Kuta Beach", "Monkey Forest"],
            "includes": ["Resort Stay", "All Meals", "Spa Treatment", "Guided Tour"],
            "image_emoji": "🌴"
        },
        {
            "plan_id": str(uuid.uuid4()),
            "name": "Tokyo Adventure",
            "destination": "Tokyo, Japan",
            "source": "Any City",
            "duration": "6 Days / 5 Nights",
            "price": 1500,
            "category": "culture",
            "budget": "premium",
            "max_travelers": 4,
            "rating": 4.7,
            "icon": "🎌",
            "image_url": "https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?auto=format&fit=crop&w=1200&q=80",
            "highlights": ["Shibuya Crossing", "Mt. Fuji Day Trip", "Akihabara", "Tsukiji Market"],
            "includes": ["Hotel", "Breakfast", "JR Rail Pass", "Airport Transfer"],
            "image_emoji": "🇯🇵"
        },
        {
            "plan_id": str(uuid.uuid4()),
            "name": "Dubai Luxury Experience",
            "destination": "Dubai, UAE",
            "source": "Any City",
            "duration": "5 Days / 4 Nights",
            "price": 2200,
            "category": "adventure",
            "budget": "luxury",
            "max_travelers": 4,
            "rating": 4.9,
            "icon": "🌆",
            "image_url": "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?auto=format&fit=crop&w=1200&q=80",
            "highlights": ["Burj Khalifa", "Desert Safari", "Dubai Mall", "Palm Jumeirah"],
            "includes": ["5-Star Hotel", "All Meals", "Desert Safari", "Yacht Tour"],
            "image_emoji": "🇦🇪"
        },
        {
            "plan_id": str(uuid.uuid4()),
            "name": "Swiss Alps Retreat",
            "destination": "Interlaken, Switzerland",
            "source": "Any City",
            "duration": "4 Days / 3 Nights",
            "price": 1800,
            "category": "mountains",
            "budget": "premium",
            "max_travelers": 6,
            "rating": 4.8,
            "icon": "⛰️",
            "image_url": "https://images.unsplash.com/photo-1508261305437-4f24efc34d50?auto=format&fit=crop&w=1200&q=80",
            "highlights": ["Jungfraujoch", "Paragliding", "Lake Thun", "Grindelwald"],
            "includes": ["Chalet Stay", "Breakfast & Dinner", "Ski Pass", "Train Pass"],
            "image_emoji": "🇨🇭"
        },
        {
            "plan_id": str(uuid.uuid4()),
            "name": "Barcelona Beach & Culture",
            "destination": "Barcelona, Spain",
            "source": "Any City",
            "duration": "5 Days / 4 Nights",
            "price": 780,
            "category": "beach",
            "budget": "moderate",
            "max_travelers": 8,
            "rating": 4.6,
            "icon": "🏖️",
            "image_url": "https://images.unsplash.com/photo-1539037116277-4db20889f2d4?auto=format&fit=crop&w=1200&q=80",
            "highlights": ["Sagrada Familia", "La Rambla", "Park Guell", "Barceloneta Beach"],
            "includes": ["Hotel", "Breakfast", "City Pass", "Tapas Tour"],
            "image_emoji": "🇪🇸"
        },
        {
            "plan_id": str(uuid.uuid4()),
            "name": "Budget Bangkok Explorer",
            "destination": "Bangkok, Thailand",
            "source": "Any City",
            "duration": "5 Days / 4 Nights",
            "price": 450,
            "category": "food",
            "budget": "budget",
            "max_travelers": 10,
            "rating": 4.5,
            "icon": "🛕",
            "image_url": "https://images.unsplash.com/photo-1563492065599-3520f775eeed?auto=format&fit=crop&w=1200&q=80",
            "highlights": ["Grand Palace", "Floating Markets", "Street Food Tour", "Wat Pho"],
            "includes": ["Hostel", "Breakfast", "Tuk-Tuk Tour", "Street Food Walk"],
            "image_emoji": "🇹🇭"
        },
        {
            "plan_id": str(uuid.uuid4()),
            "name": "Maldives Paradise",
            "destination": "Maldives",
            "source": "Any City",
            "duration": "6 Days / 5 Nights",
            "price": 3200,
            "category": "beach",
            "budget": "luxury",
            "max_travelers": 2,
            "rating": 5.0,
            "icon": "🏝️",
            "image_url": "https://images.unsplash.com/photo-1514282401047-d79a71a590e8?auto=format&fit=crop&w=1200&q=80",
            "highlights": ["Overwater Villa", "Snorkeling", "Sunset Cruise", "Underwater Restaurant"],
            "includes": ["Overwater Bungalow", "All-inclusive", "Water Sports", "Spa"],
            "image_emoji": "🇲🇻"
        },
        {
            "plan_id": str(uuid.uuid4()),
            "name": "New York City Buzz",
            "destination": "New York, USA",
            "source": "Any City",
            "duration": "4 Days / 3 Nights",
            "price": 1100,
            "category": "culture",
            "budget": "moderate",
            "max_travelers": 6,
            "rating": 4.7,
            "icon": "🗽",
            "image_url": "https://images.unsplash.com/photo-1485871981521-5b1fd3805eee?auto=format&fit=crop&w=1200&q=80",
            "highlights": ["Statue of Liberty", "Central Park", "Times Square", "Broadway Show"],
            "includes": ["Hotel", "Breakfast", "CityPASS", "Airport Shuttle"],
            "image_emoji": "🇺🇸"
        },
        {
            "plan_id": str(uuid.uuid4()),
            "name": "Himalayan Trek",
            "destination": "Nepal",
            "source": "Any City",
            "duration": "8 Days / 7 Nights",
            "price": 600,
            "category": "mountains",
            "budget": "budget",
            "max_travelers": 12,
            "rating": 4.6,
            "icon": "🏔️",
            "image_url": "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?auto=format&fit=crop&w=1200&q=80",
            "highlights": ["Annapurna Base Camp", "Pokhara", "Kathmandu Valley", "Sunrise at Poon Hill"],
            "includes": ["Lodge Stay", "All Meals on Trek", "Guide & Porter", "Permits"],
            "image_emoji": "🇳🇵"
        },
        {
            "plan_id": str(uuid.uuid4()),
            "name": "Royal Rajasthan Road Trip",
            "destination": "Jaipur to Jaisalmer, India",
            "source": "Delhi",
            "duration": "6 Days / 5 Nights",
            "price": 42000,
            "category": "adventure",
            "budget": "moderate",
            "max_travelers": 5,
            "rating": 4.7,
            "icon": "🚗",
            "image_url": "https://images.unsplash.com/photo-1544620347-c4fd4a3d5957?auto=format&fit=crop&w=1200&q=80",
            "highlights": ["Jaipur Forts", "Pushkar", "Jodhpur Blue City", "Jaisalmer Dunes"],
            "includes": ["SUV Rental", "Hotel Stay", "Driver", "Fuel"],
            "image_emoji": "🇮🇳"
        },
        {
            "plan_id": str(uuid.uuid4()),
            "name": "India Rail Explorer",
            "destination": "Delhi, Agra, Varanasi, Kolkata",
            "source": "Delhi",
            "duration": "7 Days / 6 Nights",
            "price": 36000,
            "category": "culture",
            "budget": "budget",
            "max_travelers": 6,
            "rating": 4.6,
            "icon": "🚆",
            "image_url": "https://images.unsplash.com/photo-1474487548417-781cb71495f3?auto=format&fit=crop&w=1200&q=80",
            "highlights": ["Taj Mahal", "Ganga Aarti", "Howrah Bridge", "Local Cuisine"],
            "includes": ["Train Tickets", "Hotel", "Breakfast", "Guided Tours"],
            "image_emoji": "🇮🇳"
        }
    ]


def _to_decimal(value: Any) -> Any:
    if isinstance(value, list):
        return [_to_decimal(item) for item in value]
    if isinstance(value, dict):
        return {key: _to_decimal(val) for key, val in value.items()}
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, bool):
        return value
    if isinstance(value, float):
        return Decimal(str(value))
    if isinstance(value, int):
        return Decimal(value)
    return value


def _build_dynamodb_resource(region_name: str, endpoint_url: str | None = None) -> Any:
    boto3 = importlib.import_module("boto3")
    endpoint = endpoint_url or os.getenv("DYNAMODB_ENDPOINT_URL")
    region = os.getenv("AWS_REGION", region_name)

    resource_kwargs: Dict[str, Any] = {"service_name": "dynamodb", "region_name": region}
    if endpoint:
        resource_kwargs["endpoint_url"] = endpoint
    if os.getenv("AWS_ACCESS_KEY_ID"):
        resource_kwargs["aws_access_key_id"] = os.getenv("AWS_ACCESS_KEY_ID")
    if os.getenv("AWS_SECRET_ACCESS_KEY"):
        resource_kwargs["aws_secret_access_key"] = os.getenv("AWS_SECRET_ACCESS_KEY")
    if os.getenv("AWS_SESSION_TOKEN"):
        resource_kwargs["aws_session_token"] = os.getenv("AWS_SESSION_TOKEN")

    return boto3.resource(**resource_kwargs)


def _normalize_mongo_doc(document: Dict[str, Any]) -> Dict[str, Any]:
    item = dict(document)
    # DynamoDB tables in this project do not use Mongo's ObjectId field.
    item.pop("_id", None)
    return _to_decimal(item)


def _dynamodb_full_count(table: Any) -> int:
    total = 0
    scan_kwargs: Dict[str, Any] = {"Select": "COUNT"}
    while True:
        response = table.scan(**scan_kwargs)
        total += int(response.get("Count", 0))
        if "LastEvaluatedKey" not in response:
            break
        scan_kwargs["ExclusiveStartKey"] = response["LastEvaluatedKey"]
    return total


def seed_plans_to_dynamodb(
    table_name: str = "plans",
    region_name: str = "ap-south-1",
    endpoint_url: str | None = None,
    force: bool = False,
) -> Dict[str, Any]:
    """
    Seed TravelGo plans into DynamoDB.

    Requirements:
    - DynamoDB table exists
    - Primary key includes `plan_id` (String)

    Args:
        table_name: DynamoDB table name for plans.
        region_name: AWS region where table exists.
        endpoint_url: Optional DynamoDB endpoint URL (for local DynamoDB/testing).
        force: If False, seeding is skipped when table already has data.

    Returns:
        Summary dict with inserted/skipped counts.
    """
    try:
        boto3 = importlib.import_module("boto3")
    except ModuleNotFoundError:
        return {
            "status": "error",
            "error": "boto3 is not installed. Run: pip install boto3",
            "table": table_name,
        }

    endpoint = endpoint_url or os.getenv("DYNAMODB_ENDPOINT_URL")
    region = os.getenv("AWS_REGION", region_name)

    has_static_credentials = bool(os.getenv("AWS_ACCESS_KEY_ID") and os.getenv("AWS_SECRET_ACCESS_KEY"))
    has_profile = bool(os.getenv("AWS_PROFILE"))
    if not endpoint and not has_static_credentials and not has_profile:
        return {
            "status": "skipped",
            "reason": "dynamodb not configured (set DYNAMODB_ENDPOINT_URL or AWS credentials)",
            "inserted": 0,
            "skipped": 0,
            "table": table_name,
        }

    resource_kwargs: Dict[str, Any] = {"service_name": "dynamodb", "region_name": region}
    if endpoint:
        resource_kwargs["endpoint_url"] = endpoint
    if os.getenv("AWS_ACCESS_KEY_ID"):
        resource_kwargs["aws_access_key_id"] = os.getenv("AWS_ACCESS_KEY_ID")
    if os.getenv("AWS_SECRET_ACCESS_KEY"):
        resource_kwargs["aws_secret_access_key"] = os.getenv("AWS_SECRET_ACCESS_KEY")
    if os.getenv("AWS_SESSION_TOKEN"):
        resource_kwargs["aws_session_token"] = os.getenv("AWS_SESSION_TOKEN")

    dynamodb = boto3.resource(**resource_kwargs)
    table = dynamodb.Table(table_name)

    try:
        if not force:
            existing_count = table.scan(Select="COUNT", Limit=1).get("Count", 0)
            if existing_count > 0:
                return {
                    "status": "skipped",
                    "reason": "table already has data",
                    "inserted": 0,
                    "skipped": 0,
                    "table": table_name,
                }

        plans = get_seed_plans_data()
        inserted = 0
        skipped = 0

        # Store same plan names once (idempotent by plan name).
        existing_names = set()
        scan_kwargs = {
            "ProjectionExpression": "#n",
            "ExpressionAttributeNames": {"#n": "name"},
        }
        while True:
            result = table.scan(**scan_kwargs)
            for item in result.get("Items", []):
                name = item.get("name")
                if name:
                    existing_names.add(name)
            if "LastEvaluatedKey" not in result:
                break
            scan_kwargs["ExclusiveStartKey"] = result["LastEvaluatedKey"]

        for plan in plans:
            if plan["name"] in existing_names:
                skipped += 1
                continue

            table.put_item(Item=_to_decimal(plan))
            inserted += 1

        return {
            "status": "success",
            "inserted": inserted,
            "skipped": skipped,
            "table": table_name,
        }

    except Exception as exc:
        return {
            "status": "error",
            "error": str(exc),
            "table": table_name,
        }


def push_offline_catalog_to_dynamodb(
    plans_table: str = "plans",
    hotels_table: str = "hotels",
    flights_table: str = "flights",
    vehicles_table: str = "vehicles",
    region_name: str = "ap-south-1",
    endpoint_url: str | None = None,
) -> Dict[str, Any]:
    """Push complete offline TravelGo catalog into DynamoDB tables."""
    try:
        boto3 = importlib.import_module("boto3")
    except ModuleNotFoundError:
        return {
            "status": "error",
            "error": "boto3 is not installed. Run: pip install boto3",
        }

    # Local import avoids circular import at module load time.
    from database.offline_catalog import get_offline_travel_catalog

    try:
        region = os.getenv("AWS_REGION", region_name)
        dynamodb = _build_dynamodb_resource(region_name=region_name, endpoint_url=endpoint_url)
        tables = {
            "plans": dynamodb.Table(plans_table),
            "hotels": dynamodb.Table(hotels_table),
            "flights": dynamodb.Table(flights_table),
            "vehicles": dynamodb.Table(vehicles_table),
        }

        payload = get_offline_travel_catalog()
        summary: Dict[str, Any] = {
            "status": "success",
            "region": region,
            "tables": {
                "plans": plans_table,
                "hotels": hotels_table,
                "flights": flights_table,
                "vehicles": vehicles_table,
            },
            "inserted": {
                "plans": 0,
                "hotels": 0,
                "flights": 0,
                "vehicles": 0,
            },
        }

        key_fields = {
            "plans": "plan_id",
            "hotels": "id",
            "flights": "id",
            "vehicles": "id",
        }

        for collection_name in ["plans", "hotels", "flights", "vehicles"]:
            table = tables[collection_name]
            key_name = key_fields[collection_name]
            for item in payload.get(collection_name, []):
                if key_name not in item:
                    continue

                table.put_item(Item=_to_decimal(item))
                summary["inserted"][collection_name] += 1

        return summary
    except Exception as exc:
        return {
            "status": "error",
            "error": str(exc),
        }


def migrate_mongodb_to_dynamodb(
    mongodb_uri: str,
    mongodb_db_name: str,
    collection_table_map: Dict[str, str] | None = None,
    region_name: str = "ap-south-1",
    endpoint_url: str | None = None,
) -> Dict[str, Any]:
    """Copy all records from MongoDB collections into mapped DynamoDB tables."""
    try:
        pymongo = importlib.import_module("pymongo")
    except ModuleNotFoundError:
        return {"status": "error", "error": "pymongo is not installed. Run: pip install pymongo"}

    default_map = {
        "users": "users",
        "bookings": "bookings",
        "plans": "plans",
        "hotels": "hotels",
        "flights": "flights",
        "vehicles": "vehicles",
        "reviews": "reviews",
        "wishlist": "wishlist",
    }
    table_map = collection_table_map or default_map

    try:
        mongo_client = pymongo.MongoClient(mongodb_uri, serverSelectionTimeoutMS=3000)
        mongo_db = mongo_client[mongodb_db_name]
        dynamodb = _build_dynamodb_resource(region_name=region_name, endpoint_url=endpoint_url)

        summary: Dict[str, Any] = {
            "status": "success",
            "mongodb_db": mongodb_db_name,
            "region": os.getenv("AWS_REGION", region_name),
            "tables": table_map,
            "copied": {},
            "errors": {},
        }

        for collection_name, table_name in table_map.items():
            copied_count = 0
            table = dynamodb.Table(table_name)
            try:
                for doc in mongo_db[collection_name].find({}, {"_id": False}):
                    table.put_item(Item=_normalize_mongo_doc(doc))
                    copied_count += 1
                summary["copied"][collection_name] = copied_count
            except Exception as exc:
                summary["errors"][collection_name] = str(exc)
                summary["copied"][collection_name] = copied_count

        if summary["errors"]:
            summary["status"] = "partial"

        return summary
    except Exception as exc:
        return {"status": "error", "error": str(exc)}


def verify_mongodb_to_dynamodb_counts(
    mongodb_uri: str,
    mongodb_db_name: str,
    collection_table_map: Dict[str, str] | None = None,
    region_name: str = "ap-south-1",
    endpoint_url: str | None = None,
) -> Dict[str, Any]:
    """Verify source MongoDB counts match target DynamoDB counts table-by-table."""
    try:
        pymongo = importlib.import_module("pymongo")
    except ModuleNotFoundError:
        return {"status": "error", "error": "pymongo is not installed. Run: pip install pymongo"}

    default_map = {
        "users": "users",
        "bookings": "bookings",
        "plans": "plans",
        "hotels": "hotels",
        "flights": "flights",
        "vehicles": "vehicles",
        "reviews": "reviews",
        "wishlist": "wishlist",
    }
    table_map = collection_table_map or default_map

    try:
        mongo_client = pymongo.MongoClient(mongodb_uri, serverSelectionTimeoutMS=3000)
        mongo_db = mongo_client[mongodb_db_name]
        dynamodb = _build_dynamodb_resource(region_name=region_name, endpoint_url=endpoint_url)

        report: Dict[str, Any] = {
            "status": "success",
            "all_matched": True,
            "details": {},
        }

        for collection_name, table_name in table_map.items():
            mongo_count = int(mongo_db[collection_name].count_documents({}))
            ddb_count = _dynamodb_full_count(dynamodb.Table(table_name))
            matched = mongo_count == ddb_count
            if not matched:
                report["all_matched"] = False

            report["details"][collection_name] = {
                "table": table_name,
                "mongodb_count": mongo_count,
                "dynamodb_count": ddb_count,
                "matched": matched,
            }

        return report
    except Exception as exc:
        return {"status": "error", "error": str(exc)}


if __name__ == "__main__":
    summary = seed_plans_to_dynamodb(table_name="plans", region_name="ap-south-1", force=False)
    print(summary)
