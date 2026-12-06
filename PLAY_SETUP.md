# 플레이를 시작하는 법 (로컬, 한 화면)

이 컴퓨터에서만 연다. 원격 배포는 하지 않았다.

## 1. 서버

`v2/coc-core`에서 PowerShell로:

```powershell
$env:COC_CORE_STATE="$HOME\coc-campaign.json"; node server/main.mjs
```

- `COC_CORE_STATE`를 빼면 저장되지 않는다. 같은 파일로 다시 켜면 이어 한다.
- **새 캠페인**은 `startingSkillCap`(70)·`spendLuck`·`recoverLuck`·`houseCreation`([화면에서 만드는 조사자](HOUSE_CREATION.md))을 켜고 시작한다. `COC_CORE_OPTIONS`는 이 목록을 통째로 바꾼다(`pure`는 없음, 독 상세는 `detailedPoisons`, 전문 기능 전이(p.78–79)는 `transferSpecialisations`를 더한다). 저장본은 자기 설정을 지킨다.
- 포트는 8787(`COC_CORE_PORT`로 바꾼다). 127.0.0.1에서만 듣는다.
- `--demo`는 시험용 조사자 둘을 만든다. 실제 플레이에는 붙이지 않는다.

## 2. 함께 보는 화면

브라우저에서 `http://127.0.0.1:8787/try`. 4초마다 새로 읽는다. 조사자 만들기, 판정, 전투·추격의 선택, 성장 굴림을 플레이어가 여기서 누른다. 위부터 조사자 상태, 진행 중인 전투·추격, 기다리는 굴림, 최근 결과가 놓이고(사건의 이야기 카드는 기다리는 굴림이 있으면 아래로 간다), 확정한 시트는 맨 아래에 접혀 있다(눌러서 편다). 받지 않은 입력의 까닭은 화면 아래에 붙어 보인다.

사건이 열려 있으면 `/try`의 화면은 [플레이 화면](PLAY_SCREEN.md)이다. 시험대는 채팅으로 보낼 글을 오른쪽 아래에 찍어 보이기만 한다.

## 3. 키퍼 연결

키퍼가 될 Claude에 MCP 서버를 HTTP로 더한다. Claude Code라면 키퍼를 맡길 폴더의 `.mcp.json`이 이렇게 된다. 이 저장소는 그 파일을 만들지 않는다. 설정은 쓰는 사람이 더한다.

```json
{"mcpServers":{"coc-core":{"type":"http","url":"http://127.0.0.1:8787/mcp"}}}
```

키퍼에게 처음에 읽힌다:

1. [PROJECT_INSTRUCTIONS.md](PROJECT_INSTRUCTIONS.md) — 상시 지침
2. [KEEPER_GUIDE_DRAFT.md](KEEPER_GUIDE_DRAFT.md) — 도구와 절차
3. [PLAY_RULEBOOK_DRAFT.md](PLAY_RULEBOOK_DRAFT.md) — 플레이어에게도 보이는 규칙
4. 사건을 새로 만들면 [SCENARIO_CRITERIA.md](SCENARIO_CRITERIA.md)와 [SCENARIO_FIELDS.md](SCENARIO_FIELDS.md), 준비된 것을 쓰면 `scenarios/`의 파일 (조사자 id가 `ada`, `ben`인 사건이다)

서버가 보내는 안내문은 길어서 호스트가 줄일 수 있다. 위 문서가 기준이다.

카드의 단추에 해당하는 도구(`coc_roll_submit`, `coc_combat_turn` 같은 것)는 플레이어의 것이다. 호스트가 키퍼에게서 가려 주지 않을 수 있으므로, 키퍼는 부르지 않는다.

**호스트별 연결 조건.** 아래에서 확인한 것은 서버 쪽뿐이다.

| 키퍼 자리 | 필요한 것 | 카드 |
|---|---|---|
| Claude Code | 로그인한 Claude Code에 위의 `.mcp.json`을 쓰는 사람이 더함. 서버는 같은 컴퓨터에서 켜 둠 | 대화 안에 그려지는지 확인하지 않음. 플레이어는 2의 `/try` 화면을 함께 봄 |
| Claude 앱의 대화 | 원격 연결(커넥터)은 인터넷에서 닿는 HTTPS 주소가 필요해 `127.0.0.1`로는 닿지 않음. 이 컴퓨터의 로컬 서버로 더하려면 표준입출력(stdio) 방식이 필요한데 이 서버에는 없음 | 확인하지 않음 |

첫 판은 Claude Code를 키퍼로, `/try`를 함께 보는 화면으로 여는 구성이 지금 확인된 범위에 가장 가깝다.

**첫 판에 쓸 준비된 사건.** `scenarios/salt-cove-tide.json`(솔트 코브의 밤배)은 빈 저장본에서 결말·보상·성장까지 도구 호출로 이어 보았다. 조사자 id를 `ada`, `ben`으로 열어 만든다. 다른 두 사건 파일에는 맺음의 보상 안내(`closing`)가 아직 없다.

## 4. 한 판의 순서

시작 경로는 두 가지다. 준비된 사건(`scenarios/`)은 조사자를 만든 뒤 `coc_scene_register`로 바로 연다. 원작을 각색한 판은 아래 표의 순서이며, 지금 어디에서 하는지는 이렇다.

| 단계 | 하는 곳 |
|---|---|
| 인원·성별, 원작 추천과 선택, 그림 넣기 | 준비 화면(`v2/coc-play`의 카드). 추천 후보는 키퍼가 `coc_work_propose`로 올림 |
| 집필 의뢰 전달, 시나리오 파일 올리기 | 채팅(키퍼 도구). 전용 화면 없음 |
| 조사자 생성 | 카드 |
| 오프닝 → 프롤로그 → 본편 | 플레이 화면(`v2/coc-play`)의 카드. 넘기기 전에는 선언·판정·시간 진행·사건 상태 변경을 받지 않음. 그 화면이 없는 `/try`에서는 키퍼가 읽어 주고 `coc_scene_begin` |

올린 파일에서 엔진이 운영하는 것은 핸드아웃·이미지 공개, 외형 참고, 교체 후보, 고유 공격, 프롤로그, 교체 동기다. **SAN 노출·위험·보상·닫힌 길·나중에 보태는 것은 키퍼가 `coc_package_view`를 읽고 때에 맞춰 도구를 낸다.**


| 순서 | 키퍼 | 플레이어 (화면) |
|---|---|---|
| 시작(준비된 사건 파일을 쓸 때) | 인원·성별(`coc_prep_seats`) 뒤 `coc_prep_prepared`(제목만). 장르 추첨·후보작·원작 선택 없이 조사자 생성으로 간다 | 준비 화면 |
| 시작 | 인원·성별(`coc_prep_seats`, 엔진이 장르 추첨표 d100으로 장르를 뽑음), 뽑힌 장르 안의 원작 추천 6편(`coc_work_propose`, 메이저 3·중간 2·마이너 1, `coc_cleared`의 판본 제외) → `coc_work_choose`, `coc_setting_set` | 준비 화면에서 누름(`/try`만 있으면 채팅) |
| 조사자 | `coc_creation_open` | 나이, 굴림, 시트, 확정 |
| 집필 | 준비 화면이 의뢰서를 내준다 → 플레이어가 시나리오 JSON을 넣고 "완료"(가져오기) → 그림 `coc_image_attach` (화면이 없으면 `coc_commission` → `coc_package_import`) | 의뢰서 받기, JSON 넣기, 완료, 그림 뽑기 |
| 사건 | `coc_keeper_sheet`를 읽고 `coc_scene_register` | — |
| 진행 | `coc_scene_view`, `coc_scene_declare`, `coc_scene_proceed`, 판정 열기 | 말로 선언, 굴림 |
| 위협 | `coc_san_request`, `coc_combat_start`, `coc_chase_open`, `coc_keeper_roll` | 굴림과 대응 |
| 교체 | `coc_scene_view`의 `replace`를 보고 `coc_scene_replace` | 새 조사자 또는 인계 인물 선택 |
| 맺기 | `coc_scene_end`, `coc_san_award`, `coc_growth_open`, 원하면 `coc_film_record` | 성장 굴림 |
| 이어 하기 | 같은 저장 파일로 켜고 다음 사건을 `coc_scene_register` | — |

**사건의 짐승과 적.** 룰북의 괴물은 `coc_monster_spawn`, 그 밖의 인물은 `coc_npc_create`다. 곰의 앞발처럼 고유한 공격이 있으면 `attacks`(`{id, name, skill, damage, db, impales, perRound?, onHit?}`), 타고난 장갑은 `armor`, 추격에 낼 속도는 `mov`로 함께 준다. 적은 공격은 맨몸 공격을 대신하고 전투에서는 `인물id.공격id`로 부른다.

**원작을 각색한 판.** 작품이 정해지면 `coc_setting_set`으로 무대의 이름(`label`), 수치 기준(`base`: 과거 `1920s`, 현대·미래 `modern`), 로어·돈의 단위·바꿔 부를 이름(`names`), 그 무대에 없는 것과 대신하는 것(`replace`, `goods`: 자동차 → 승마, 총 → 활·석궁)을 먼저 정한다. 규칙과 수치는 바뀌지 않는다. 조사자 생성 화면은 그 무대의 상점·지급품·기능·이름·돈 단위로, 플레이 화면은 돈·직업·기능 이름을 그 무대로 그린다. 밖에서 집필한 시나리오 파일(`docs/authoring`)은 조사자를 확정한 뒤 `coc_package_import`로 올린다. 형식이 틀리면 아무것도 올라가지 않고 오류가 한 번에 모두 돌아온다. 핸드아웃·이미지·교체 후보·고유 공격·프롤로그는 엔진이 운영하고, SAN 노출·위험·보상·닫힌 길·나중에 보태는 것은 `coc_package_view`로 읽고 키퍼가 운영한다.

## 확인한 것과 하지 않은 것

- 빈 저장본에서 위 순서를 도구 호출만으로 이어 보았고, 저장본을 다시 열어 다음 사건을 등록했다.
- HTTP의 MCP 첫 인사(`initialize`, `notifications/initialized`), 도구 목록(157개)과 도구 호출, 카드 리소스(`ui://coc-core/roll-v1.html`, `text/html;profile=mcp-app`) 읽기를 로컬 스크립트로 확인했다.
- 위협이 발동하는 장면(SAN → 근접전 → 도주 → 응급처치 → 다음 사건 → 맺음)을 `/try` 화면에서 눌렀고, 대응을 기다리는 중에 서버를 껐다 켜 저장 파일이 그대로인 것을 확인했다.
- Claude Code 2.1.335를 임시 연결 파일(`--mcp-config`)로 이 서버에 붙여 접속과 도구 목록을 확인했다: 키퍼에게 144개가 보였고 카드 전용 13개는 가려졌다. 다른 판이나 호스트도 가리는지는 모른다.
- **로그인하지 않은 실행이라 Claude가 도구를 실제로 부르는 데까지는 가지 못했다. Claude 앱의 대화는 연결해 보지 않았고, 사람의 플레이도 아직이다.**
