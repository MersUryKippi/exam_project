class MetricsMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.total_requests = 0
        self.status_2xx = 0
        self.status_4xx = 0
        self.status_5xx = 0
        self.count_since_log = 0

    def __call__(self, request):
        response = self.get_response(request)
        
        self.total_requests += 1
        self.count_since_log += 1
        
        code = response.status_code
        if 200 <= code < 300:
            self.status_2xx += 1
        elif 400 <= code < 500:
            self.status_4xx += 1
        elif 500 <= code < 600:
            self.status_5xx += 1

        if self.count_since_log >= 5:
            self._log()
            self.count_since_log = 0

        return response

    def _log(self):
        msg = (
            f"\n=== METRICS ===\n"
            f"Total: {self.total_requests}\n"
            f"2xx: {self.status_2xx} | 4xx: {self.status_4xx} | 5xx: {self.status_5xx}\n"
            f"===============\n"
        )
        print(msg)
        with open('metrics.log', 'a') as f:
            f.write(msg)