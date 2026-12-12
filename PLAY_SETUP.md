# 플레이를 시작하는 법 (로컬, 한 화면)

플레이 카드에서 한 판에 참가할 조사자는 1~3명이다. 어느 준비본이든 1~3명이 한다(책의 `book.players`는 권장 인원일 뿐이다, 사용자 결정 2026-12-12).

이 컴퓨터에서만 연다. 원격 배포는 하지 않았다.

## 0. 플레이 테이블 (실제 플레이)

실제 한 판은 `v2/coc-play`의 플레이 테이블에서 한다. 저장소 루트에서:

```powershell
npm run start:table
```

- `node v2/coc-play/run-coc-table.mjs [포트]`와 같다. 포트 기본 8796, 127.0.0.1에서만 듣는다. MCP 주소는 `http://127.0.0.1:8796/mcp`.
- 저장 폴더는 `COC_PLAY_DIR`(기본 `v2/coc-play/saves`). 폴더 안에 `.gitignore`가 생겨 저장본은 저장소에 들어가지 않는다.
- 저장 방식은 `COC_PLAY_STORAGE`: `json`(기본, `campaign.json`·`table.json`·`archive/<id>/`) 또는 `sqlite`(같은 폴더의 `game.sqlite`; 처음 켤 때 있던 JSON을 한 번 읽어 넣고 원본은 남긴다. 보관한 판은 `meta.json`의 id로 가른다: 내용이 같아도 id가 다르면 둘 다 들어가고, 같은 id를 옮기거나 다시 넣으면 하나다(그 id에 매인 쌍이나 데이터베이스에 든 그 판과 같을 때만. 다른 id의 같은 바이트는 근거가 되지 않는다). 같은 id인데 내용이 다르면 넣지 않고 "확인 필요"로 남겨, 켤 때의 `sqlite import:` 줄과 `sqlite-tools check`의 `unsure`에 보인다). 어느 쪽이든 보관함의 판 수 제한은 없다. SQLite 방식의 백업·검사·비교·복원은 `node v2/coc-play/scripts/sqlite-tools.mjs backup|check|compare|restore`(복원은 탁자를 멈춘 뒤). JSON 방식은 탁자를 멈추고 저장 폴더를 통째로 복사한다.
- 공유 소리 폴더는 `COC_PLAY_MEDIA`(기본: 저장 폴더 옆의 `media`).
- 완성 시나리오 라이브러리 폴더는 `COC_PLAY_LIBRARY`(기본: 저장 폴더 안의 `library`; `createPlayServer`의 `libraryDir`). 납품받은 플레이 ZIP(`scenario-package.zip` 형식, `mode: "play"`)이나 그림 없는 엔진 JSON(`format: "coc-scenario-package"`, 조사자 미연결 형태 포함)을 그대로 넣어 두면 메인 화면 「준비된 시나리오」에 제목·규칙 시대·권장 인원(`book.players`, 없으면 책이 적은 조사자 수)과 함께 뜬다. 시나리오 폴더(`scenariosDir`)에 둔 ZIP도 뜬다. 목록은 구조만 검사한다: 형식이 맞지 않는 파일과 시험용 `scenario-preview.zip`은 나오지 않고, 내용의 오류(시나리오·그림·조사자 연결)는 그 책을 고를 때 알린다. 고르면 1~3명으로 새 판이 열리고, 시트가 모두 확정되면 엔진이 그 책을 앉은 조사자들로 가져와 오프닝으로 간다(그림은 판을 시작할 때 `scenario-assets`에 내용 이름으로 저장된다).
- 새 판은 `spendLuck`·`recoverLuck`·`survivalLuck`·`noOneHitDeath`·`houseCreation`·`houseGunDamage` 여섯을 켜고 시작한다(`v2/coc-play/coc/serve.mjs`). 저장된 판은 자기 설정을 지킨다.
- 메인 화면의 새로하기·이어하기·준비된 시나리오, 보관과 이어하기의 규칙은 [START_FLOW.md](START_FLOW.md)와 [PLAY_RULEBOOK_DRAFT.md](PLAY_RULEBOOK_DRAFT.md) §6.
- 바깥(터널) 연결은 `COC_PLAY_REMOTE_KEY`·`COC_PLAY_PUBLIC_URL`이며, 쓰기 전에 `v2/coc-play/coc/PLAN.md`를 읽는다.

아래 1–3은 코어만 켜는 시험대(`v2/coc-core`의 `server/main.mjs`, 포트 8787의 `/try`)다. 시험대는 엔진이 주사위를 굴리고 행동마다 단추가 있는 예전 화면이라, 실물 주사위와 자유 선언으로 하는 실제 플레이와 다르다. 이 문서와 운영서에서 「시험대」·「시험대(`/try`)」는 이 코어 단독 서버(8787)를 가리키고, 「플레이 테이블」·「플레이 카드」는 0의 `v2/coc-play` 서버(포트 8796)를 가리킨다. 플레이 테이블에도 `/try` 주소가 있지만(`http://127.0.0.1:8796/try`, 채팅 호스트 없이 같은 플레이 카드를 브라우저 틀에 띄우는 「카드 시험대」) 그 안의 카드는 실제 플레이 카드와 같으므로 절차도 플레이 카드의 것을 따른다. 주소에 `/try`가 있다는 것만으로 코어 시험대의 절차를 쓰지 않는다: 포트(8787 코어, 8796 플레이 테이블)와 `coc_scene_begin`이 도구 목록에 있는지로 가른다.

**시작 절차는 둘이 다르다.**

| | 실제 플레이 카드(플레이 테이블, 0. 그 `/try` 카드 시험대 포함) | 코어 단독 시험대(8787의 `/try`, 1–3) |
|---|---|---|
| 여는 법 | 키퍼가 `coc_setup_open`·`coc_table_open`으로 카드를 띄운다 | 브라우저에서 `http://127.0.0.1:8787/try` |
| 오프닝·프롤로그 | 플레이어가 카드에서 `다음 문단 ›`·`프롤로그로 ›`·`계속 ›`으로 넘긴다. **키퍼는 `coc_scene_begin`·`coc_scene_opening`·`coc_prep_picture`를 부르지 않는다.** 플레이 테이블은 이 셋을 도구 목록에 내보내지 않고, 부르면 `opening`으로 거절한다(`v2/coc-play/coc/table.mjs`). 오프닝을 다시 열거나 중복으로 넘기지 않는다 | 넘기는 화면이 없으므로 키퍼가 도입과 프롤로그를 읽어 준 뒤 `coc_scene_begin`을 한 번 낸다 |
| 첫 장면 | 프롤로그가 끝났다는 알림 뒤 `coc_scene_narrate` | `coc_scene_begin` 뒤 서술 |
| 주사위 | 플레이어가 판정 카드에 실물 눈을 넣는다 | 엔진이 굴린다 |

## 1. 서버 (코어 시험대)

`v2/coc-core`에서 PowerShell로:

```powershell
$env:COC_CORE_STATE="$HOME\coc-campaign.json"; node server/main.mjs
```

- `COC_CORE_STATE`를 빼면 저장되지 않는다. 같은 파일로 다시 켜면 이어 한다.
- **새 캠페인**은 플레이 테이블과 같은 여섯 `spendLuck`·`recoverLuck`·`survivalLuck`·`noOneHitDeath`·`houseCreation`([화면에서 만드는 조사자](HOUSE_CREATION.md))·`houseGunDamage`를 켜고 시작한다(`server/main.mjs`). 시작 기능 상한은 없다. `COC_CORE_OPTIONS`는 이 목록을 통째로 바꾼다(`pure`는 없음, 독 상세는 `detailedPoisons`, 전문 기능 전이(p.78–79)는 `transferSpecialisations`, p.48의 선택 규칙 상한은 `startingSkillCap`을 더하며 값은 `COC_CORE_SKILL_CAP`, 기본 70). 저장본은 자기 설정을 지킨다.
- 포트는 8787(`COC_CORE_PORT`로 바꾼다). 127.0.0.1에서만 듣는다.
- `--demo`는 시험용 조사자 둘을 만든다. 실제 플레이에는 붙이지 않는다.

## 2. 함께 보는 화면

브라우저에서 `http://127.0.0.1:8787/try`. 4초마다 새로 읽는다. 조사자 만들기, 판정, 전투·추격의 선택, 성장 굴림을 플레이어가 여기서 누른다. 위부터 조사자 상태, 진행 중인 전투·추격, 기다리는 굴림, 최근 결과가 놓이고(사건의 이야기 카드는 기다리는 굴림이 있으면 아래로 간다), 확정한 시트는 맨 아래에 접혀 있다(눌러서 편다). 받지 않은 입력의 까닭은 화면 아래에 붙어 보인다.

사건이 열려 있으면 `/try`의 화면은 [플레이 화면](PLAY_SCREEN.md)이다. 시험대는 채팅으로 보낼 글을 오른쪽 아래에 찍어 보이기만 한다.

## 3. 키퍼 연결 (코어 시험대)

키퍼가 될 Claude에 MCP 서버를 HTTP로 더한다. Claude Code라면 키퍼를 맡길 폴더의 `.mcp.json`이 이렇게 된다. 이 저장소는 그 파일을 만들지 않는다. 설정은 쓰는 사람이 더한다.

```json
{"mcpServers":{"coc-core":{"type":"http","url":"http://127.0.0.1:8787/mcp"}}}
```

키퍼에게 처음에 읽힌다:

1. [PROJECT_INSTRUCTIONS.md](PROJECT_INSTRUCTIONS.md) — 상시 지침
2. [KEEPER_GUIDE_DRAFT.md](KEEPER_GUIDE_DRAFT.md) — 도구와 절차
3. [PLAY_RULEBOOK_DRAFT.md](PLAY_RULEBOOK_DRAFT.md) — 플레이어에게도 보이는 규칙
4. 사건을 새로 만들면 [SCENARIO_CRITERIA.md](SCENARIO_CRITERIA.md)와 [SCENARIO_FIELDS.md](SCENARIO_FIELDS.md), 준비된 것을 쓰면 `scenarios/`의 파일 (파일 안의 쓴 id `ada`·`ben`은 확정된 실제 시트에 엔진이 묶는다: [SCENARIO_FIELDS.md](SCENARIO_FIELDS.md) "역할과 대안")

서버가 보내는 안내문은 길어서 호스트가 줄일 수 있다. 위 문서가 기준이다.

카드의 단추에 해당하는 도구(`coc_roll_submit` 같은 것)는 플레이어의 것이다. 호스트가 키퍼에게서 가려 주지 않을 수 있으므로, 키퍼는 부르지 않는다. 예외로 플레이 테이블의 전투·추격은 단추가 없어, 플레이어가 꼬리표(`[대응: …]`·`[차례: …]`)를 붙인 자유 선언을 보내면 키퍼가 그대로 `coc_combat_respond`·`coc_combat_turn`·`coc_chase_speed`·`coc_chase_turn`을 낸다(운영서 "전투의 자유 행동"). 이 넷은 키퍼 도구다(카드 전용 표시가 없다). 그 조사자의 굴림이 필요하면 엔진은 굴리지 않고 판정 카드를 열며, 플레이어가 `coc_roll_submit`(플레이 카드에서는 판정 칸)으로 실물 주사위의 최종 눈을 넣는다.

**호스트별 연결 조건.** 아래에서 확인한 것은 서버 쪽뿐이다.

| 키퍼 자리 | 필요한 것 | 카드 |
|---|---|---|
| Claude Code | 로그인한 Claude Code에 위의 `.mcp.json`을 쓰는 사람이 더함. 서버는 같은 컴퓨터에서 켜 둠 | 대화 안에 그려지는지 확인하지 않음. 플레이어는 2의 `/try` 화면을 함께 봄 |
| Claude 앱의 대화 | 원격 연결(커넥터)은 인터넷에서 닿는 HTTPS 주소가 필요해 `127.0.0.1`로는 닿지 않음. 이 컴퓨터의 로컬 서버로 더하려면 표준입출력(stdio) 방식이 필요한데 이 서버에는 없음 | 확인하지 않음 |

첫 판은 Claude Code를 키퍼로, `/try`를 함께 보는 화면으로 여는 구성이 지금 확인된 범위에 가장 가깝다. (이 문장과 위 표는 코어 단독 시험대만 있던 때의 개발 기록(과거)이다. 실제 플레이는 0의 플레이 테이블에 채팅 호스트의 키퍼를 연결해 플레이 카드로 한다.)

**첫 판에 쓸 준비된 사건.** `scenarios/salt-cove-tide.json`(솔트 코브의 밤배)은 빈 저장본에서 결말·보상·성장까지 도구 호출로 이어 보았다. 메인 화면의 준비된 시작으로 고르면 조사자 id·이름은 자유이고, 마지막 시트가 확정될 때 엔진이 파일의 `ada`·`ben`을 그 시트에 묶어 열어 준다(`roles`가 없는 파일은 자리 순서). 키퍼가 `coc_scene_register`로 다시 등록하지 않는다. 다른 두 사건 파일에는 맺음의 보상 안내(`closing`)가 아직 없다.

## 4. 한 판의 순서

시작 경로는 두 가지다. 준비된 사건(`scenarios/`)은 메인 화면에서 고르면 파일이 판에 함께 저장되고, 조사자가 모두 확정되면 엔진이 시트에 묶어 등록해 오프닝을 연다(키퍼는 등록하지 않는다. 막히면 `coc_prep_begin`, START_FLOW A6). 원작을 각색한 판은 아래 표의 순서이며, 지금 어디에서 하는지는 이렇다.

| 단계 | 하는 곳 |
|---|---|
| 메인 화면(새로하기·이어하기·준비된 시나리오), 인원·성별, 원작 추천과 선택 | 준비 화면(`v2/coc-play`의 카드). 추천 후보는 키퍼가 `coc_work_propose`로 올림 |
| 조사자 생성 | 카드 |
| 의뢰서 받기, 시나리오 ZIP 올리기 | 준비 화면(아래 「완성 시나리오 ZIP」). 키퍼는 `coc_commission`·`coc_package_import`를 부르지 않는다. 그림 단계는 없다 |
| 오프닝 → 공동 프롤로그 → 본편 | 플레이 화면(`v2/coc-play`)의 카드. 넘기기 전에는 선언·판정·시간 진행·사건 상태 변경을 받지 않음. 그림이 없어도 막히지 않는다. 실제 플레이 카드에서는 키퍼가 `coc_scene_begin`을 부르지 않는다(플레이어가 넘긴다). 코어 단독 시험대(`/try`, 위 1–3)에서만 키퍼가 읽어 주고 `coc_scene_begin` |

올린 파일에서 엔진이 운영하는 것은 핸드아웃·이미지 공개, 외형 참고, 고유 공격, 프롤로그, 새 조사자(돌아오는 이와 중간 참가자)의 합류 동기(`replacementMotive`, 키퍼가 들일 때 참고)다. 교체 후보(`npcProfiles.*.takeover`)는 NPC 인계를 없앤 2026-12-12 결정 뒤로 적지 않으며, 있어도 무시한다. **SAN 노출·위험·보상·닫힌 길·나중에 보태는 것은 키퍼가 `coc_package_view`를 읽고 때에 맞춰 도구를 낸다.**


| 순서 | 키퍼 | 플레이어 (화면) |
|---|---|---|
| 시작(완성본 라이브러리) | 메인 화면이 인원(1~3)·책·생성 자리(책의 `rulesEra`)를 이미 정했으므로 키퍼는 `coc_table_open` 하나. 시트가 모두 확정되면 엔진이 가져온다(`coc_package_import`·의뢰서 없음). 막히면 `coc_prep_view`의 `preparedBlocked` 뒤 `coc_prep_begin` | 메인 화면에서 책과 인원을 고른다 |
| 이야기 중 참가·빠지기 | 카드의 알림대로 `coc_scene_replace{investigatorId(새 자리), placeId, motive}`로 들이거나 빠진 조사자의 물러남을 서술한다. 채팅으로 들으면 `coc_seat_join`·`coc_seat_leave` | 카드 설정 메뉴의 「자리」: 「참가」, 「빠지기」(한 번 더 눌러 확인) |
| 시작(준비된 사건 파일을 쓸 때) | 메인 화면의 준비된 시작이면 화면이 인원과 파일을 저장하고 엔진이 생성 자리를 준비본의 시대로 열므로 키퍼는 `coc_table_open` 하나. 채팅으로만 정했으면 `coc_prep_seats` 뒤 `coc_prep_prepared{title, id, scenario}` 한 번(제목만 주면 `preparedStored:false`). 장르 추첨·후보작·원작 선택 없이 조사자 생성으로 간다 | 준비 화면 |
| 시작 | 인원·성별(`coc_prep_seats`; 플레이어가 장르를 고르면 `genre`로 받고, 아니면 엔진이 장르 추첨표 d100으로 뽑는다. 96–100 일반 장르는 두 번째 d100으로 세부 장르까지), 그 장르(일반 장르면 세부 장르) 안의 원작 추천 6편(`coc_work_propose`, 메이저 3·중간 2·마이너 1, `coc_cleared`의 판본 제외) → `coc_work_choose`, `coc_setting_set` | 준비 화면에서 누름(코어 단독 시험대 `/try`만 있으면 채팅) |
| 조사자 | `coc_creation_open` | 나이, 굴림, 시트, 확정 |
| 집필 | 준비 화면이 의뢰서를 내준다 → 플레이어가 `scenario-package.zip`을 넣고 "완료"(검사와 등록을 한 번에). 예전 JSON은 "예전 방식으로 넣기". 그림은 기다리지 않는다. 시나리오 그림은 ZIP에 든 것이 등록과 함께 연결되고, 뒤늦게 보탤 그림은 본편에서 플레이어가 카드의 `배경 넣기`·`초상 넣기`로 붙이거나 키퍼가 책의 이미지 ID에 `coc_image_attach`로 붙인다(CoC 카드에 스틸컷 창은 없다) (준비 화면이 없는 자리, 곧 코어 단독 시험대에서만 `coc_commission` → `coc_package_import`) | 의뢰서 받기, ZIP 넣기, 완료 |
| 사건 | 각색한 판은 화면의 시나리오 완료. 키퍼가 직접 쓴 사건은 `coc_keeper_sheet`를 읽고 `coc_scene_register`. 준비된 사건은 엔진이 시트에 묶어 공동 프롤로그(`prologue {lines, firstGoal}`: 조사자 이름, 공유 소개와 함께 온 이유)와 함께 등록한다(`coc_prep_begin`은 막혔을 때만; START_FLOW A6) | — |
| 진행 | `coc_scene_view`, `coc_scene_declare`, `coc_scene_proceed`, 판정 열기 | 자유 선언, 판정 카드에 실물 눈 입력 |
| 위협 | `coc_san_request`, `coc_combat_start`, `coc_chase_open`, `coc_keeper_roll` | 자유 선언으로 행동·대응, 판정 카드 |
| 이어 가기 | 첫 사망 확정 뒤 직접 목격 확인·필요한 SAN·즉시 광기를 마치고 준비된 조사자 셋을 띄운다. 실제 합류까지 일반 진행은 기다린다. 고르면 `coc_scene_replace{investigatorId, placeId, motive}`. 순서와 이어받는 것은 [룰북 §3 「죽은 뒤」](PLAY_RULEBOOK_DRAFT.md)·운영서 「새 조사자로 이어 가기」 | 셋 가운데 고르기 |
| 맺기 | 최종 위기를 정해 둔 사건은 그 결과가 확정된 뒤에만(`coc_scene_view`의 `crisis.stage`가 `settled`. 그 전의 결말 요청은 `crisis_ahead`·`crisis_open`으로 거절, 이 게임의 하우스룰, 사용자 결정 2026-12-12). `coc_scene_end`(결말과 `epilogues`), 시나리오에 적힌 보상만 한 번(`coc_san_award` 등), 원하면 `coc_film_record`. 성장 단계는 운영서 「맺음」 | 결말·후일담 읽기 |
| 이어 하기 | 플레이 테이블은 메인 화면의 이어하기(보관함, 판 수 제한 없음). 시험대는 같은 `COC_CORE_STATE` 파일로 켠다. 다음 사건은 `coc_scene_register` | 이어하기 |

**사건의 짐승과 적.** 룰북의 괴물은 `coc_monster_spawn`, 그 밖의 인물은 `coc_npc_create`다. 곰의 앞발처럼 고유한 공격이 있으면 `attacks`(`{id, name, skill, damage, db, impales, perRound?, onHit?}`), 타고난 장갑은 `armor`, 추격에 낼 속도는 `mov`로 함께 준다. 적은 공격은 맨몸 공격을 대신하고 전투에서는 `인물id.공격id`로 부른다.

**원작을 각색한 판.** 작품이 정해지면 `coc_setting_set`으로 무대의 이름(`label`), 수치 기준(`base`: 과거 `1920s`, 현대·미래 `modern`), 로어·돈의 단위·바꿔 부를 이름(`names`), 그 무대에 없는 것과 대신하는 것(`replace`, `goods`: 자동차 → 승마, 총 → 활·석궁)을 먼저 정한다. 규칙과 수치는 바뀌지 않는다. 조사자 생성 화면은 그 무대의 상점·지급품·기능·이름·돈 단위로, 플레이 화면은 돈·직업·기능 이름을 그 무대로 그린다. 밖에서 집필한 시나리오 파일(규격은 `시나리오 생성기/`)은 조사자를 확정한 뒤 `coc_package_import`로 올린다. 같은 책의 키퍼용 원고(`.md`, 머리에 `bookId`·`revision`)는 `manuscript:{name,text}`로 함께 올리면 같은 판에 저장되고 키퍼가 `coc_manuscript_read`로 조각씩 읽는다. 형식이 틀리면 아무것도 올라가지 않고 오류가 한 번에 모두 돌아온다. 핸드아웃·이미지·고유 공격·프롤로그는 엔진이 운영하고(위 「한 판의 순서」), SAN 노출·위험·보상·닫힌 길·나중에 보태는 것은 `coc_package_view`로 읽고 키퍼가 운영한다.

## 확인한 것과 하지 않은 것 — 개발 기록(과거: 코어 단독 시험대 당시)

> 아래는 코어 단독 시험대(`v2/coc-core`, 8787)를 처음 연결하던 때의 확인 범위다. 도구 수와 "아직" 하지 않았다는 항목은 그때의 것이며 현행 상태가 아니다. 실제 플레이 카드의 현행 동작은 0과 [START_FLOW.md](START_FLOW.md)·[PLAY_SCREEN.md](PLAY_SCREEN.md)가 기준이다.

- 빈 저장본에서 위 순서를 도구 호출만으로 이어 보았고, 저장본을 다시 열어 다음 사건을 등록했다.
- HTTP의 MCP 첫 인사(`initialize`, `notifications/initialized`), 도구 목록(157개)과 도구 호출, 카드 리소스(`ui://coc-core/roll-v1.html`, `text/html;profile=mcp-app`) 읽기를 로컬 스크립트로 확인했다.
- 위협이 발동하는 장면(SAN → 근접전 → 도주 → 응급처치 → 다음 사건 → 맺음)을 `/try` 화면에서 눌렀고, 대응을 기다리는 중에 서버를 껐다 켜 저장 파일이 그대로인 것을 확인했다.
- Claude Code 2.1.335를 임시 연결 파일(`--mcp-config`)로 이 서버에 붙여 접속과 도구 목록을 확인했다: 키퍼에게 144개가 보였고 카드 전용 13개는 가려졌다. 다른 판이나 호스트도 가리는지는 모른다.
- **로그인하지 않은 실행이라 Claude가 도구를 실제로 부르는 데까지는 가지 못했다. Claude 앱의 대화는 연결해 보지 않았고, 사람의 플레이도 아직이다.**

## 완성 시나리오 ZIP (scenario-package.zip)

원작 계약은 ZIP 하나를 한 번 고르는 것이다(시나리오 생성기 「CoC 엔진용 JSON 출력 규격」 §9). 카드의 `trpg_v2_scenario_zip`(1 MiB 조각, 한 번에 한 파일)이 받고, 마지막 조각에서 코어의 `inspectScenarioZip`이 전부 검사한다: `asset-manifest.json`의 판본·개정(`book.title/edition/revision`), 이미지 ID가 책의 이미지와 맞는지(`IMAGE_UNKNOWN`·`IMAGE_FILE_MISSING`·`ASSET_UNLISTED`), 경로(URL·절대경로·..·스크립트·암호화 거부), 그림 형식·크기, 키퍼 전용 그림이 공개 조건에 걸리지 않았는지(`KEEPER_REVEALABLE`), 확정된 조사자(`package.import`의 `INVESTIGATOR`). 통과하면 `package.import`가 책과 그림 참조를 한 트랜잭션으로 등록하고, 그림 파일은 판 폴더의 `scenario-assets/`(공개, `/scenario-asset/<해시>.<png|jpg|webp>`로만 서비스)와 `scenario-keeper/`(서비스하지 않음)에 내용 이름으로 둔다. 등록이 거절되면 이번에 새로 둔 파일만 지운다. 플레이 화면에는 이미 공개된 그림(장면 배경·NPC 얼굴·핸드아웃·지도)만 주소로 나간다. 백업·복원은 이 두 폴더를 함께 담는다(`scripts/sqlite-tools.mjs`).
