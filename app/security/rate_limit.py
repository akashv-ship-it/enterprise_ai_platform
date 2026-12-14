import time
from collections import defaultdict
from fastapi import Request, HTTPException


class RateLimiter:

    def __init__(self, max_requests=20, window=60):
        self.max_requests = max_requests
        self.window = window
        self.requests = defaultdict(list)
        self.last_cleanup = time.monotonic()

    def check(self, request: Request):

        current_time = time.monotonic()

        client_ip = (
            request.client.host
            if request.client
            else "unknown"
        )

        # Periodically clean expired IP entries
        if current_time - self.last_cleanup >= self.window:

            for ip in list(self.requests.keys()):

                self.requests[ip] = [
                    timestamp
                    for timestamp in self.requests[ip]
                    if current_time - timestamp < self.window
                ]

                if not self.requests[ip]:
                    del self.requests[ip]

            self.last_cleanup = current_time

        # Clean current IP requests
        self.requests[client_ip] = [
            timestamp
            for timestamp in self.requests[client_ip]
            if current_time - timestamp < self.window
        ]

        if len(self.requests[client_ip]) >= self.max_requests:
            raise HTTPException(
                status_code=429,
                detail="Too many requests. Try again later."
            )

        self.requests[client_ip].append(current_time)