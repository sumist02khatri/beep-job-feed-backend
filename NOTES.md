# Notes

- Fixed experience parsing to use the lowest number in a range, so 0-2 and 1-3 year jobs are classified correctly.
- Made city alias normalization case-insensitive.
- Made duplicate detection case-insensitive and whitespace-tolerant.
- Added `search()` with city, role, and fresher filters.
- Added a FastAPI GET `/jobs` endpoint.
- Sorted search results by posting date, newest first.
- Kept the original tests unchanged.
- Used FastAPI and Uvicorn for the backend API.
- Did not build the frontend because I chose the Backend track.
- Deployed on Render for api docs :- https://beep-job-feed-backend-f846.onrender.com/docs