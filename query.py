def get_high_reviews(collection) -> list:
    """
    Queries the MongoDB collection for reviews with Rating > 3, sorted by ReviewDate descending.
    
    Args:
        collection: A PyMongo collection object.
        
    Returns:
        list: A list of review dictionaries.
    """
    # TODO: Implement query and sort
    return []

if __name__ == "__main__":
    print("Run pytest to test your logic!")
