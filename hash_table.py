from typing import Any, List, Tuple, Optional
import random

class UniversalHash:
    def __init__(self, m: int, p: int = 2_147_483_647):
        self.m = m
        self.p = p
        self.a = random.randint(1, p - 1)
        self.b = random.randint(0, p - 1)

    def call(self, x: int) -> int:
        if not isinstance(x, int):
            x = hash(x)
        x = x & 0x7fffffff
        return ((self.a * x + self.b) % self.p) % self.m

class HashTableChaining:
    def __init__(self, initial_capacity: int = 8, load_factor_threshold: float = 0.75):
        self.m = max(4, initial_capacity)
        self.n = 0
        self.buckets: List[List[Tuple[Any, Any]]] = [[] for _ in range(self.m)]
        self.hash = UniversalHash(self.m)
        self.lf_threshold = load_factor_threshold

    def index(self, key: Any) -> int:
        return self.hash(key)

    def resize(self, new_m: int):
        old_items = []
        for bucket in self.buckets:
            old_items.extend(bucket)
        self.m = max(4, new_m)
        self.buckets = [[] for _ in range(self.m)]
        self.hash = UniversalHash(self.m)
        self.n = 0
        for k, v in old_items:
            self.insert(k, v)

    def check_resize(self):
        if self.n / self.m > self.lf_threshold:
            self.resize(self.m * 2)
        elif self.m > 8 and self.n / self.m < 0.25:
            self.resize(self.m // 2)

    def insert(self, key: Any, value: Any) -> None:
        idx = self.index(key)
        bucket = self.buckets[idx]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self.n += 1
        self.check_resize()

    def search(self, key: Any) -> Optional[Any]:
        idx = self.index(key)
        bucket = self.buckets[idx]
        for k, v in bucket:
            if k == key:
                return v
        return None

    def delete(self, key: Any) -> bool:
        idx = self.index(key)
        bucket = self.buckets[idx]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self.n -= 1
                self.check_resize()
                return True
        return False

    def len(self):
        return self.n
