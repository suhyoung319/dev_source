# LUXE - Premium Beauty & Cosmetics Website

Apple 웹사이트 디자인을 참고하여 제작한 프리미엄 화장품 브랜드 웹사이트입니다.

## 📋 프로젝트 개요

이 프로젝트는 Apple의 미니멀하고 세련된 디자인 철학을 화장품 브랜드 웹사이트에 적용한 반응형 웹사이트입니다. 순수 HTML, CSS, JavaScript만을 사용하여 구현되었습니다.

## ✨ 주요 특징

### 디자인
- **미니멀 디자인**: Apple 스타일의 깔끔하고 모던한 UI/UX
- **반응형 레이아웃**: 모바일, 태블릿, 데스크톱 모든 디바이스 지원
- **부드러운 애니메이션**: 스크롤 기반 fade-in 효과 및 호버 인터랙션
- **블러 네비게이션**: 반투명 블러 효과가 적용된 고정 네비게이션 바

### 기술적 특징
- **순수 웹 기술**: 프레임워크 없이 HTML, CSS, JavaScript만 사용
- **성능 최적화**: 가벼운 구조로 빠른 로딩 속도
- **접근성**: 시맨틱 HTML과 적절한 alt 텍스트 사용

## 📁 프로젝트 구조

```
vibe01/
│
├── index.html          # 메인 HTML 파일
├── style.css           # 스타일시트
├── script.js           # JavaScript 인터랙션
├── README.md           # 프로젝트 문서
│
└── images/             # 이미지 폴더
    ├── imgi_124_111040000099_01.png
    ├── imgi_126_131170000573_01.png
    ├── imgi_128_001211000006_01.jpg
    ├── imgi_230_001281000089_01.jpg
    ├── imgi_24_110090000518_01.png
    ├── imgi_302_d3517795f34547e4bde4ca875eae17f1.jpg
    ├── imgi_305_1cc342ef76eb4f0d84aa438714dd562b.jpg
    ├── imgi_307_f4eed02fe09f496c80e2dbd051ad1dbc.jpg
    ├── imgi_347_111170002650_01.jpg
    ├── imgi_348_111170002325_01.jpg
    ├── imgi_426_111070000601_01.png
    ├── imgi_428_181030000003_01.jpg
    ├── imgi_429_181030000049_01.jpg
    ├── imgi_431_181030000002_01.jpg
    └── imgi_432_110030000014_01.png
```

## 🎨 페이지 구성

### 1. 네비게이션 바
- 고정 위치 네비게이션 (Fixed Navigation)
- 반투명 블러 효과 (Backdrop Filter)
- 스크롤 시 배경색 변화 애니메이션
- 모바일 반응형 햄버거 메뉴

### 2. 히어로 섹션 (Hero Section)
- 메인 브랜드 타이틀: "LUXE Radiance Collection"
- 브랜드 메시지 3가지
- CTA 버튼 2개 (Learn more, Shop now)
- **이미지 캐러셀**: 5개의 제품 이미지를 자동으로 순환하는 캐러셀
  - 이전/다음 버튼으로 수동 제어 가능
  - 하단 인디케이터로 직접 이동 가능
  - 자동 재생 (5초 간격)
  - 마우스 호버 시 자동 재생 일시정지
  - 모바일 터치 스와이프 지원

### 3. 신제품 섹션 (Feature Section)
- 신제품 소개: "Essential Glow Serum"
- 제품 설명 및 링크
- 제품 이미지

### 4. 제품 그리드 (Products Grid)
- 13개의 제품 카드 (반응형 그리드 레이아웃)
- 각 제품별 이미지, 이름, 설명
- 호버 시 카드 상승 및 이미지 확대 효과
- 제품 목록:
  - Hydrating Cream
  - Matte Lipstick
  - Luminous Foundation
  - Eye Palette
  - Rose Perfume
  - Vitamin C Serum
  - Mascara Pro
  - Face Mask Set
  - Highlighter Duo
  - Essence Toner
  - Cleansing Oil
  - Eye Cream
  - Sunscreen

### 5. 컨텐츠 섹션
- 브랜드 메시지: "Beauty Made Simple"
- 브랜드 철학 소개 섹션

### 6. 뉴스레터 섹션
- 이메일 구독 폼
- 구독 기능 (JavaScript 처리)

### 7. 푸터 (Footer)
- 4개의 주요 링크 섹션
  - Shop and Learn
  - Account
  - About LUXE
  - Values
- 저작권 및 법적 링크

## 🛠️ 사용된 기술

### HTML
- 시맨틱 HTML5 태그
- 접근성을 고려한 구조

### CSS
- Flexbox 및 Grid 레이아웃
- CSS 변수 및 그라데이션
- Backdrop Filter (블러 효과)
- 반응형 미디어 쿼리
- CSS 애니메이션 및 트랜지션

### JavaScript
- 모바일 메뉴 토글
- 스크롤 이벤트 처리
- Intersection Observer API (스크롤 애니메이션)
- 부드러운 스크롤 (Smooth Scroll)
- 뉴스레터 폼 처리
- **히어로 캐러셀 기능**: 자동 재생, 버튼 제어, 인디케이터, 터치 스와이프 지원

## 🚀 사용 방법

1. **프로젝트 클론 또는 다운로드**
   ```bash
   # 저장소를 클론하거나 파일을 다운로드합니다
   ```

2. **로컬 서버 실행** (선택사항)
   ```bash
   # Python 3 사용 시
   python -m http.server 8000
   
   # Node.js http-server 사용 시
   npx http-server
   
   # 또는 Live Server 확장 프로그램 사용 (VS Code)
   ```

3. **브라우저에서 열기**
   - `index.html` 파일을 직접 브라우저에서 열기
   - 또는 로컬 서버 주소로 접속 (예: `http://localhost:8000`)

## 📱 반응형 디자인

- **데스크톱**: 1200px 이상 - 풀 그리드 레이아웃
- **태블릿**: 768px ~ 1199px - 적응형 그리드
- **모바일**: 768px 미만 - 단일 컬럼 레이아웃, 햄버거 메뉴

## 🎯 주요 기능

### 인터랙티브 요소
- ✅ 스크롤 애니메이션 (Fade-in)
- ✅ 제품 카드 호버 효과
- ✅ 네비게이션 바 스크롤 반응
- ✅ 부드러운 페이지 스크롤
- ✅ 모바일 햄버거 메뉴
- ✅ 이미지 호버 확대 효과
- ✅ **히어로 섹션 이미지 캐러셀** (자동 재생, 버튼 제어, 인디케이터, 터치 스와이프)

### 사용자 경험
- ✅ 빠른 로딩 속도
- ✅ 직관적인 네비게이션
- ✅ 명확한 CTA 버튼
- ✅ 접근성 고려

## 🖼️ 이미지 사용

- 총 **15개의 이미지**가 `images/` 폴더에 포함되어 있습니다
- 모든 이미지는 적절한 위치에 배치되었습니다:
  - **히어로 섹션 캐러셀**: 5개 (자동 순환)
  - 신제품 섹션: 1개
  - 제품 그리드: 13개

### 이미지 최적화 팁
- 필요시 이미지 파일 크기 최적화 권장
- WebP 형식으로 변환 시 성능 향상 가능
- Lazy loading 구현 시 추가 최적화 가능

## 🎨 커스터마이징

### 색상 변경
`style.css` 파일에서 주요 색상 변수를 수정할 수 있습니다:
- **배경 색상**: `#FCBFB7` (연한 핑크/살구색) - 전체 배경 및 섹션 배경에 적용
- Primary Color: `#007aff` (파란색)
- Text Color: `#1d1d1f` (거의 검은색)
- Secondary Text: `#86868b` (회색)

### 배경 색상 팔레트
현재 적용된 배경 색상:
- 메인 배경: `#FCBFB7`
- 히어로 섹션: `#FCBFB7` → `#FDD5CE` (그라데이션)
- 피처/뉴스레터 섹션: `#FDD5CE`
- 푸터: `#F4A99F`
- 제품 카드: `#F5F1ED` (대비를 위한 밝은 톤)

### 폰트 변경
현재 Apple 시스템 폰트를 사용하고 있습니다:
```css
font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
```

### 제품 추가/수정
`index.html`의 제품 그리드 섹션에서 제품 카드를 추가하거나 수정할 수 있습니다.

### 캐러셀 이미지 변경
`index.html`의 히어로 섹션에서 `.carousel-slide` 요소를 추가하거나 수정하여 캐러셀 이미지를 변경할 수 있습니다. `script.js`의 `autoPlayDelay` 값을 수정하여 자동 재생 간격을 조절할 수 있습니다.

## 📝 최근 업데이트 (2025)

### v1.1 - 배경 색상 및 캐러셀 기능 추가
- ✅ 배경 색상을 `#FCBFB7` (연한 핑크/살구색)로 변경
- ✅ 전체 섹션에 조화로운 색상 팔레트 적용
- ✅ 히어로 섹션에 이미지 캐러셀 기능 추가
  - 5개의 제품 이미지 자동 순환
  - 이전/다음 버튼 제어
  - 하단 인디케이터로 직접 이동
  - 자동 재생 (5초 간격, 호버 시 일시정지)
  - 모바일 터치 스와이프 지원

## 📝 향후 개선 사항

- [ ] 이미지 Lazy Loading 구현
- [ ] 제품 상세 페이지 연결
- [ ] 장바구니 기능 구현
- [ ] 검색 기능 추가
- [ ] 다국어 지원
- [ ] 다크 모드 지원

## 📄 라이선스

이 프로젝트는 교육 및 포트폴리오 목적으로 제작되었습니다.

## 👨‍💻 개발 정보

- **디자인 참고**: Apple 웹사이트
- **제작일**: 2025
- **기술 스택**: HTML5, CSS3, JavaScript (Vanilla)

---

**LUXE** - Premium Beauty & Cosmetics  
*Discover your inner glow. Illuminate your beauty. Shine brighter every day.*
