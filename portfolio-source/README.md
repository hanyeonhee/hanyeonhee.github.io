# 한연희 PM 포트폴리오 편집 원본

2027.01.01 전면 검수 및 파란색 디자인 반영, 총 19쪽.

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

주요 페이지: 교육 상품·플랫폼 2쪽, 모집 분석 3–6쪽, 채널 운영 7–8쪽, 컨퍼런스 9쪽,
뉴스레터 10쪽, 구름 교육·공공사업 11–12쪽, 해커톤 13–14쪽,
결제 UX 15쪽, LLM 연구 16쪽, 기타 프로젝트 17–19쪽.
