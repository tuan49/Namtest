from flask import Flask, render_template, request
app = Flask(__name__)
# HÀM TÍNH GIAI THỪA
def giaithua(n):
    s = 1
    for i in range(1, n + 1):
        s *= i
    return s
# anh kiểm tra bên file code anh chỗ này là thấy
@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        try:
            n = int(request.form.get("an"))  # lấy dữ liệu từ form
            result = giaithua(n)             # gọi hàm giai thừa
        except:
            result = "Lỗi nhập dữ liệu!"
    return render_template("index.html", result=result)
if __name__ == "__main__":
    app.run(debug=True)
