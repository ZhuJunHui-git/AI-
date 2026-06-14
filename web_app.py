import os
import threading
from flask import Flask, render_template, jsonify, send_from_directory, send_file

from app.ai.case_generator import CaseGenerator
from run_full_test import run_full_test

app = Flask(__name__)

# =========================
# 全局状态
# =========================
generated_keywords = []

task_status = {
    "state": "等待开始",          # idle / running / finished / error
    "progress": 0,
    "current_index": 0,
    "current_keyword": "",
    "total": 0
}

REPORT_FILE = "config/report.html"


# =========================
# 首页
# =========================
@app.route("/")
def index():
    return render_template("index.html")


# =========================
# 状态接口（前端轮询）
# =========================
@app.route("/status")
def get_status():
    return jsonify({
        "state": task_status["state"],
        "progress": task_status["progress"],
        "current_index": task_status["current_index"],
        "current_keyword": task_status["current_keyword"],
        "total": task_status["total"],
        "keywords": generated_keywords
    })


# =========================
# 清除数据（彻底重置）
# =========================
@app.route("/clear")
def clear_data():
    global generated_keywords, task_status

    generated_keywords = []

    task_status.update({
        "state": "等待开始",
        "progress": 0,
        "current_index": 0,
        "current_keyword": "",
        "total": 0
    })

    # 清空旧报告
    os.makedirs("config", exist_ok=True)
    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write("<h2>暂无测试报告</h2>")

    return jsonify({"success": True})


# =========================
# 生成关键词（AI）
# =========================
@app.route("/generate")
def generate():

    global generated_keywords

    try:

        generator = CaseGenerator()

        generated_keywords = (
            generator.generate_keywords(5)
        )

        print(
            "生成结果:",
            generated_keywords,
            type(generated_keywords)
        )

        return jsonify({
            "success": True,
            "keywords": generated_keywords
        })

    except Exception as e:

        print(e)

        return jsonify({
            "success": False,
            "msg": str(e)
        })


# =========================
# 后台线程执行函数
# =========================
def run_task(keywords_copy):
    global task_status

    try:
        task_status["state"] = "测试执行中"

        task_status["total"] = len(keywords_copy)

        run_full_test(
            keywords_copy,
            task_status
        )

        task_status["state"] = "测试完成"
        task_status["progress"] = 100

    except Exception as e:
        task_status["state"] = "测试失败"
        print("run_task error:", e)


# =========================
# 开始测试（核心）
# =========================
@app.route("/start")
def start_test():
    global generated_keywords, task_status

    if not generated_keywords:
        return jsonify({
            "success": False,
            "msg": "请先生成关键词"
        })

    if task_status["state"] == "running":
        return jsonify({
            "success": False,
            "msg": "测试正在运行"
        })

    # ⭐关键：必须 copy（避免线程污染）
    keywords_copy = generated_keywords.copy()

    # 初始化状态
    task_status["state"] = "等待开始"
    task_status["progress"] = 0
    task_status["current_index"] = 0
    task_status["current_keyword"] = ""
    task_status["total"] = len(keywords_copy)

    # ⭐后台线程启动（你问的就在这里）
    threading.Thread(
        target=run_task,
        args=(keywords_copy,),
        daemon=True
    ).start()

    return jsonify({"success": True})


# =========================
# HTML报告
# =========================
@app.route("/report")
def report():
    if not os.path.exists(REPORT_FILE):
        return "报告不存在"

    return send_file(
        REPORT_FILE,
        mimetype="text/html",
    )


# =========================
# 静态截图访问
# =========================
@app.route('/screenshots/<path:filename>')
def screenshots(filename):
    return send_from_directory("screenshots", filename)


# =========================
# 启动
# =========================
if __name__ == "__main__":
    task_status["state"] = "等待开始"
    app.run(debug=True)