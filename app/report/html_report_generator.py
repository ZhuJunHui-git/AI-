import os
from datetime import datetime


class HTMLReportGenerator:

    def generate(self, results):

        os.makedirs("config", exist_ok=True)

        html_file = "config/report.html"

        html = f"""
<!DOCTYPE html>
<html>

<head>

<meta charset="utf-8">

<title>AI自动化测试报告</title>

<style>

body{{
    margin:0;
    padding:30px;
    font-family:"Microsoft YaHei";
    background:#f5f7fb;
}}

.header{{
    background:white;
    padding:20px;
    border-radius:15px;
    margin-bottom:20px;
    box-shadow:0 4px 20px rgba(0,0,0,0.08);
}}

.title{{
    font-size:32px;
    font-weight:bold;
}}

.time{{
    color:#666;
    margin-top:10px;
}}

.summary{{
    display:flex;
    gap:20px;
    margin-top:20px;
}}

.summary-card{{
    flex:1;
    background:#fafafa;
    padding:15px;
    border-radius:12px;
    text-align:center;
}}

.summary-value{{
    font-size:30px;
    font-weight:bold;
}}

.pass-color{{
    color:#52c41a;
}}

.fail-color{{
    color:#ff4d4f;
}}

.progress-container{{
    margin-top:20px;
}}

.progress{{
    width:100%;
    height:30px;
    background:#e8e8e8;
    border-radius:20px;
    overflow:hidden;
}}

.progress-bar{{
    width:0%;
    height:100%;
    background:#1677ff;
    color:white;
    text-align:center;
    line-height:30px;
    transition:0.5s;
}}

.card{{
    background:white;
    border-radius:15px;
    margin-bottom:20px;
    padding:20px;
    box-shadow:0 4px 20px rgba(0,0,0,0.08);
}}

.keyword{{
    font-size:24px;
    font-weight:bold;
}}

.pass{{
    color:#52c41a;
    font-weight:bold;
}}

.fail{{
    color:#ff4d4f;
    font-weight:bold;
}}

.detail-btn{{
    margin-top:10px;
    border:none;
    background:#1677ff;
    color:white;
    padding:8px 15px;
    border-radius:8px;
    cursor:pointer;
}}

.detail-content{{
    display:none;
    margin-top:15px;
}}

.tag{{
    display:inline-block;
    background:#f0f2f5;
    margin:4px;
    padding:4px 10px;
    border-radius:8px;
    font-size:13px;
}}

.preview{{
    width:350px;
    border-radius:10px;
    cursor:pointer;
    transition:0.3s;
}}

.preview:hover{{
    transform:scale(1.03);
}}

.modal{{
    display:none;
    position:fixed;
    z-index:9999;
    left:0;
    top:0;
    width:100%;
    height:100%;
    background:rgba(0,0,0,0.9);
}}

.modal img{{
    max-width:90%;
    max-height:90%;
    display:block;
    margin:auto;
    margin-top:2%;
}}

.close{{
    position:absolute;
    right:30px;
    top:20px;
    font-size:40px;
    color:white;
    cursor:pointer;
}}

</style>

</head>

<body>
"""

        total = len(results)

        passed = sum(
            1 for item in results
            if "PASS" in item.get("result", "")
        )

        failed = total - passed

        html += f"""
<div class="header">

<div class="title">
🚀 AI自动化测试报告
</div>

<div class="time">
生成时间：{datetime.now()}
</div>

<div class="summary">

<div class="summary-card">
<div>总用例</div>
<div class="summary-value">{total}</div>
</div>

<div class="summary-card">
<div>通过</div>
<div class="summary-value pass-color">
{passed}
</div>
</div>

<div class="summary-card">
<div>失败</div>
<div class="summary-value fail-color">
{failed}
</div>
</div>

</div>

<div class="progress-container">

<h3>测试进度</h3>

<div class="progress">
<div
id="progressBar"
class="progress-bar">
100%
</div>
</div>

</div>

</div>
"""

        for idx, item in enumerate(results):

            keyword = item.get("keyword", "")
            result = item.get("result", "")
            screenshot = item.get("screenshot", "")

            color_class = (
                "pass"
                if "PASS" in result
                else "fail"
            )

            detail_id = f"detail_{idx}"

            html += f"""
<div class="card">

<div class="keyword">
🔍 {keyword}
</div>

<p class="{color_class}">
{result}
</p>

<button
class="detail-btn"
onclick="toggleDetail('{detail_id}')">

查看详情

</button>

<div
id="{detail_id}"
class="detail-content">
"""

            if item.get("ocr_texts"):

                html += """
<h4>OCR识别结果</h4>
"""

                for text in item["ocr_texts"][:50]:

                    clean_text = (
                        str(text)
                        .replace("<", "")
                        .replace(">", "")
                    )

                    if clean_text.strip():

                        html += f"""
<span class="tag">
{clean_text}
</span>
"""

            if screenshot:

                html += f"""
<h4>搜索结果截图</h4>

<img
class="preview"
src="/{screenshot}"
onclick="showImage(this.src)"
>
"""

            html += """
</div>
</div>
"""

        html += """
<div id="modal" class="modal">

<span
class="close"
onclick="closeImage()">

×

</span>

<img id="bigImage">

</div>

<script>

function toggleDetail(id){

    let div =
        document.getElementById(id);

    if(div.style.display==="block"){

        div.style.display="none";

    }else{

        div.style.display="block";
    }
}

function showImage(src){

    document.getElementById(
        "modal"
    ).style.display="block";

    document.getElementById(
        "bigImage"
    ).src=src;
}

function closeImage(){

    document.getElementById(
        "modal"
    ).style.display="none";
}

</script>

</body>

</html>
"""

        with open(
            html_file,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(html)

        print(
            f"HTML报告生成成功: {html_file}"
        )