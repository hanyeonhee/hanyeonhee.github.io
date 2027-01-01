# 포트폴리오 편집 원본 및 PDF 생성

최신 공개 포트폴리오 15페이지를 기준으로 사진, 화면, 그래프 23개를 원본에서 복구했고, 편집 가능한 포트폴리오를 18페이지로 구성했습니다. 공개 PDF를 이미지로 통째로 복제한 것이 아니라 제목, 문장, 수치, 표, 링크를 HTML의 실제 텍스트로 옮긴 독립 원본입니다.

## 파일
- `portfolio.html`: 직접 편집할 원본. 제목·본문·표·페이지 순서·링크는 HTML, 스타일은 파일 내 CSS.
- `assets/`: 기존 공개 PDF에 들어 있던 시각 자료, 로컬 Pretendard 글꼴 및 라이선스, 공개 링크/이미지 목차.
- `build.py`: 처음 원본을 만들 때 사용한 스크립트. 현재 HTML을 직접 수정한 뒤에는 이를 다시 실행하면 변경이 덮어써지므로 주의하세요.
- `render.py`: HTML을 Chromium으로 렌더링하고 페이지 넘침을 확인한 뒤 PDF를 생성하고 페이지별 북마크를 추가.
- `render-resume.py`: 저장소 루트의 이력서 HTML을 PDF로 변환.

## PDF 만들기
```sh
python -m pip install playwright pymupdf
python -m playwright install chromium
python portfolio-source/render.py
cp portfolio-source/portfolio.pdf portfolio.pdf
python portfolio-source/render-resume.py
```

이미 설치된 Chrome/Chromium을 사용한다면 각 스크립트를 실행하기 전에 `CHROMIUM_PATH=/실제/실행파일/경로` 환경 변수를 지정하세요. 생성한 PDF의 페이지 수, 글자 겹침, 링크를 검토하고 PDF만 업데이트하지 말고 편집 원본과 함께 커밋하세요.

## 페이지 대응표
기존 1~4 → 새 1~4; 기존 5 → 5~6; 6 → 7; 7 → 8~9; 8 → 10; 9 → 11; 10 → 12; 11 → 13; 12 → 14; 13 → 15; 14 → 16; 15 → 17~18.
이력서의 모집 프로젝트 링크는 3페이지, 광고 분석은 5페이지, 연구는 17페이지.
