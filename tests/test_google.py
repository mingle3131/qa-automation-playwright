from playwright.sync_api import sync_playwright
#PlayWright 라이브러리 안에 있는 sync_playwright 기능 가져오겠다.
#sync_api: 순서대로 한줄씩 실행
#async_api: 비동기 방식으로 실행


def test_google():
    with sync_playwright() as p:
        #자동화 도구를 열고 그 상자를 p라고 부를게.
        #파이썬에서의 with는 사용 후 정리까지 자동으로 해주는 구조
        browser = p.chromium.launch(headless=False)
        #크롬 브라우저 실행하고 그 객체를 browser에 저장
        #haedless=False: 브라우저 화면을 백그라운드에서 실행
        #-> False로 하면 화면 보임.


        page = browser.new_page()
        #방금 연 브라우저 안에서 새 탭을 만들고 page 변수에 저장.

        page.goto("https://google.com")
        #지정한 주소로 이동
        print(page.title())
        #현재 페이지의 제목을 가져와라.
        page.wait_for_timeout(3000)
        browser.close()

test_google()