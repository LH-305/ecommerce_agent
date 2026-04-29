from flask import Flask, render_template_string, request, jsonify
from agents import CustomerServiceAgent, OperationAgent

app = Flask(__name__)

# 初始化多Agent
cs_agent = CustomerServiceAgent()
op_agent = OperationAgent()

# Web界面（极简版）
HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>多Agent电商智能客服与运营助手</title>
    <style>
        body{max-width:800px;margin:20px auto;font-family:微软雅黑}
        .box{padding:15px;border-radius:8px;margin:10px 0}
        .chat{background:#f5f5f5}
        .operate{background:#e8f4f8}
        input{width:70%;padding:10px;font-size:16px}
        button{padding:10px 20px;background:#0099ff;color:white;border:none;border-radius:5px}
    </style>
</head>
<body>
    <h2>🛒 多Agent电商智能客服与运营助手</h2>

    <div class="chat box">
        <h3>💬 智能客服</h3>
        <div id="answer" style="padding:10px;background:white;border-radius:5px;min-height:60px"></div>
        <br>
        <input type="text" id="question" placeholder="输入问题：商品、订单、物流、售后...">
        <button onclick="ask()">发送</button>
    </div>

    <div class="operate box">
        <h3>📊 运营分析</h3>
        <div id="report" style="padding:10px;background:white;border-radius:5px;min-height:120px"></div>
        <button onclick="analysis()">生成运营报告</button>
    </div>

    <script>
        async function ask() {
            let q = document.getElementById("question").value;
            let res = await fetch("/chat", {
                method:"POST",
                headers:{"Content-Type":"application/json"},
                body:JSON.stringify({question:q})
            });
            let data = await res.json();
            document.getElementById("answer").innerText = data.answer;
        }

        async function analysis() {
            let res = await fetch("/analysis");
            let data = await res.json();
            document.getElementById("report").innerText = data.report;
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML)

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    question = data.get("question", "")
    answer = cs_agent.answer(question)
    return jsonify({"answer": answer})

@app.route('/analysis')
def analysis():
    report = op_agent.analyze()
    return jsonify({"report": report})

if __name__ == '__main__':
    print("✅ 多Agent电商智能客服系统启动成功！")
    print("👉 访问地址：http://127.0.0.1:5000")
    app.run(host='127.0.0.1', port=5000, debug=True)