from flask import Flask, render_template #Flask 임포트

app=Flask(__name__)  #애플리케이션 객체생성

@app.route('/')  #(라우팅)경로를 설정
def hello():  #뷰 함수 정의
    return render_template('index.html')
    #return '<h1>안녕 내 홈페이지에 온걸 환영해</h1>'  #간단한 HTML 반환

if __name__ == '__main__':  #메인모듈로 실행될 때
    app.run(debug=True) 


