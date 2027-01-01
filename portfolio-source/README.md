# 한연희 PM 포트폴리오 편집 원본

2027.01.01 전면 검수 및 가독성 디자인 검토안, 총 17쪽.

- `build.py`: 레이아웃·제목·본문·표·그래프 편집
- `assets/`: 슬라이드 이미지와 폰트
- `portfolio.html`: 빌드된 HTML
- `render.py`: HTML → PDF 및 북마크·페이지 수·넘침 검증

각 명령은 이 폴더에서 실행합니다.

```sh
python build.py
python render.py
```

Python Playwright, PyMuPDF 및 Chromium이 필요합니다. 필요할 경우 환경 변수 CHROMIUM_PATH에 Chromium 실행 경로를 지정합니다.

주요 페이지: 교육 상품·플랫폼 2쪽, 모집 분석 3–6쪽, 채널 운영 7쪽, 컨퍼런스 8쪽,
뉴스레터 9쪽, 구름 교육·공공사업 10–11쪽, 해커톤 12–13쪽,
결제 UX·LLM 연구 14쪽(두 독립 연구), 기타 프로젝트 15–17쪽.
