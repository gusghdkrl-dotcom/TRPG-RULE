# CoC 7판 시나리오 엔진용 JSON 출력 규격 (1.0 초안)

집필 모델에게 [제작 규격](CoC%20시나리오북%20제작%20규격%203판.md)·[집필 지시서](CoC%20시나리오북%20집필%20지시서%203판.txt)와 함께 준다. 예시는 1인 의뢰용이다. [JSON 예시.json](JSON%20예시.json).

## 0. 지금 엔진이 받는 범위

한 파일(`scenario-package.json`)에 아래를 담고, 가져오기(`coc_package_import`)가 통째로 읽는다. 형식이 틀리면 7장의 오류를 모두 모아 돌려주고 아무것도 올리지 않는다. 표시의 뜻:

| 표시 | 뜻 |
|---|---|
| **등록** | 엔진이 그대로 받아 게임의 상태가 된다 (`scenario`) |
| **명령** | 가져오기가 기존 도구의 입력으로 올린다 (`figures`, `spells`, `tomes`) |
| **검사** | 가져오기가 확인하고 기록으로 남기는 머리 정보 |
| **엔진 운영** | 가져온 뒤 엔진이 직접 쓴다: `extensions`의 `looks`(그림 의뢰에 실림), `handouts`·`images`(조건이 되면 화면에 공개), `npcProfiles`(인계), `combatProfiles`(수치에 합침), `prologue`, `replacementMotive`, `roles`(조사자의 자리와 대안), `rewards`(맺을 때 한 번 정산) |
| **키퍼 운영** | 엔진은 형식만 확인해 키퍼 자료로 보관한다. 때를 판단해 도구를 내는 것은 키퍼다: `sanity`, `hazards`, `lockedRoutes`, `laterAdditions` |

## 1. 파일의 최상위

| 필드 | 필수 | 상태 | 내용 |
|---|---|---|---|
| `format` | 필수 | 검사 | `"coc-scenario-package"` |
| `formatVersion` | 필수 | 검사 | `"1.0-draft"` |
| `book` | 필수 | 검사 | `{bookId, revision, title, language, work:{originalTitle, medium, year, edition, scope, episode?}, rulesEra, setting?, settingNote?}` |
| `investigatorIds` | 필수 | 검사 | 게임에서 확정한 1~3명의 조사자 ID를 의뢰서 그대로 옮긴다. 명단과 자리 수가 다르면 거절한다 |
| `scenario` | 필수 | 등록 | 2장. **여기에는 이 규격에 적힌 필드 말고는 넣지 않는다** (모르는 필드가 하나라도 있으면 거절) |
| `figures` | 선택 | 명령 | 3장. 싸우거나 수치가 필요한 인물·동물 |
| `spells`, `tomes` | 선택 | 명령 | 3장 |
| `extensions` | 선택 | 엔진·키퍼 운영 | 6장 |
| `refs` | 선택 | 검사 | `{항목id: {book: "책의 절 제목", ledger: ["org_…"], rule: "K p.124"}}` |

`book.work`의 다섯 값은 의뢰 자료의 `bookWork`를 글자 그대로 옮긴다(번역·다듬기 없이). 게임에서 고른 작품·판본과 다르면 `WORK_MISMATCH`로 거절한다.

### 무대와 수치 기준

작품의 무대는 무엇이든 된다(고대·중세·근대·현대·SF). 규칙과 수치는 `book.rulesEra`(`"1920s"` 과거 무대, `"modern"` 현대·미래 무대)의 7판 그대로이고, **이름과 로어만** `book.setting`으로 바꾼다. 시대마다 새 규칙이나 새 표를 만들지 않는다. 참조와 id는 바꾸기 전의 룰북 이름을 쓴다.

| `book.setting` 필드 | 필수 | 내용 |
|---|---|---|
| `label` | 필수 | 화면에 보일 무대 이름 |
| `lore` | 선택 | 플레이어가 읽어도 되는 세계 설명 |
| `money` | 선택 | 돈의 단위 이름. 금액은 그대로 |
| `names.skills` | 선택 | `{"Drive Auto": "마차 몰기"}` 룰북의 영어 기능 이름 → 보일 이름 |
| `names.occupations` | 선택 | `{직업id: 보일 이름}` |
| `names.items` | 선택 | `{상점의 물건 이름 또는 무기 id: 보일 이름}` |
| `replace.skills` | 선택 | 그 무대에 **없는** 기능 → 대신하는 룰북 기능 또는 `null`. `{"Drive Auto": "Ride", "Firearms (Handgun)": "Firearms (Bow)"}` |
| `replace.items` | 선택 | 없는 물건·무기 → `goods`의 새 물건, 있는 물건, 상점의 무기(`w:bow`, `w:crossbow` …) 또는 `null` |
| `goods` | 선택 | 그 무대의 새 물건 `{이름: {price, use, group?, size?(worn·tiny·mid·hand), icon?, lore?}}` |

**없는 것은 이름만 바꾸지 말고 바꾼다.** 자동차가 없는 무대는 운전을 승마(`Ride`: 말·마차)로, 총이 없는 무대는 총기 기능을 `Firearms (Bow)`(활·석궁)로 대신한다. 총기 기능을 바꾸면 그 총들은 상점에서 저절로 빠지고, 지급품은 `replace.items`에 적은 것으로 바뀌거나 빠진다. 직업의 해당 기능 자리는 대신하는 기능이 되고, 대신할 것이 없거나 겹치면 자유 선택 한 칸이 된다. 새 무기 수치는 만들지 않는다. `Credit Rating`, `Cthulhu Mythos`, `Language (Own)`, `Dodge`는 뺄 수 없다.

게임이 작품을 고를 때 이미 세계 설정을 정했으면 그것이 우선하고, `rulesEra`는 같아야 한다. `settingNote`는 키퍼에게만 보이는 연대 차이의 메모다.

파일은 UTF-8의 순수 JSON이다. 주석, 끝 쉼표, 설명 문장을 섞지 않는다.

## 2. 공통 ID와 참조 규칙

- 형식: 소문자 영문으로 시작하고 소문자·숫자·밑줄만. `^[a-z][a-z0-9_]*$`
- 접두어: 장소 `pl_` · 인물·개체 `npc_` · 물건 `it_` · 단서 `cl_` · 단서의 길 `src_` · 상태 `fl_` · 사건 `ev_` · 결말 `end_` · 핸드아웃 `ho_` · 이미지 `img_` · SAN 노출 `san_` · 위험 `hz_` · 보상 `rw_` · 후속 추가 `add_` · 주문 `sp_` · 책 `tm_` · 원작 대조 `org_`
- ID는 **패키지 전체에서 하나씩**만 쓴다. (`src_`는 단서 안에서만 달라도 되지만, 전체에서 다르게 쓰는 것을 권한다.)
- 조사자 id는 받은 그대로 쓴다. 접두어 규칙을 적용하지 않는다.
- **편집 제목.** 집필 문서의 표시명 `원작명 리메이크`를 `book.title`과 `scenario.title`에 똑같이 쓴다. 예시는 `사일런트 힐 리메이크`다. `book.work`의 원작명과 판본 값, `bookId`와 `scenarioId`는 기존 규격의 의뢰값을 유지한다. 제목 규칙은 집필 산출물을 맞추는 기준이다.
- **책과 JSON은 같은 ID를 쓴다.** 책의 장소·인물·사건·단서·핸드아웃의 제목 옆에 `[pl_station]`처럼 적는다.
- 수정판에서 ID의 뜻을 바꾸거나 다시 쓰지 않는다. 없앤 ID는 비워 둔다.
- 참조는 모두 이 파일 안에 있는 ID여야 한다. 책에만 있는 대상을 가리키지 않는다.
- 책과 JSON이 다르면 **책이 기준**이며, JSON을 고친다.

## 3. 공개 정보와 키퍼 전용 정보

플레이어의 공유 화면에 그대로 뜨는 글은 아래뿐이다. **여기에는 아직 밝혀지지 않은 사실, 숨은 이름, 키퍼의 판단을 쓰지 않는다.**

| 공개 필드 | 뜨는 때 |
|---|---|
| `scenario.title`, `premise` | 시작부터 |
| `scenario.motives.<조사자>` | 시작부터 |
| `scenario.places.<id>.name`, `arrive` | 조사자가 그곳에 있을 때 |
| `places.<id>.when[].text` | 그곳에 있고 상태가 성립할 때 |
| `scenario.clues.<id>.text` | 단서를 얻었을 때 |
| `events[].effects[]`의 `{place, now}`의 `now` | 사건이 일어난 뒤 그 장소에 |
| `extensions.handouts.<id>.title`, `text` | 공개 조건이 성립한 뒤 |
| `extensions.images.<id>`의 그림과 `caption` | 공개 조건이 성립한 뒤 |
| `extensions.npcProfiles.<id>.takeover.publicIntro` | 인계 후보로 제시할 때 |

그 밖의 모든 글은 키퍼 전용이다. 특히 `truth`, `keeper`, `wants`, `knows`, `means`, `opens`, `how`, `closing`, `endings`, `events[].title`·`happens`, 인물·물건의 `name`과 `when[].text`. 공개 필드를 쓸 때는 "이 장면만 본 플레이어가 이미 알 수 있는가"를 확인한다.

## 4. `scenario` (등록)

| 필드 | 필수 | 형식·조건 |
|---|---|---|
| `scenarioId` | 필수 | id |
| `title`, `premise` | 필수 | 글, 공개 |
| `truth` | 필수 | 글. 시작 시점의 실상 |
| `startPlace` | 필수 | `places`의 id |
| `startTime` | 필수 | 0–1439. 하루의 분 (16:40은 1000) |
| `motives` | 필수 | `{조사자id: 글}`. 참가 조사자 전원 |
| `places` | 필수 | `{pl_: {name, arrive, keeper?, when?}}` |
| `routes` | 선택 | `[{from, to, minutes, unless?}]`. 양방향. `minutes`는 1 이상의 정수. `unless`의 상태가 **모두** 서면 닫힘 |
| `npcs` | 선택 | `{npc_: {name, at, wants, knows, means, keeper?, monster?, when?}}`. `at`은 장소 id 또는 `null`(아직 없음). `knows`는 글의 목록 |
| `items` | 선택 | `{it_: {name, at, keeper?, when?, ammo?}}`. `at`은 장소·인물·조사자 id 또는 `null`. 탄약 보급처는 `ammo: {fits: [무기 id], rounds: 1–999, sold?: true}`(맞는 총, 재고 수, 파는 곳이면 `true`, 가져가는 것이면 생략). 엔진이 그 자리의 재고에서 구매·습득만큼 한 번 줄이고 다시 채우지 않는다. 보이는 계기와 획득 조건은 물건의 `keeper`·`when`과 원고에 적는다 |
| `clues` | 필수 | `{cl_: {text, opens, key, sources}}`. 없으면 `{}` |
| `flags` | 선택 | `["fl_…"]`. 여기 선언한 상태만 쓸 수 있음 |
| `events` | 선택 | 시한 사건 |
| `endings` | 선택 | `[{id, title, keeper, all?, none?, after?}]`. `all`·`none`·`after` 중 하나 이상. `title`은 키퍼용. 플레이어가 해내는 결말은 그 일을 `all`의 상태로 적고, 뒤늦게 결과가 나타나는 일은 먼저 세우는 상태를 `requires`로 한 사건으로 적음(전원이 쓰러진 뒤에도 해낸 것으로 칠 수 있는 결말은 이런 것뿐) |
| `closing` | 선택(집필본에는 필수) | 언제 맺을 수 있고 해결·부분 해결·철수·방치 뒤에 무엇이 남는지 |

**지켜야 하는 조건**

- 모든 장소는 `startPlace`에서 `routes`로 이어져야 한다. 처음에 없는 길 너머의 장소는 `extensions.laterAdditions`에 둔다.
- 장소·인물·조사자의 id는 겹치지 않는다.
- `unless`·`requires`·`all`·`none`·`flags`는 하나여도 목록이다.
- `monster`는 `deep_one`, `ghoul`, `dark_young`, `mi_go`, `star_spawn`, `wolf`만. 그 밖의 존재는 `monster`를 쓰지 않고 `figures`에 수치를 둔다.

### `when` (장소·인물·물건)

`[{all?, none?, text?, keeper?}]`. `all`·`none` 중 하나는 필수, `text`·`keeper` 중 하나는 필수. 도중에 달라지는 사실은 고정 필드(`arrive`, `keeper`)가 아니라 여기에 쓴다.

### 단서

`sources`는 하나 이상: `{id, (at | npc | item 중 정확히 하나), how, skill?, difficulty?, minutes, unless?}`

- `skill`과 `difficulty`(`regular`·`hard`·`extreme`)는 함께 쓰거나 함께 뺀다. 둘 다 없으면 굴림 없이 얻는다.
- `skill`은 룰북의 영어 이름(`Spot Hidden`, `Library Use`, `Science (Biology)`) 또는 특성치(`INT`). 시트에 값이 비어 있는 `Appraise`는 쓰지 않는다.
- `minutes`는 0 이상의 정수이며 빼면 거절된다.
- `key: true`인 단서는 시작 때 닿을 수 있는 서로 다른 길이 둘 이상이거나, 굴림 없는 길이 있어야 한다.

### 시한 사건

`{id, at, title, happens, requires?, unless?, where?, place?, effects}`

- `at`은 시작 뒤 지난 분(1 이상). 다음 날 같은 시각은 +1440.
- 조건: `requires` 상태가 모두 서고, `unless`가 성립하지 않고, `where`(`{npc, at}` 또는 `{item, at}`)가 모두 맞을 때 일어난다.
- `place`: 장소 id 또는 목록. 거기 있는 조사자가 목격한다.
- `effects`는 목록(비어도 됨): `{set}` · `{clear}` · `{npc, to}` · `{item, to}` · `{place, now}`
- 사건은 **시각이 있는 일**만이다. 행동에 반응하는 일은 대상의 `keeper`에 적는다.

## 5. `figures`, `spells`, `tomes` (명령)

### `figures` → `coc_npc_create`

| 필드 | 필수 | 형식 |
|---|---|---|
| `npcId` | 필수 | `scenario.npcs`의 id |
| `name` | 선택 | |
| `era` | 필수 | `book.rulesEra`와 같게 |
| `characteristics` | 필수 | `STR, CON, SIZ, DEX, POW`는 1 이상 필수. `APP, INT, EDU`는 선택 |
| `hp` | 필수 | 1 이상 |
| `build` | 필수 | -2 이상 |
| `damageBonus` | 필수 | `"-2"`, `"-1"`, `"0"`, `"+1D4"`, `"+1D6"` … |
| `skills` | 선택 | `{"Fighting (Brawl)": 55, "Dodge": 30}`. 싸울 수 있으면 둘 다 |
| `attacksPerRound` | 선택 | 1–20 |
| `neverOutnumbered` | 선택 | true/false |

`figures`만 있으면 **맨몸 공격(1D3+DB)과 목록에 있는 무기**로 싸운다. 짐승의 물기처럼 고유한 공격, 이동력, 타고난 장갑은 같은 id로 6장의 `combatProfiles`에 적으면 가져올 때 수치에 합쳐진다.

### `spells` → `coc_spell_add`

`{spellId, catalogue}` 또는 `{spellId, spell:{name, mp, san, pow?, greater, casting}}`. `mp`·`san`은 숫자나 주사위 식, `casting`은 `"instant"`, `{"rounds": n}`, `{"minutes": n}`. `pow`가 있으면 `greater: true`.

### `tomes` → `coc_tome_add`

`{bookId, catalogue, spells?}` 또는 `{bookId, book:{title, language, san, cmi, cmf, rating, weeks}, spells?}`. `spells`는 위의 `spellId` 목록.

룰북의 값은 확인한 것만 쓴다. 모르면 비우고 편집 기록에 "확인 대기"로 남긴다.

## 6. `extensions`

모든 항목은 `{id: {…}}` 꼴의 묶음이다(`laterAdditions`, `lockedRoutes`는 목록).

### 공개 조건 `reveal`

목록이며 **하나라도** 성립하면 공개한다. 각 원소는 아래 중 정확히 하나.

| 원소 | 뜻 |
|---|---|
| `{"start": true}` | 첫 장면부터 |
| `{"clue": "cl_x"}` | 그 단서를 누군가 얻었을 때 |
| `{"event": "ev_x"}` | 그 사건이 실제로 일어났을 때 |
| `{"flags": ["fl_a","fl_b"]}` | 적은 상태가 모두 설 때 |
| `{"keeper": "언제 주는지"}` | 기계로 판단할 수 없어 키퍼가 직접 공개 |

### `handouts`

| 필드 | 필수 | 내용 |
|---|---|---|
| `title` | 필수 | 공개 제목. 제목이 진상을 알려 주지 않게 |
| `kind` | 필수 | `letter`, `record`, `news`, `telegram`, `map`, `testimony`, `picture` |
| `text` | `image`가 없으면 필수 | 플레이어가 읽는 실제 문구 전체 |
| `image` | 선택 | `img_` |
| `reveal` | 필수 | 공개 조건 |
| `to` | 선택 | `"discoverer"`(기본) 또는 `"all"` |
| `clues` | 선택 | 이 자료가 담은 사실의 `cl_` 목록 |
| `keeper` | 선택 | 해석, 오류, 훼손·분실 때의 처리 |

### `images`

| 필드 | 필수 | 내용 |
|---|---|---|
| `of` | 필수 | `pl_`·`npc_`·`it_`·`ho_` 중 하나의 id, 또는 조사자 id |
| `role` | 필수 | `place`, `portrait`, `sprite`, `enemy`, `encounter`, `item`, `map`, `handout` — 엔진이 여덟 역할을 모두 받는다(2026-12-10). `of`가 역할에 맞지 않으면 `ROLE_TARGET`(`sprite`·`enemy`는 NPC, `encounter`는 `kind: picture` 자료, `item`은 물건). `coc_screen_show`의 `stageFor`·`imageId`와 형상 전환은 아직 없다(구현 계획서 §3.5, 후속) |
| `sourcing` | 필수 | `generate`(새로 그림), `original_work`(확정 판본의 원작 이미지), `silhouette`(공통 실루엣) |
| `brief` | `generate`·`original_work`면 필수 | 무엇이 보여야 하는지, 원작이면 판본과 장면 위치. 숨은 것을 그리지 않는다 |
| `caption` | 선택 | 공개 글 |
| `reveal` | 필수 | 공개 조건 |

엔진용 JSON에 역할과 연결 대상을 기록한다. `place`는 장소 ID의 인물 없는 배경, `portrait`는 개별 인물 프로필, `sprite`·`enemy`는 실제 NPC ID의 투명 PNG 또는 WebP다. 형상이 바뀌어도 같은 개체 ID에서 현재 `imageId`를 바꾼다. 조우 삽화는 `role: encounter`로 두고 `of`에는 `kind: picture` 자료 ID를 둔다. 자료의 `image`도 이 삽화 ID를 가리킨다. 각각 별도 파일과 이미지 ID를 사용하고 일반 지도와 자료는 `map`·`handout`을 쓴다. 개별 등록 경로에서는 `data:image/png|jpeg|webp;base64`를 붙일 수 있다.

조우의 원고와 자산 연결표에 장소·공개 계기·목격 대상(실게임 조사자 ID 또는 원고 시험의 자리와 조건)·표시 개체와 형상·이탈 및 공개 변경 조건을 같은 ID로 기록한다. 편집 메모는 원고와 연결표에 보존한다. 해당 조사자에게 이미지와 자료가 모두 공개되면 열 수 있다. 닫을 때 카드가 최신 위치·형상·공개 상태를 읽는다.

### `looks` (외형 참고)

`{조사자id 또는 npc_id: {reference, nationality, source, note?}}`. **모든 조사자**와 **모든 주요 인물**(`npcProfiles`에서 `kind: "person"`, `major: true`)에게 필수다.

- `reference`: 실존 배우·유명인 한 명. `nationality`: 그 사람의 국적·인종.
- `source`: 의뢰한 판본의 원작에 그 인물을 연기한 배우가 있으면 **반드시 그 배우**를 쓰고 `"original_cast"`. 배우가 없는 매체(소설·게임 등)나 창작 인물·조사자는 `"chosen"`으로, 세계관과 그 인물의 성격·나이·분위기에 가장 어울리는 배우를 고른다.
- 고르게 하지 않고 이미지 요청에 바로 쓴다. 배우가 누구인지 확인할 수 없으면 지어내지 말고 `"chosen"`으로 한다.

### `npcProfiles` (인계와 이미지)

모든 `scenario.npcs`의 인물에 적는 것을 권한다.

| 필드 | 필수 | 내용 |
|---|---|---|
| `kind` | 필수 | `person`, `animal`, `creature` |
| `major` | 필수 | 개별 이미지를 받는 주요 인물인가. 아니면 실루엣 |
| `image` | 선택 | `img_` |
| `takeover.eligible` | 필수 | 조사자 교체로 이어받을 수 있는가. `person`만 true 가능 |
| `takeover.reason` | 필수 | 되는/안 되는 이유. 사건의 진상·해결을 쥔 **핵심 인물은 false** |
| `takeover.joinReason` | eligible이면 필수 | 합류할 이유 |
| `takeover.availableWhen` | 선택 | `{all?, none?}`. 이미 등장했고 아직 가능한 상태 |
| `takeover.publicIntro` | eligible이면 필수 | 플레이어가 고를 때 보는 소개. 비밀 없이 |
| `takeover.sheetSeed` | eligible이면 필수 | `{age, gender, occupation, skills, characteristics?}`. 책이 정한 값. 나머지 시트는 인계할 때 채운다 |
| `takeover.knows` | eligible이면 필수 | 이어받은 플레이어에게 알려 줄 사실의 목록. **그 인물이 실제로 아는 것만** 적는다. 그 인물이 출처인 단서가 있다고 저절로 알게 되지 않는다(이 목록이나 플레이에서 안 것을 키퍼가 기록한다) |

이어받는 인물의 위치·부상·소지품은 그때의 플레이 상태를 쓰므로 여기에 적지 않는다. 시트의 나머지는 인계하는 순간 만들고 `sheetSeed`의 값은 고정한다. `npcProfiles`에 없는 인물은 이어받을 수 없다.

### `combatProfiles`

`{npc_: {mov, swim?, fly?, armor?:[{name, points}], attacks:[{id, name, skill, damage, db, impales, perRound?, onHit?, keeper?}], behaviour, leaves}}`

- `attacks`를 하나라도 적으면 **맨몸 공격을 대신한다**(주먹질도 하는 인물이면 그것도 한 항목으로 적는다). 비워 두면 맨몸과 목록 무기를 쓴다.
- 고유 공격은 **근접만**이다. 쏘거나 뿜는 공격은 목록의 무기가 아니면 `keeper` 글과 `hazards`로 적는다.
- `id`는 그 인물 안에서만 겹치지 않으면 된다. 게임에서는 `npc_dog.bite`처럼 부른다.
- `damage`는 주사위 식(`"2D6"`, `"1D8+2"`), `db`는 `"full"`, `"half"`, `"none"`.
- `skill`은 `figures.skills`에 있는 `Fighting` 계열 기능.
- `perRound`: 한 라운드에 한 번만 하는 공격이면 `1`, 아니면 적지 않는다. 라운드당 총 공격 횟수는 `figures.attacksPerRound`.
- `onHit`: `{poison: "very_mild"|"mild"|"strong"|"lethal"}`. 맞으면 키퍼에게 알려지고, 독은 7판의 독 규칙으로 키퍼가 처리한다(`very_mild`는 선택 규칙을 켠 게임만).
- `armor`: `[{"name": "두꺼운 가죽", "points": 3}]`.
- `monster`로 정한 룰북의 괴물은 룰북의 공격·장갑·이동력을 쓰며, 여기 적은 값은 쓰지 않는다. 자기 수치의 괴물은 `monster` 없이 `figures`로 적는다.
- `behaviour`: 노리는 대상과 접근 방식. `leaves`: 물러나거나 끝나는 조건.

### `sanity` → `coc_san_request`의 입력

| 필드 | 필수 | 내용 |
|---|---|---|
| `source` | 필수 | 실제로 접한 광경 (키퍼용) |
| `goal` | 필수 | 플레이어가 읽는 한 줄 (공개) |
| `loss` | 필수 | `"성공/실패"`. 예 `"0/1D4"`, `"1/1D6+1"` |
| `mythos` | 필수 | true/false |
| `creature` | 선택 | 같은 종의 누적 상한에 쓰는 이름 (신화 존재) |
| `undeniable` | 선택 | `mythos`가 true일 때만 |
| `when` | 필수 | `{place?, npc?, event?, flags?, note}`. 누가 언제 접하는지 |

노출 id(`san_`)가 곧 조우의 이름이다. **같은 공포는 같은 id**를 써서 한 사람이 두 번 굴리지 않게 한다.

### `hazards`

`{source, goal?, when:{…, note}, roll?:{skill, difficulty}, damage?:{dice | severity | amount}, poison?:{band}, onSuccess, onFail}`

`severity`는 `minor`, `moderate`, `severe`, `deadly`, `terminal`, `splat`. `damage`는 셋 중 정확히 하나.

### `rewards` → `coc_scene_end`에서 한 번 정산

`{occasion, dice, when:{all?, none?}, endings?, keeper}`. `dice`는 `"1D6"`, `"1D4+1"` 꼴. SAN이 아닌 보상(물건·돈·관계)은 `keeper`에 적고 `dice`를 뺀다. 사건이 맺힐 때(`coc_scene_end`) 엔진이 그때의 상태로 `when`과 `endings`를 대조해 한 번 정산한다. `occasion`은 공유 화면에 보이고 `keeper`는 보이지 않는다.

### `lockedRoutes`

`[{from, to, minutes, requires:["fl_x"], note}]`. 발견·해제 뒤에 열리는, **이미 있는 두 장소**의 길.

### `laterAdditions` → `coc_scene_extend`

`[{id, when, why, add:{places?, routes?, npcs?, items?, clues?, flags?}}]`

숨은 장소처럼 처음에는 닿는 길이 없는 것을 둔다. `add`의 모양은 `scenario`와 같고, 같은 조건 검사를 받는다. 시각이 정해진 `events`는 넣지 않는다(보탤 때 이미 지난 시각이면 거절된다).

### `roles`

선택. `{조사자id: {public?, needs?, alternatives?, keeper?}}`. 키는 `investigatorIds`의 id다. `public`(300자 이하, 공개)은 이 이야기에서 그 조사자의 자리, `needs`는 `{occupations?:[직업 이름], skills?:{기능: 최저값}}`, `alternatives`는 `needs`가 있을 때 1~6개의 `{occupations?, skills?, note?}`, `keeper`는 키퍼만. 각 조사자는 자기 자리의 `needs`나 대안 하나에 맞아야 한다(아니면 `ROLE_UNFILLED`). 의뢰서의 시트를 보고 쓴다. 누가 할지 모르는 준비된 사건 파일의 같은 필드는 엔진 문서 SCENARIO_FIELDS.md "역할과 대안".

### `prologue`

`{lines:["…"], firstGoal, firstPlace, intros:{조사자id:"…"}, firstTargets:["…"]}`. 모두 필수(`firstPlace`만 생략 가능). `firstPlace`는 `scenario.startPlace`와 같아야 함. 게임 시작 흐름(원작 선택 → 의뢰)으로 쓰는 파일에는 반드시 넣음. 전부 이번 판에 참가한 플레이어가 읽는 공개 글이다.

- `lines`: 공개 문단 2~8개(각 600자 이하). 1인은 지금 선 곳과 그 조사자가 여기 온 이유, 2~3인은 여기에 합의된 관계와 함께 온 이유를 담는다.
- `firstGoal`: 당장의 첫 목표 한 줄(300자 이하). 1인은 개인 목표, 2~3인은 공동 목표.
- `intros`: `investigatorIds`의 조사자마다 하나(400자 이하). 그 사람이 누구이고 지금 무슨 일을 맡고 있는지, 이름·직업과 플레이어들이 공개로 정한 것으로 쓴다. 화면에는 그 조사자 이름 뒤에 붙는다. 의뢰서의 「관계와 동기 (비공개)」는 각자의 배경 기록이라 공개 소개로 옮기지 않는다: 시트 배경의 한 구절을 그대로 옮기면 `PRIVATE` 오류로 거절된다. 이 검사는 실수로 복사한 문구만 잡으므로, 공개 소개의 출처는 집필자가 지킨다.
- `firstTargets`: 첫 장소에서 말을 걸거나 살펴볼 수 있는 사람·물건 1~6개(각 200자 이하). 공동 상황의 일부로 프롤로그 끝에 「먼저 닿을 수 있는 것」 한 줄로 읽히며, 단추나 상시 행동 메뉴가 되지 않는다.

조사자별 개인 이야기와 시작 아이템 선택은 쓰지 않는다. 형식이 틀린 필드는 모두 그 경로를 단 오류로 한 번에 돌아오고, 지금 판과 보관함은 바뀌지 않는다.

### `replacementMotive`

글 하나. 도중에 들어오는 새 조사자에게 보여 줄 참여 이유(공개). 진상을 담지 않는다.

## 7. 오류 응답

가져오기는 오류를 **한 번에 모두** 돌려준다. 아래 JSON을 그대로 집필 모델에게 보낸다.

```json
{
 "ok": false,
 "bookId": "example_lamp",
 "revision": 1,
 "errors": [
  {
   "severity": "error",
   "code": "REF_MISSING",
   "itemId": "cl_ledger",
   "path": "scenario.clues.cl_ledger.sources[1].at",
   "got": "pl_cellar",
   "problem": "없는 장소를 가리킨다",
   "fix": "scenario.places에 pl_cellar를 추가하거나, 있는 장소 id로 바꾼다"
  }
 ]
}
```

| `code` | 심각도 | 뜻 |
|---|---|---|
| `JSON_PARSE` | error | JSON이 아님 |
| `UNKNOWN_FIELD` | error | 규격에 없는 필드 |
| `MISSING` | error | 필수 필드 없음 |
| `TYPE` | error | 값의 형식·범위가 다름 |
| `ID_FORMAT`, `ID_DUPLICATE` | error | id 규칙 위반 |
| `REF_MISSING` | error | 없는 id를 참조 |
| `INVESTIGATOR` | error | 받은 조사자 id와 다름, 동기·외형 참고 누락 |
| `LOOK_MISSING` | error | 주요 인물의 외형 참고 누락 |
| `SETTING` | error | 세계 설정이 틀리거나 게임에서 정한 수치 기준과 다름 |
| `ENGINE` | error | 위의 검사를 지났으나 엔진이 거절함. `problem`에 엔진의 이유 |
| `UNREACHABLE_PLACE` | error | 시작 장소에서 닿지 않음 |
| `KEY_CLUE_ONE_WAY` | error | 핵심 단서의 길이 하나이고 굴림이 필요 |
| `SKILL_UNKNOWN` | error | 없는 기능 이름 |
| `FIGURES_MISSING` | error | 공격이나 수치를 전제하는데 `figures`·`monster`가 없음 |
| `FORMAT_LOSS`, `FORMAT_DICE` | error | SAN 손실식·주사위 식 오류 |
| `WORK_MISMATCH` | error | 고른 작품과 `book.work`가 다름. 의뢰 자료의 `bookWork`를 그대로 옮긴다 |
| `NEVER_REVEALED` | error | 어떤 조건으로도 공개될 수 없는 자료 |
| `PUBLIC_LEAK` | warning | 공개 글에 숨은 이름이나 사실이 보임 |
| `NOT_YET_AUTOMATIC` | warning | 키퍼 운영 항목(0장). 고칠 것 없음 |
| `UNUSED` | warning | 룰북의 괴물에 적어 쓰이지 않는 공격·장갑 |

**집필 모델에게 함께 보내는 지시**

> 아래 오류를 고쳐 `scenario-package.json` 전체를 다시 출력하라. ID는 바꾸지 말고 `book.revision`을 1 올려라. 오류와 관계없는 내용은 그대로 둔다. 고친 것이 책의 사실에 영향을 주면 해당 절의 수정문도 함께 내라. 확인할 수 없는 값은 지어내지 말고 무엇이 필요한지 적어라.

오류 응답은 게임에 올리기 전의 형식 확인이다. 시작한 뒤의 책은 정본이며 고쳐 다시 올리지 않는다.

## 8. 납품 전에 스스로 확인할 것

1. 책의 모든 장소·인물·단서·사건·핸드아웃 ID가 JSON에 있고, 반대도 같다.
2. 모든 참조가 존재한다. 모든 장소에 닿는다.
3. 핵심 단서마다 둘째 길 또는 굴림 없는 길이 있다.
4. 공개 필드를 처음부터 순서대로 읽어도 진상이 드러나지 않는다.
5. 공격할 수 있는 개체마다 `figures`(또는 `monster`)와 `combatProfiles`가 있다.
6. SAN·피해·보상의 수치가 책의 표와 같다.
7. `closing`이 해결·부분 해결·철수·방치를 모두 다룬다.

## 9. 이미지 포함 시나리오 ZIP 납품과 카드 연결 계약

집필 프로젝트는 책의 최종 개정에서 PDF와 개별 이미지, 엔진 등록 자료를 같은 ZIP으로 납품한다. 이 절은 집필 출력과 준비 카드의 연결 계약이다. 준비 카드의 시나리오 접수(`trpg_v2_scenario_zip`)는 `scenario-package.zip`을 나눠 받아 파일·참조·공개 범위를 모두 검사하고, 통과한 때에만 JSON 등록과 그림 연결을 한 번에 반영한다. 하나라도 틀리면 아무것도 등록하지 않고 시트·선택은 그대로 둔 채 오류 목록과 수정 요청을 돌려준다. `scenario-preview.zip`은 원고 검수용으로만 열고 판을 등록하지 않는다. 기존 경로도 그대로 쓴다: 엔진용 JSON 본문만 접수(`coc_package_import`)하고, 그림은 그 뒤 `img_` ID에 하나씩 붙인다(키퍼 `coc_image_attach`, 플레이 중 추가 그림 포함).

| ZIP 안의 항목 | 용도 |
| --- | --- |
| `scenario-package.json` | **실게임용 ZIP에만 필수.** 기존 1~8절 형식의 엔진 등록 자료. `book.work`, `book.revision`, 확정 `investigatorIds`를 일치시킨다. |
| `asset-manifest.json` | ZIP 루트의 파일 연결표. ZIP 종류, 책 제목·판본·개정, 각 `img_`의 실제 파일 경로와 공개 범위를 적는다. |
| `keeper-book.pdf`, `player-handouts.pdf` | 같은 버전의 키퍼용 전체 원고와 실제로 건넬 지면의 모음. 카드에는 플레이어가 얻은 낱장 이미지가 표시된다. |
| 원작 기틀 개요·시나리오 반영표·편집 기록 PDF | 원작 근거와 갈래·이미지·실제 지면의 대조 기록. PDF 이름은 기존 납품명을 사용한다. |
| `assets/` | 배경·조사자 및 주요 NPC 초상·지역 지도·실내 평면도·단서 문서/사진의 최종 PNG·JPEG·WebP. 일반 NPC는 공통 실루엣을 사용한다. |

가져오기용 이름은 `scenario-package.zip`이다. 시트 없이 진행하는 품질 시험은 `scenario-preview.zip`으로 납품하고 실제 등록 JSON을 생성하지 않는다. 시트 미확정 조사자에게는 등록 ID와 초상 연결을 임의로 배정하지 않는다. 시험 ZIP에는 만들 수 있는 주요 NPC와 장소, 지도·평면도·문서의 실제 그림과 PDF가 모두 들어간다. 시트와 판이 정해지면 같은 그림을 살려 실게임 ZIP을 만든다.

### 조사자 미연결 기본본과 등록 검수

시트가 없는 집필 시험도 원고·이미지와 함께 조사자 미연결 시나리오 JSON, `asset-manifest.json`, 등록 검수표를 납품한다. `scenario-preview.zip`에는 확정 시트용 `scenario-package.json`을 넣지 않는다. 기본본에는 두 슬롯의 역할·공동 계기·개별 동기 틀·대안과 장면·자산 연결을 준비하고, 확정 시트에서 게임이 결합할 ID·개인 동기·공개 소개·소지 및 공개 대상을 검수표에 적는다. 실제 조사자 ID나 비공개 배경을 미리 만들어 넣지 않는다.

최신 패키지 검사는 공개 프롤로그 `lines` 2~8개, `firstGoal`, 조사자별 공개 `intros`, 첫 장소의 `firstTargets` 1~6개를 요구한다. 공개 소개는 확정 시트와 플레이어가 공개로 정한 정보에서 연결한다. `firstPlace`를 쓸 경우 `startPlace`와 같다. 첫 이동의 출발·도착·통과 조건과 시간 단위를 원고와 대조하고, 행동·라운드 단위를 검사 통과용 정수 분으로 바꾸지 않는다. 미지원 항목은 실패 경로와 함께 기록한다.

검수표에 판본·참조·공개 범위의 전수 검사와 대상 커밋을 기록한다. 실게임 통과는 해당 빌드에서 시트 자동 결합 → 첫 선언과 이동 → 단서·물건 인계·조우 → 본편 이어하기를 실행한 뒤 표시한다. r11은 이 납품 형식과 검수 깊이의 기준이다. 시작 시각과 SAN 분류는 작품마다 따로 정한다.

### 지형 지도와 카드 자산의 최종 파일

- 지역 지도는 실제 도로·구역과 장소의 상대 위치를 표시한 단독 지면이다. 상자식 키퍼 통행도는 별도의 운영 자료이며 지역 지도에 대신 연결하지 않는다. 층·방·문을 따라가는 평면도도 별도 파일로 둔다.
- PDF의 여러 컷 모음은 키퍼용 참고 지면이다. 카드에서 쓸 주요 원작·창작 인물의 프로필, 장소별 배경, NPC·적 투명본과 조우 삽화, 지역 지도, 평면도, 문서는 각각 별도 최종 파일과 이미지 ID가 있다. 공동 누락 검사는 장소·인물의 실제 등장표를 거슬러 올라간다. 각 파일은 실제 장면과 자료 보기 크기에서 선명도·잘림·텍스트를 확인한다.
- 키퍼용 관계도·도면과 플레이어용 자산은 실제 용도에 맞춰 공개 범위를 구별한다. 탐색 전의 원작 인물 정체와 지형의 비밀을 이미지 이름·썸네일·공개 파일 주소로 먼저 드러내지 않는다. 편집 기록에 최종 픽셀 크기·표시 대상·공개 시점·검수 결과를 둔다. 기존 manifest 필드와 실게임용 공개 참조를 그대로 사용한다.

### 아이템 그림과 기존 파일 재사용

일반 장비는 공용 색인의 `itemKey`와 시대, 무기는 `w:<무기 ID>`와 시대를 짝으로 확인한다. 시나리오 전용 물건은 카드 연결용 `role: item` 이미지의 `of`에 시나리오 물건 ID를 지정하고 같은 이미지 ID를 완성 ZIP의 자산 연결표에 기록한다. 발견이나 공개 대상은 시나리오 조건을 따르고 가방에는 실제 소지한 조사자의 물건과 그림만 표시한다. 공용 카탈로그의 전체 파일을 시나리오 ZIP에 동봉할 필요는 없다.

집필 전 판의 물건 목록을 공용 및 시나리오 자산 색인과 대조한다. 같은 물건의 외형과 시대가 맞으면 최종 파일을 꺼내 해당 판의 물건 ID로 다시 연결한다. 고유 각인·손상 등이 단서인 물건은 기존 파일의 실제 지면과 그 판의 공개 조건을 함께 대조한다. 이 연결 역할은 엔진·카드 구현 인계와 함께 적용한다.

### 완성 ZIP 단일 가져오기와 조우·아이템 자동 연결

집필팀이 `scenario-package.json`의 `extensions.images`에서 각 이미지의 역할, 실제 대상 ID, 공개 조건을 정한다. `asset-manifest.json`에는 같은 이미지 ID, ZIP 안 파일 경로, 배포 범위를 적는다. 플레이어는 카드에서 완성 ZIP 하나를 골라 등록한다. 집필팀이 정한 연결은 그 등록에서 함께 적용한다.

- **조우 삽화.** `role: encounter`의 `of`는 연결된 `kind: picture` 자료 ID다. 자료의 `image`는 다시 같은 이미지 ID다. 목격한 조사자에게 공개하고, 열면 무대 NPC·적을 가린다. 닫을 때는 현재 조사자·장소·공개 상태를 읽는다.
- **시나리오 아이템.** `role: item`의 `of`는 시나리오의 실물 아이템 ID다. 최초 위치 또는 소지자와 실제 이동·인계·소진은 사건의 상태로 처리한다. 이미지의 등록은 소지나 공개를 확정하지 않는다. 가방은 실제 소지와 이미지 공개 조건이 맞을 때 그 파일을 표시한다.
- **검사와 적용.** 존재하는 대상·역할·공개 조건 및 파일을 먼저 검사한다. 연결 오류에는 파일, 이미지 ID, 대상 ID, 이유를 표시한다. 오류가 있으면 해당 ZIP에 의한 판 등록과 이미지 연결을 부분 적용하지 않는다. 키퍼 전용 파일은 플레이어에게 제공하지 않는다. `scenario-preview.zip`은 검수 자료로 읽고, 자동 연결 시험은 등록 JSON이 든 `scenario-package.zip`으로 한다.

### 이미지 연결표 `asset-manifest.json` 초안

- 최상위 필드는 `version: 1`, `mode: "play" | "preview"`, `book: {title, edition, revision}`, `assets: [...]`다. `book` 표기는 책·편집 기록과 같고 `revision`은 실게임 ZIP의 `scenario-package.json`과 일치한다.
- `assets` 원소는 `{imageId, path, visibility}`다. `imageId`마다 실제 파일은 하나다. `path`는 `assets/` 아래의 ZIP 내부 상대 경로다. `visibility`는 `player` 또는 `keeper`다. 파일명과 경로에 플레이어에게 숨길 사실을 담지 않는다. 외부 URL, 절대 경로, `..` 경로, 스크립트나 실행 파일, 비밀번호로 잠근 자료는 넣지 않는다.
- 실게임에서 `visibility: "player"`인 그림은 기존 `extensions.images[imageId]`가 대상(`of`)·역할(`role`)·공개 조건(`reveal`)을 결정한다. 배경은 실제 장소와 장면, 초상은 해당 조사자나 NPC, 지도·평면도·문서는 키퍼가 공개할 핸드아웃과 연결한다. `extensions.handouts[ho_id].image`는 같은 이미지 ID를 가리킨다. 이미지 파일의 실제 데이터는 ZIP에 있다. 엔진용 JSON에 바이너리·URL·새 필드를 추가하지 않는다.
- `visibility: "keeper"`인 평면도나 지도는 키퍼북·편집 기록에서 참조한다. 공개 조건을 탐색해 이 파일을 플레이어에게 내려 보내지 않는다. 같은 장소에 속한 자료라도 키퍼용 전체 도면과 공개용 도면은 각각 ID와 파일을 갖는다. 플레이어 자료 PDF 역시 이후 공개될 쪽을 포함하기 때문에 전체를 카드에 자동 표시하지 않는다.
- 원고 시험의 ID는 책과 PDF 쪽에 연결한다. 시험용 ID는 실제 `investigatorIds`가 아니다. 기능 검수용 ZIP 하나를 만들었다고 실제 가져오기나 카드 표시가 검증됐다고 기록하지 않는다.

연결표의 예시는 다음과 같다. 실게임에서 `img_school_hall`과 `img_hall_notice`의 공개 연결은 엔진 JSON에 있고, 전체 평면도 `img_school_full_plan`은 키퍼북이 참조한다.

```json
{
  "version": 1,
  "mode": "play",
  "book": {"title": "메이플워드 리메이크", "edition": "집필 예시", "revision": 1},
  "assets": [
    {"imageId": "img_school_hall", "path": "assets/school-hall.webp", "visibility": "player"},
    {"imageId": "img_hall_notice", "path": "assets/hall-notice.png", "visibility": "player"},
    {"imageId": "img_school_full_plan", "path": "assets/school-full-plan.png", "visibility": "keeper"}
  ]
}
```

### 제작자가 최종 ZIP을 검수하는 순서

1. 압축을 다시 열어 모든 경로와 PDF·이미지가 실제로 읽히는지 확인한다. 중복 ID, 빠진 파일, 빈 그림, 다른 개정의 파일을 찾고 고친다. `extensions.images`와 `extensions.handouts`를 거슬러 가며 금방 발견할 것, 아직 미공개인 것, 키퍼 전용인 것을 대조한다.
2. 장소의 배경에 보이는 입구·방향·주요 시설을 지도·평면도와 맞춘다. 인물·문서의 윤곽과 글자·숫자가 카드의 일반적인 보기 크기에서 읽히고, PDF와 낱장 이미지가 같은 자료인지 직접 연다. 대표 장면의 배경, NPC 발화의 초상, 각각의 지도·평면도와 단서 문서 공개를 원고에서 한 번씩 추적한다.
3. `mode: "play"`와 `mode: "preview"`를 분명히 적고, 실제 가져오기 확인 여부와 결과를 편집 기록에 남긴다. 게임용 가져오기는 파일과 참조 검사를 모두 통과한 다음에만 판에 반영한다. 일부 파일이 잘못되면 시트·선택은 유지하고 문제 파일·이미지 ID·연결 대상·이유와 다시 시도할 조작을 보여 준다.
