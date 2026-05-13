import pytest
from query import get_high_reviews
import mongomock

def test_get_high_reviews():
    client = mongomock.MongoClient()
    collection = client.testdb.reviews
    
    # Insert sample data
    collection.insert_many([
        {"ReviewID": 1, "Rating": 5, "Comment": "Excellent", "ReviewDate": "2025-03-10"},
        {"ReviewID": 2, "Rating": 2, "Comment": "Poor", "ReviewDate": "2025-03-11"},
        {"ReviewID": 3, "Rating": 4, "Comment": "Good", "ReviewDate": "2025-03-12"},
        {"ReviewID": 4, "Rating": 3, "Comment": "Average", "ReviewDate": "2025-03-13"},
        {"ReviewID": 5, "Rating": 4, "Comment": "Nice", "ReviewDate": "2025-03-09"},
    ])
    
    results = get_high_reviews(collection)
    
    assert isinstance(results, list), "Expected a list"
    assert len(results) == 3, f"Expected 3 reviews with Rating > 3, got {len(results)}"
    
    # Check sorting (descending by date)
    assert results[0]["ReviewID"] == 3 # 2025-03-12
    assert results[1]["ReviewID"] == 1 # 2025-03-10
    assert results[2]["ReviewID"] == 5 # 2025-03-09
