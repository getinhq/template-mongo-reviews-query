# Create and Query a MongoDB Reviews Collection

## Objective
Insert and query documents in MongoDB using PyMongo.

## Task
1. Write a Python function `get_high_reviews(collection)` that receives a PyMongo collection object.
2. The collection contains review documents with fields like `{"Rating": 4, "Comment": "Great!", "ReviewDate": "2025-03-10"}`.
3. Your function must query the collection to retrieve all reviews with a `Rating` greater than 3.
4. Sort the results by `ReviewDate` in descending order.
5. Return the result as a list of dictionaries.

## Instructions
1. Implement your logic in `query.py`.
2. The autograder will populate an in-memory MongoDB collection using `mongomock`, pass it to your function, and verify the output list.
