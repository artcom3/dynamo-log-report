Analyze the Apache-style access log at `/app/access.log` and write the summary as
a JSON object to `/app/report.json`.

Success criteria:

1. `/app/report.json` must contain a valid JSON object with exactly the keys
   `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` must be an integer equal to the number of non-empty request
   records in the log.
3. `unique_ips` must be an integer equal to the number of distinct client IP
   addresses in the log.
4. `top_path` must be a string containing the request path that occurs most often
   in the log.
