# TRPG-RULE — CoC 7판 키퍼 기준서

이 게임의 한 판은 **조사자 1~3명**으로 진행한다. [시작 흐름](START_FLOW.md)에서 인원 선택과 준비본 연결을 확인할 수 있다.

2026-12-06에 옛 규칙 한 벌(`rules-v2`)을 모두 내리고 CoC 7판 키퍼 기준서로 새로 올렸다. 옛 내용은 커밋 `4157594`에 남아 있다.

## 정본
이 저장소에서 키퍼 기준서, 시나리오 집필 규격과 개발 인계를 관리한다. 현재 운영 문서는 `gusghdkrl-dotcom/trpg-engine`의 `feat/coc7-play-card` 브랜치(커밋 `92f4c0a`)의 `v2/coc-core/docs/`에서 옮긴 자료를 바탕으로 한다. 구현을 바꿀 때는 여기의 운영 설명과 엔진 동작을 대조한다.

## 키퍼 자리에 넣는 것
| 넣을 곳 | 파일 |
|---|---|
| 프로젝트 지침 | `PROJECT_INSTRUCTIONS.md` |
| 핵심 운영 자료 | `KEEPER_GUIDE_DRAFT.md`, `PLAY_RULEBOOK_DRAFT.md` |
| 조사자 생성·시작 안내 | `HOUSE_CREATION.md`, `PLAY_SETUP.md`, `PLAY_SCREEN.md` |
| 사건 읽기·등록 | `SCENARIO_CRITERIA.md`, `SCENARIO_FIELDS.md` |
| 특수 상황 | `STAGE1_RANGED.md`, `STAGE1_CHASE.md`, `STAGE1_COMBAT.md`, `STAGE1_MONSTERS.md`, `STAGE1_SANITY.md`, `STAGE1_GROWTH.md`, `STAGE1_TABLE_COMBAT.md` |
| 개발 검수용(키퍼는 읽지 않음) | `REGISTRY_LINKS.md` |

## 원작 조사와 시나리오 집필

1. 원작 조사 프로젝트에 작품명·판본과 가용 자료를 전달한다. [원작 조사 프로젝트 지침](%EC%8B%9C%EB%82%98%EB%A6%AC%EC%98%A4%20%EC%83%9D%EC%84%B1%EA%B8%B0/%EC%9B%90%EC%9E%91%20%EC%A1%B0%EC%82%AC/AGENTS.md)과 [원작 조사팀 지시문](%EC%8B%9C%EB%82%98%EB%A6%AC%EC%98%A4%20%EC%83%9D%EC%84%B1%EA%B8%B0/%EC%9B%90%EC%9E%91%20%EC%A1%B0%EC%82%AC/%EC%9B%90%EC%9E%91%20%EC%A1%B0%EC%82%AC%ED%8C%80%20%EC%A7%80%EC%8B%9C%EB%AC%B8.md)에 따라 원작 조사서, 원작 사실 인계표, 조사 검증 기록을 작성한다.
2. 시나리오 집필 프로젝트에는 그 조사 패키지와 이번 판 플레이어 정보를 함께 준다. [시나리오 집필팀 지시문](%EC%8B%9C%EB%82%98%EB%A6%AC%EC%98%A4%20%EC%83%9D%EC%84%B1%EA%B8%B0/%EC%8B%9C%EB%82%98%EB%A6%AC%EC%98%A4%20%EC%A7%91%ED%95%84%ED%8C%80%20%EC%A7%80%EC%8B%9C%EB%AC%B8.md)에 따라 시나리오 반영표와 시나리오북을 작성한다. 두 작업의 공통 양식은 [원작 조사·집필 인계표 규격](%EC%8B%9C%EB%82%98%EB%A6%AC%EC%98%A4%20%EC%83%9D%EC%84%B1%EA%B8%B0/%EC%9B%90%EC%9E%91%20%EC%A1%B0%EC%82%AC%C2%B7%EC%A7%91%ED%95%84%20%EC%9D%B8%EA%B3%84%ED%91%9C%20%EA%B7%9C%EA%B2%A9.md)이다. 로컬에서는 두 프로젝트에 이 규격을 한 부씩 둔다.

## 시나리오 집필 기준 파일
- 집필 기준은 [제작 규격 3판](%EC%8B%9C%EB%82%98%EB%A6%AC%EC%98%A4%20%EC%83%9D%EC%84%B1%EA%B8%B0/CoC%20%EC%8B%9C%EB%82%98%EB%A6%AC%EC%98%A4%EB%B6%81%20%EC%A0%9C%EC%9E%91%20%EA%B7%9C%EA%B2%A9%203%ED%8C%90.md)과 [집필 지시서 3판](%EC%8B%9C%EB%82%98%EB%A6%AC%EC%98%A4%20%EC%83%9D%EC%84%B1%EA%B8%B0/CoC%20%EC%8B%9C%EB%82%98%EB%A6%AC%EC%98%A4%EB%B6%81%20%EC%A7%91%ED%95%84%20%EC%A7%80%EC%8B%9C%EC%84%9C%203%ED%8C%90.txt)이다. 이전 판은 변경 이력을 확인할 때 참고한다.
- 엔진 등록 자료는 [JSON 출력 규격](%EC%8B%9C%EB%82%98%EB%A6%AC%EC%98%A4%20%EC%83%9D%EC%84%B1%EA%B8%B0/CoC%20%EC%97%94%EC%A7%84%EC%9A%A9%20JSON%20%EC%B6%9C%EB%A0%A5%20%EA%B7%9C%EA%B2%A9.md)과 [JSON 예시](%EC%8B%9C%EB%82%98%EB%A6%AC%EC%98%A4%20%EC%83%9D%EC%84%B1%EA%B8%B0/JSON%20%EC%98%88%EC%8B%9C.json)를 사용한다.
- 집필 프로젝트에는 [AGENTS.md](%EC%8B%9C%EB%82%98%EB%A6%AC%EC%98%A4%20%EC%83%9D%EC%84%B1%EA%B8%B0/AGENTS.md)를 둔다. 원고 품질만 확인할 때는 [집필 테스트 지시문](%EC%8B%9C%EB%82%98%EB%A6%AC%EC%98%A4%20%EC%83%9D%EC%84%B1%EA%B8%B0/CoC%20%EC%8B%9C%EB%82%98%EB%A6%AC%EC%98%A4%EB%B6%81%20%EC%A7%91%ED%95%84%20%ED%85%8C%EC%8A%A4%ED%8A%B8%20%EC%A7%80%EC%8B%9C%EB%AC%B8.txt)에 작품명·판본과 조사 패키지 위치를 채운다. 실제 새 판에서는 게임의 집필 의뢰서도 전달한다.
- 공식 예시 8편은 로컬 집필 프로젝트의 `공식 정본 8편/` 폴더에서 열어 본다.

## Claude 구현 인계

[최신 인계 문서](%EA%B0%9C%EB%B0%9C%20%EC%9D%B8%EA%B3%84/CoC7%20Claude%20%EC%9D%B8%EA%B3%84%20-%20%EC%A7%91%ED%95%84%C2%B7%ED%82%A4%ED%8D%BC%C2%B7%EC%B9%B4%EB%93%9C%20%EB%A6%AC%EB%89%B4%EC%96%BC.md)에서 확정한 운영·화면·집필 흐름과 구현 경계를 먼저 읽는다. 구체적인 적용 순서와 항목별 인수 조건은 [Claude 작업안](%EA%B0%9C%EB%B0%9C%20%EC%9D%B8%EA%B3%84/CoC7%20%ED%82%A4%ED%8D%BC%C2%B7%EA%B3%B5%EC%9C%A0%20%EC%B9%B4%EB%93%9C%20%EB%A6%AC%EB%89%B4%EC%96%BC%20-%20Claude%20%EC%9E%91%EC%97%85%EC%95%88.md)에 있다. 작업안은 앞으로의 구현 기준이며, 현재 플레이 동작은 엔진과 운영 문서에서 확인한다.

규칙은 문서가 아니라 엔진(`trpg-engine`의 `v2/coc-core`)이 판정한다. 키퍼는 도구를 부른다.

