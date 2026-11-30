# 저장소 작업 안내

현행 룰북 브랜치는 `docs/restructure-decisions-20261122`다. 작업 시작 시 이 브랜치의 최신 HEAD와 자신의 변경 기준을 확인한다. 엔진 작업선은 [trpg-engine의 v2 브랜치](https://github.com/gusghdkrl-dotcom/trpg-engine/tree/feat/v2-campaign-creator-20261122)다.

1. [패치 규정](docs/PATCH_POLICY.md)과 [편집 절차](docs/EDITING.md)를 읽는다.
2. [룰북 색인](rules-v2/README.md)에서 담당 파일을 찾아 그 본문과 직접 참조를 확인한다. 개발용 검색도 `rules-v2/`, `docs/`, `scripts/` 등 해당 경로에서 시작한다.
3. 과거 판본이나 DB 정의가 필요한 경우 [백업 색인](backup/README.md)에서 찾는다.

분석 요청과 적용 승인을 구별한다. 사용자 요청과 이미 확정한 결정을 우선한다. 승인된 패치는 변경·검증·기록 후 현행 작업 브랜치에 반영할 수 있도록 준비한다. 실제 비공개 정본·세이브·인증정보의 공개 커밋, 무단 운영 DB·권한 변경, 강제 푸시를 금지한다. 개발 절차는 키퍼의 매 턴 단계에 추가하지 않는다.
