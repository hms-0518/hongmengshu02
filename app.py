# codex实训Web项目
from flask import Flask

app = Flask(__name__)

# 网页首页
@app.route('/')
def index():
    return "<h1>Codex实训部署成功</h1><p>实训人：hms 软件24-2</p>"

if __name__ == "__main__":
    # host=0.0.0.0 允许外网访问，port=3000是Railway默认转发端口
    app.run(host="0.0.0.0", port=3000)
