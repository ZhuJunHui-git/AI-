import json
import os
from datetime import datetime

class ReportGenerator:


    REPORT_FILE = "config/report.json"

    def generate(self, results):

        os.makedirs(
            "config",
            exist_ok=True
        )

        total = len(results)

        passed = 0

        for item in results:

            if "PASS" in item["result"]:
                passed += 1

        failed = total - passed

        report = {
            "time": str(datetime.now()),
            "total": total,
            "pass": passed,
            "fail": failed,
            "details": results
        }

        with open(
            self.REPORT_FILE,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                report,
                f,
                ensure_ascii=False,
                indent=4
            )

        print(
            f"\n测试报告生成成功: {self.REPORT_FILE}"
        )

