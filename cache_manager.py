import json
import os


class CacheManager:

    def __init__(self):

        self.config_file = "config.json"

        if not os.path.exists(self.config_file):

            with open(
                self.config_file,
                "w",
                encoding="utf-8"
            ) as f:

                json.dump(
                    {"search_box": None},
                    f,
                    ensure_ascii=False,
                    indent=4
                )

    def get_search_box(self):

        with open(
            self.config_file,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

        return data.get("search_box")

    def save_search_box(self, x, y):

        with open(
            self.config_file,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

        data["search_box"] = {
            "x": x,
            "y": y
        }

        with open(
            self.config_file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                ensure_ascii=False,
                indent=4
            )