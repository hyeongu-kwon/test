# 만두팝(mandoo_pop) 인스타 계정: 이전 세션 요약

## 1. 계정 컨셉 (확정)
- **타깃:** 외국인. 한국 가족의 일상을 보여준다.
- **방식:** 실제 가족을 찍되, 얼굴을 만두 캐릭터로 가리는 캐릭터형 계정이다.
  - 정보형 계정보다 캐릭터형이 팬을 만든다. 정보는 상황 끝에 문화 설명 한 줄로만 넣는다.
- **소재:** 주로 주말에 아이와 보내는 일상이다. 따로 시간을 내지 않고 생활하면서 찍는다.

## 2. 콘텐츠 운영 방식
- **고정 포맷 3개**
  1. 주말 몽타주 릴스: 1~2초 컷 8~12개, 장면마다 영어 자막 한 줄
  2. 한 장면 + 한국 문화 한 줄: 10초, 공유를 노리는 콘텐츠
  3. 아이의 한마디: 영어 자막을 달고 만두 표정으로 리액션
- **촬영:** 장면마다 3컷(넓은 컷, 디테일 컷, 리액션 컷), 3~5초씩
  - 아이 눈높이로 낮게, 뒷모습과 손 위주, 현장 소리 살리기, 세로, 자연광
- **주간 루틴:** 주말에 촬영하고 일요일 밤에 몰아서 편집한다. 월요일 몽타주, 수요일 문화 한 줄, 금요일 캐러셀이나 아이의 한마디를 올리고, 스토리는 매일 올린다.
- **업로드 팁**
  - 영어 자막은 필수, 음성은 한국어 그대로
  - 업로드 시간은 미국 저녁(한국 오전 9~11시)
  - 음악은 인스타 앱에서 넣기
  - 해시태그는 5개 이하

## 3. 만두 캐릭터 에셋 (완성)
- **위치:** GitHub `hyeongu-kwon/test` 저장소의 `claude/kind-carson-nwszpd` 브랜치, `mandu/` 폴더
- **가족 스티커:** `mandu/family/png/mandu_<누구>_<표정>.png` (배경 투명, 고해상도)
  - 기존 디자인(사람별 테두리 색, 소품)을 그대로 벡터로 다시 그렸다.
  - 가족: mom(빨강·파랑 댕기), dad(초록, 옆으로 누운 형), kid(노랑, 빨간 방울), grandma(보라 리본, 안경), grandpa(검은 머리, 빨강 테두리로 새로 지정), grandaunt(청록, 뽀글 파마, 안경), uncle(파랑, 안경), aunt(색동 리본), auntsband(검은 모자, 남색 테두리로 새로 지정), cousin(하늘색, 분홍 방울, 안경)
  - 공통 표정 5종: basic, happy, flustered, touched, angry
  - 아이 전용 표정 6종 추가: sleepy, eating, wow, crying, love, pout
- **미리보기:** `mandu/family/preview_family.png`, `mandu/family/preview_kid.png`
- **다시 생성하는 법:** `make_family.py`로 SVG를 만들고, `render_family.js`로 PNG로 렌더링한 뒤, `outline.py`로 테두리를 입힌다.

## 4. 편집 규칙 (`mandu/EDITING_RULES.md`)
- 가족은 만두 스티커로 가린다. 장면 분위기에 맞는 표정을 고른다.
- 모르는 사람은 얼굴을 블러한다. 가족인지 확실하지 않으면 블러한다.
- 진행 순서: 얼굴을 사람별로 묶는다, 사용자에게 누가 누군지 확인받는다, 편집한다, 얼굴이 드러나는 프레임이 없는지 프레임 단위로 검사하고 보고한다.
- 가족 사진과 영상은 GitHub에 올리지 않는다. 외부 서비스에도 보내지 않는다.

## 5. 다음 작업: 지난 주말 릴스 편집
- **원본 위치 (PC):** `C:\Users\indec\OneDrive\바탕 화면\mandoo_pop\주말`
- **결과물 저장:** `주말\output`
- **에셋:** 위 브랜치를 `mandoo_pop\mandu_assets` 폴더에 clone해서 쓴다.

**메인 릴스:** 9:16 세로, 25~30초, 음악 없이 현장 소리만
- 훅(0~2초, 가장 귀여운 컷): "A weekend with a Korean kid: what we ate & where we played"

| 순서 | 장면 | 자막 |
|---|---|---|
| 1 | 식당 파스타·피자·스테이크 | "Saturday lunch: pasta, pizza & steak" |
| 2 | 놀이터 자전거 | "Then… the playground" |
| 3 | 비눗방울 (슬로모션) | "Bubbles = instant happiness" |
| 4 | 미끄럼틀·축구 | "Slide. Soccer. Repeat." |
| 5 | 카페 마카롱 | "Dessert break: Korean 'fat' macarons" |
| 6 | 해물파전 (지글지글 소리 키우기) | "Dinner at home: seafood pajeon" |
| 7 | 일요일 라면 | "Sunday morning = ramyeon. Always." |
| 8 | 마무리 | "See you next weekend 🥟" |

- 표정 추천: 식당·카페는 wow/eating, 놀이터는 happy, 라면은 eating이나 sleepy

**파생 릴스 (10초 × 3개)**
- 뚱카롱: "In France, macarons are thin. In Korea, we made them FAT." / "They're called 'ttungcaron' (fat macaron) 🇰🇷"
- 파전: "Koreans crave this on rainy days. Why? The sizzling sounds like rain."
- 라면: "Korean Sunday rule: someone makes ramyeon."

**캡션 예시**
> Our weekend in Korea 🥟 Italian lunch, playground chaos, fat macarons, seafood pajeon for dinner, and ramyeon on Sunday morning. Which one would you try first?
> #koreanfamily #lifeinkorea #koreanfood #weekendvlog #mandufamily

## 6. 참고
- 이전 클라우드 세션에서는 PC 폴더 연결(Remote Control)이 잡히지 않았다. 그래서 PC에서 연 세션으로 진행한다.
- 다음 주말 촬영 때 참고할 것
  - 한국에서만 볼 수 있는 디테일을 챙긴다(예: 한국식 피자 토핑).
  - 음식 장면은 조리, 나온 순간, 먹는 리액션 3단계로 찍는다.
  - 놀이터 장면은 슬로모션으로 찍는다.
