from difflib import SequenceMatcher

class AIAssert:


    def similarity(
        self,
        a,
        b
    ):
        return SequenceMatcher(
            None,
            a,
            b
        ).ratio()

    def assert_search_result(
        self,
        keyword,
        ocr_texts
    ):

        for text in ocr_texts:

            if keyword in text:
                return f"PASS\n{text}"

            score = self.similarity(
                keyword,
                text
            )

            if score > 0.7:
                return (
                    f"PASS\n"
                    f"模糊匹配成功\n"
                    f"{text}"
                )

        return "FAIL"

