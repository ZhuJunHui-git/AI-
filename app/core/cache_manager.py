import json
import os


class CacheManager:

    CACHE_FILE = "config/search_box.json"

    def __init__(self):

        os.makedirs(
            "config",
            exist_ok=True
        )

    def save_search_box(self, x, y):

        data = {
            "x": x,
            "y": y
        }

        with open(
            self.CACHE_FILE,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                ensure_ascii=False,
                indent=4
            )

    def get_search_box(self):

        if not os.path.exists(
            self.CACHE_FILE
        ):
            return None

        with open(
            self.CACHE_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)