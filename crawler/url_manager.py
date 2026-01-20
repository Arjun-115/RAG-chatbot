class URLManager:
    def __init__(self, base_url):
        self.visited = set()
        self.queue = [base_url]

    def has_urls(self):
        return len(self.queue) > 0

    def get_next_url(self):
        url = self.queue.pop(0)
        self.visited.add(url)
        return url

    def add_urls(self, urls):
        for url in urls:
            if url not in self.visited and url not in self.queue:
                self.queue.append(url)
