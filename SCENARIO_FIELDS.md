# 사건 등록 필드 (`coc_scene_register`의 `scenario`)

우리 구현의 저장 형식이다. 책의 형식이 아니다. 만드는 기준은 [SCENARIO_CRITERIA.md](SCENARIO_CRITERIA.md). 적지 않은 이름의 필드는 거절한다.

**준비된 시나리오(`scenarios/<id>.json`)는 손으로 등록하지 않는다.** 메인 화면의 준비된 시작(`trpg_v2_games_prepared`)이나 키퍼의 `coc_prep_prepared{title, id, scenario}`가 파일을 판에 함께 저장하고, 자리마다 시트가 확정되면 엔진이 아래 `roles`로 시트에 묶어 공동 프롤로그와 함께 등록한다(전부 아니면 전무). 묶지 못하면 이유가 `coc_prep_view`의 `preparedBlocked`에, 제목만 남은 예전 저장은 `preparedStored:false`로 나오고, 키퍼는 `coc_prep_begin{scenario?}`로 연다. 그때 `coc_scene_register`를 부르면 거절된다.

호출(키퍼가 직접 쓴 사건): `coc_scene_register{requestId, scenario, investigatorIds, prologue?}`. 직접 쓴 사건에 `prologue {lines, firstGoal}`를 주면: lines는 공개 문단 2~8개(각 600자 이하)이고 만들어진 조사자 모두의 이름이 들어가야 하며, 1인은 개인의 참여 이유, 2~3인은 이미 정한 관계와 함께 온 이유를 쓴다. firstGoal은 이번 판 첫 목표 한 줄(300자 이하). 준비된 사건 파일의 `prologue`는 선택이다(아래 표). 개인 사연은 넣지 않는다. 있으면 오프닝(premise) → 프롤로그 → 본편 순서로 열린다. 사건 파일의 motives가 `ada`/`ben`처럼 만들어진 id와 다르면 순서대로 이어 준다. 조사자 id는 `coc_roll_view`의 `investigators`에 있다. **만들기 전에 조사자마다 `coc_keeper_sheet{investigatorId}`로 직업·특성치·기능치·Credit Rating·배경을 읽는다. 여기의 `skills`는 값이 정해진 것만이다. 없는 기능(예: `Fighting (Brawl)`, Demolitions)은 대개 기본치로 굴릴 수 있다. Appraise처럼 시트에 값이 비어 있는 기능은 굴림이 `unresolved_base`로 거절되며 이 도구에는 값을 정하는 길이 없으므로, 단서의 길로 삼지 않는다.** 누가 무엇을 잘하는지 모르고 단서에 판정을 걸지 않는다.

`unless`·`requires`·`all`·`none`·`flags`는 어디에 있든 **상태 이름의 목록**이다(하나여도 `["이름"]`). `events`·`routes`·`effects`·`endings`·`sources`·`knows`도 목록이다. id는 비어 있지 않은 글이면 된다(영문과 밑줄을 권한다).

**화면에 나오는 글**: `title`, `premise`, 각 조사자의 `motives`, 조사자가 지금 있는 장소의 `name`·`arrive`·`when[].text`, 알게 된 단서의 `text`, 사건 효과 `{place,now}`의 `now`, 선언의 `text`, 키퍼의 `coc_scene_narrate`와 결말 글. 여기에는 비밀을 쓰지 않는다. 나머지는 키퍼만 읽는다.

**고정 글과 지금의 글**: `arrive`·`keeper`·`wants`·`knows` 같은 고정 필드는 이야기 내내 그대로 읽힌다. 도중에 달라지는 사실(배가 있다, 상자가 닫혀 있다, 누가 깨어 있다)은 고정 필드에 쓰지 말고 `when`에 쓴다.

## 전체

| 필드 | 값 |
|---|---|
| `scenarioId` | id 문자열 |
| `title`, `premise`, `truth` | 글. `truth`는 키퍼만 |
| `startPlace` | `places`의 id |
| `startTime` | 시작 시각, 하루의 분 (19:00은 1140) |
| `motives` | `{조사자id: 글}`. 참가 조사자 전원. 첫 장면보다 먼저(공동 프롤로그) 읽히므로 여기서 부르는 인물은 누구인지와 함께 적는다([SCENARIO_CRITERIA.md](SCENARIO_CRITERIA.md) 「첫 화면의 글」) |
| `places` | `{id: {name, arrive, keeper?, when?}}` |
| `routes` | `[{from, to, minutes, unless?}]`. 양방향, `minutes` 1 이상. 모든 장소가 `startPlace`에서 이어져야 함. `unless`의 상태가 서면 길이 닫힘 |
| `npcs` | `{id: {name, at, wants, knows, means, keeper?, monster?, when?}}`. `at`은 장소 id 또는 `null`, `knows`는 글의 목록. `monster`는 `deep_one`, `ghoul`, `dark_young`, `mi_go`, `star_spawn`, `wolf` 중 하나. `monster`가 없는 인물의 `name`이 지난 판 조사자나 지난 판 다른 이야기의 인물 이름이면 거절(`npc_name_used`, 같은 `scenarioId`를 다시 하면 같은 사람): KEEPER_GUIDE_DRAFT.md "인물 이름" |
| `items` | `{id: {name, at, keeper?, when?, ammo?}}`. `at`은 장소·인물·참가 조사자 id 또는 `null`(시작할 때 지닌 것은 그 조사자 id). `ammo`는 탄약 보급처(2판): `{fits: [무기 id], rounds: 1–999, sold?: true}`. 맞는 총, 처음 수, 파는지(아니면 가져가는 것). 남은 수는 이야기에 따로 남고 다시 차지 않는다([HOUSE_CREATION.md](HOUSE_CREATION.md)) |
| `clues` | `{id: {text, opens, key, sources}}`. `opens`는 이 단서가 여는 다음 길(키퍼용). 밖에서 집필해 납품하는 새 원고는 `opens`를 `대결 이점: …`으로 시작한다(경로 단서는 `대결 이점: 없음(경로 단서 — 사유)`. 「CoC 엔진용 JSON 출력 규격」 §4 「단서」). 엔진은 글인지만 검사하므로 구형 사건 파일은 그대로 열린다 |
| `flags` | 상태 이름의 목록. 여기 적은 것만 쓸 수 있음 |
| `events` | 시한 사건의 목록 |
| `closing` | 글(선택). 키퍼만. 언제 맺을 수 있고 해결·실패·철수·방치 뒤에 무엇이 남는지. 만드는 기준에서는 적는다 |
| `endings` | 목록(선택). 비거나 하나여도 된다 |
| `crisis` | 객체(직접 등록에서는 선택, 가져오는 책의 `formatVersion` `"1.1"`에서는 필수). 최종 위기의 진입 조건과 해결 또는 결과 확정 조건. 아래 "`crisis`" |
| `roles` | 준비된 사건만(선택). `{쓴id: {public?, needs?, alternatives?, keeper?}}`. 아래 "역할과 대안" |
| `prologue` | 준비된 사건 파일만(선택). 지금 양식은 `{standard: 3, lines, firstGoal, intros, firstTargets}`: `standard: 3`을 적은 파일은 lines 2~8개, firstGoal, 쓴 자리(`motives`·`roles`의 id)마다 공개 소개 `intros`, 첫 대상 `firstTargets` 1~6개가 모두 있어야 하며(하나라도 빠지면 메인 화면에서 고를 때 거절되고 지금 판·보관함은 그대로), 화면에는 각자의 공개 소개가 그 조사자 이름 뒤에, 첫 대상이 「먼저 닿을 수 있는 것」 한 줄로 나온다(단추가 아니다). 이전 양식 `{lines?, firstGoal?}`과 prologue 없는 파일은 아래처럼 예전대로 읽는다. 이전 양식: 글 안의 `{쓴id}`는 그 자리를 맡은 조사자 이름으로 바뀐다(`roles`가 없으면 `motives`를 받은 조사자). 이름이 다 들어가면 그대로 쓰고, 아니면 엔진이 그 글에 이름과 각자의 `motives`를 붙인다. 시트의 배경(`Significant People`)은 비공개라 옮기지 않으며, 공개할 관계는 `lines`에 적는다. `firstGoal`이 없으면 목표 줄은 없다. 엔진은 관계·목표를 지어내지 않는다. 꼴이 틀리면 메인 화면에서 고를 때 거절된다 |

## 역할과 대안 (`roles`, 준비된 사건)

준비된 사건은 누가 할지 모른 채 쓴다. 파일은 조사자를 `ada`·`ben` 같은 **쓴 id**로 적는다. 쓴 id는 1~3개이고 실제 인원과 달라도 된다(아래 「묶는 순서」, 사용자 결정 2026-12-12: 어느 사건이든 1~3명이 한다)(`motives`의 키, `items[].at`, 사건 `where`의 `{item, at}`, 효과 `{item, to}`). 등록할 때 쓴 id마다 실제 조사자 한 명이 묶이고 그 사람에게 이유(`motives`)와 처음 지닌 물건이 넘어간다. 원작의 고정 사실·시대·무대(장소, 인물, 단서, 사건, 결말, `truth`)는 그대로다.

| 필드 | 값 |
|---|---|
| `public` | 300자 이하. 화면에 그 조사자 이름과 함께 나오는 이 이야기 속 자리(예: "마시의 기사를 쓰던 사람") |
| `needs` | `{occupations?, skills?}`. `occupations`는 시트의 직업 이름 목록(예: `["Doctor of Medicine"]`), `skills`는 `{기능 또는 특성치: 최저값}`(1~99). 둘 다 적으면 둘 다 맞아야 한다 |
| `alternatives` | `needs`가 있을 때만. 1~6개 `[{occupations?, skills?, note?}]`. 아무도 `needs`에 맞지 않으면 이 중 하나에 맞는 사람이 맡는다. `note`는 그때 키퍼가 읽을 운영 방법 |
| `keeper` | 300자 이하. 키퍼만 |

묶는 순서: 쓴 id와 같은 id의 조사자는 그 자리를 그대로 맡는다. 나머지는 `needs`가 있는 자리를 모두 채우는 배정 가운데 `needs`에 맞는 사람(3) > 대안에 맞는 사람(2) > 요구 없는 자리(1)의 합이 가장 큰 것, 같으면 자리 순서다. `needs`가 있는 자리를 누구도(대안으로도) 못 채워도 등록은 막히지 않는다: 역할은 제안일 뿐이라 그 자리는 `by: suggested`로 누군가에게 간다(사용자 결정 2026-12-12). 조사자가 쓴 자리보다 적으면 요구 없는 자리가 비고 그 자리의 물건은 `startPlace`에 놓인다. 많으면 남는 사람은 쓴 이유를 차례로 받고 물건은 받지 않는다. 묶인 결과는 키퍼의 `coc_scene_view`의 `roles`(누가 무엇으로 맡았는지, 대안의 `note`)에, `public`은 공용 화면의 `roles`에 나온다. 쓴 id는 화면에 나오지 않는다.

가져오는 책(패키지)에서는 같은 기록을 `extensions.roles`에 **자리 순서(`pc1`·`pc2`·`pc3`)로** 적는다(예전 형식의 책은 패키지의 `investigatorIds`로). 앉은 조사자가 자기 자리의 `needs`에도 대안에도 맞지 않으면 `ROLE_UNFILLED` 경고만 남고 가져오기는 막히지 않는다.

`items`·`flags`·`events`·`routes`·`npcs`는 비어도 되고 생략할 수 있다. `clues`는 비어도 `{}`로 적는다. `closing`·`endings`도 생략할 수 있다. 나머지는 필수다.

`truth`는 등록 때의 글이며 바뀌지 않는다. 시작 시점의 상황으로 적고, 지금의 상황은 `state`·`flags`에서 읽는다.

장소·인물·조사자의 id는 서로 겹치지 않는다.

물건 안에 물건을 두는 관계(가방 속의 목걸이)는 없다. 가진 사람이나 장소에 두고 `keeper` 줄에 적는다. 길(`routes`)은 조건으로 **닫을 수만** 있다. 발견해야 열리는 길은 처음에는 적지 않고, 발견한 때 `coc_scene_extend`의 `routes`로 보탠다. 그것이 어떤 장소로 가는 하나뿐인 길이면 그 장소와 거기 둔 것도 그때 함께 보탠다(닿지 않는 장소는 등록이 거절된다). 시작부터 닿아야 하는 중요한 단서는 그런 곳에만 두지 않는다. 이미 적은 사건에는 조건을 보태지 못하므로, 나중에 뜻을 잃을 수 있는 사건의 `unless`는 처음부터 적는다. 밀린(`held`) 사건을 손으로 반영했다면 `coc_scene_resolve`의 `{cancel}`로 거두고 이유에 그렇게 적는다(기록에는 거둔 사건으로 남는다).

## `when` (장소·인물·물건)

`[{all?, none?, text?, keeper?}]`. `all`의 상태가 모두 서 있고 `none`의 상태가 하나도 없을 때만 그 줄이 읽힌다. `all`·`none` 중 하나는 있어야 하고, `text`(화면과 키퍼)나 `keeper`(키퍼만) 중 하나는 있어야 한다. 인물·물건의 `text`는 키퍼의 장면 보기에만 나온다. `coc_scene_view`에서는 지금 성립하는 줄이 `state`로 온다.

## 단서의 `sources`

`[{id, (at | npc | item 중 하나), how, skill?, difficulty?, minutes, unless?}]`

- `skill`과 `difficulty`는 **함께 적거나 함께 뺀다**. 한쪽만 적으면 거절된다.
- 이미 있는 단서에 길을 더하려면 플레이 중 `coc_scene_extend`의 `sources`를 쓴다. 중요한 단서에는 굴림 없는 길도 하나 두는 것이 안전하다.
- 어떤 사람이 죽거나 구해지거나 물건이 없어지면 뜻을 잃는 길에는 `unless`를 단다.
- 장소에 둔 물건은 숨겼든 아니든 `coc_scene_view`에 함께 온다. 숨은 것은 `keeper` 줄에 적고, 손에 넣을 수 있는지는 키퍼가 판단한다. 한 장소의 안과 밖처럼 서로 보이지 않아야 하면 장소를 나눈다.
- `skill`은 영어 기능 이름(`Spot Hidden`, `Listen`, `Library Use`, `Psychology`, `Charm`, `Persuade`, `Fast Talk`, `Intimidate`, `Occult`, `Track` 등) 또는 특성치(`INT` 등). `difficulty`는 `regular`·`hard`·`extreme`. 둘 다 없으면 뻔한 단서.
- `minutes`는 **빼면 거절된다**(0 이상의 정수). 그 길에 드는 시간의 안내이고, 시간은 키퍼가 선언으로 넣어야 흐른다.
- `unless`의 상태가 서면 그 길은 사라진다.
- `key:true`인 단서는 시작 때 닿는 길(장소, 또는 어딘가에 있는 인물·물건)이 서로 다른 둘 이상이거나, 닿는 길에 굴림이 없어야 한다. 장소·인물·물건이나 기능이 다르면 다른 길로 센다. 같은 물건에 기능만 둘인 것은 검사는 통과해도 좋은 둘째 길이 아니다.

## `events`

`{id, at, title, happens, requires?, unless?, where?, place?, effects}`

- `at`은 시작 뒤 지난 분(1 이상). `title`·`happens`는 키퍼용.
- `requires`의 상태가 모두 서고 `unless`의 상태가 없고 `where`가 모두 맞으면 일어난다. 아니면 회피로 기록된다.
- `where`: `[{item, at} | {npc, at}]`. 그때 그 물건·인물이 그 자리에 있어야 한다. 키퍼가 옮긴 것을 사건이 되돌리지 않게 하려면 단다.
- `place`: 장소 id 또는 목록. 그때 거기 있는 조사자가 목격한다.
- 같은 분의 사건은 적은 순서로 일어난다.
- `place`가 없는 사건은 화면 기록에도 `untold`에도 남지 않는다. `coc_scene_proceed`의 `events`에서(다른 명령이 시간을 보냈다면 `coc_scene_view`의 `past`에서: 제목·내용과 일어났는지가 있다) 확인하고, 알릴 것이 있으면 직접 `coc_scene_narrate`한다.

## 효과 (`effects`, `coc_scene_resolve`도 같음)

`{set: 상태}` · `{clear: 상태}` · `{npc, to: 장소|null}` · `{item, to: 장소|인물|조사자|null}` · `{place, now: 화면에 더해지는 글}`

`coc_scene_resolve`에만: `{cancel: 사건id}`. 아직 오지 않은 사건(때가 되어 보류된 것 포함)을 거둔다. 사건의 효과에는 쓸 수 없다. 그 사건을 기다리던 조사자의 대기는 그 자리에서 끝나(`released`) 새 선언을 받는다.

마무리 방향(`closing`) 없이 등록한 사건에는 `coc_scene_extend`의 `closing`으로 나중에 한 번 적을 수 있다. 이미 적힌 것은 고쳐 쓰지 않는다.

`now`는 지나간 일의 기록으로 계속 남는다. "지금 어떻다"는 `when`에 쓴다.

## `crisis` (이 게임의 하우스룰, 사용자 결정 2026-12-12)

`{title, keeper, enter: [{id, all?, none?, place?, keeper}], settle: [{id, result: "resolved"|"failed", all, none?, keeper}]}`. 최종 위기가 무엇으로 시작되고(`enter` 중 하나) 무엇으로 결과가 확정되는지(`settle` 중 하나)를 상태와 장소로 적는다. `place`는 장소 id 하나 또는 목록이고, 이야기에 남아 있는 조사자가 그곳에 있어야 성립한다. `enter`는 `all`이 있거나 `place`가 `startPlace`가 아니어야 한다. `settle`의 `all`은 하나 이상이다. `resolved`는 해결(전투든 비전투든), `failed`는 실패했지만 결과가 확정된 경우다. 조건 id는 서로 겹치지 않는다. 글은 모두 키퍼만 본다.

엔진은 `scene.crisis`에 단계(`ahead` → `entered` → `settled`)와 전환 근거(`entered`·`settled`: `by` 조건 id, `minute`·`time`, `command`, `why`), 진입 뒤의 플레이 기록(`acts`)을 저장하고 `coc_scene_view`의 `crisis`로 보여 준다. 명령 하나에 한 단계만 움직이고, 결과 확정에는 진입 뒤의 선언·조사자 판정·전투·추격 중 하나가 필요하다(`failed`는 사건 발생이나 시간 경과도 인정). `settled` 전에는 `coc_scene_end`가 `crisis_ahead`·`crisis_open`으로 거절된다(`gameover: true`와 두 번째 확정 손실은 예외). `crisis`가 없는 사건에는 이 검증이 없다. 운영 순서는 운영서 「맺음」.

## `endings`

`{id, title, keeper, all?, none?, after?}`. `all`·`none`은 상태, `after`는 시작 뒤 지난 분. 셋 중 하나는 있어야 한다. 조건이 맞으면 `coc_scene_view`의 `endings`에 나온다. 모든 진행을 덮을 필요는 없다. 맞는 것이 없으면 `coc_scene_end`에 `title`과 `why`를 주고 그때의 결말을 짓는다. 위협이 남아 있는데 좋은 결말의 조건이 벌써 서지 않는지는 살핀다(`after`나 상태를 더한다). 허용은 끝내라는 뜻이 아니다.

## 길과 이동의 약속

- `travel`은 **직접 이어진 길 하나**만 받는다. 먼 곳은 구간마다 선언한다. 다음 행동을 미리 예약할 수 없다.
- 길은 닫힐 수만 있다. 어떤 일이 있어야 열리는 길은 그 일이 일어났을 때 `coc_scene_extend`로 보탠다.
- 함께 가는 인물은 따라 움직이지 않는다. 떠날 때 `{npc, to:null}`, 닿을 때 그 장소로 `coc_scene_resolve`한다. 그사이의 시간은 조사자의 이동 시간으로 센다.
- 누군가를 부축하는 것처럼 느려지는 사정은 길의 분에 반영되지 않는다. 그만큼의 행동(`act`)을 따로 선언한다.
- 길 위의 조사자는 `coc_scene_view`의 `elsewhere`에서 `at:null`과 `setOutFrom`으로, 화면에서는 "길 위"로 나온다.
- 전투에서 달아난 조사자는 하던 일이 끊기고 어느 장소에도 없다(`fleeing`). `coc_scene_escape{investigatorId, to, text, minutes?, reason?}`로 도착한 곳을 정해야 선언을 받고 시간이 흐른다. `to`는 달아난 자리(0분)거나 열린 길 하나로 이어진 곳(그 길의 분)이다. 길 위에서 달아났으면 그 길의 두 끝 중 하나이고 `minutes`와 `reason`을 준다. 분이 남으면 이동 중이 되어 `coc_scene_proceed`로 닿는다.

## 플레이 중의 도구

`coc_scene_view{place?, within?}` · `coc_scene_declare{investigatorId, activity: travel|search|talk|act|wait, text, to | minutes | until | untilEvent}` · `coc_scene_halt{investigatorId}` · `coc_scene_escape{investigatorId, to, text, minutes?, reason?}` · `coc_scene_carry{investigatorId, to?, carrierIds?, npcCarrierIds?, text, minutes?, reason?, resume?, turnBack?}` · `coc_scene_proceed{maxMinutes?}` · `coc_scene_resolve{why, effects}` · `coc_scene_reveal{clueId, investigatorId, sourceId?, checkId?}` · `coc_scene_share{clueId, from, to, means?}` · `coc_scene_narrate{text, entry?}` · `coc_scene_extend{why, add}` · `coc_scene_end{endingId | title+why, text, epilogues?}`. 전투 밖의 피해와 SAN 보상은 `coc_wound_damage{who, source, amount | severity | dice, armor?, armorApplies?}` · `coc_san_award{investigatorIds, dice, occasion}`. 모두 `requestId`를 받는다(`view` 제외). 대기 중인 굴림은 그 결과가 닿는 것(사건, 굴린 사람의 행동 끝, 같은 곳에서 끝나는 일) 앞에서만 `proceed`를 막고, SAN·치료·빈사·일시적 광기의 굴림은 모든 시간을 막는다(키퍼 지침 "흩어진 조사자와 대기 중인 굴림", 구현의 약속). `untold`에는 도착·끝난 일·중단·끊긴 일·목격·단서·전달·달아남·이송 시작·길에서 멈춤·옮겨 도착이 온다. `wait`의 `until`은 시작 뒤 지난 분이고 `untilEvent`는 사건 id다.

`coc_scene_extend`의 `add`: `places`·`npcs`·`items`·`clues`는 **새 id**의 객체, `routes`·`flags`·`events`·`endings`는 목록. 더하는 사건의 `at`은 지금(시작 뒤 지난 분)보다 뒤여야 한다. 있는 장소·인물·물건에 줄을 보태려면 `when: {places|npcs|items: {있는id: [줄]}}`, 있는 단서에 길을 보태려면 `sources: {있는단서id: [길]}`. 마무리 방향이 없는 사건에는 `closing`(글)을 한 번 보탤 수 있다. 최종 위기는 `crisis`로 보탠다: 없는 사건에는 전체(`{title, keeper, enter, settle}`)를 한 번, 있는 사건에는 새 id의 `enter`·`settle` 조건만(이미 성립한 조건은 거절, 적힌 조건은 그대로). 기존 글은 고치지 못한다.

판정은 `coc_roll_request{requestId, rollId, investigatorId, skill 또는 characteristic, goal, stakes, difficulty?}`로 열고(특성치 출처는 `characteristic:"INT"`처럼) 플레이어가 카드에서 굴린 뒤 `coc_keeper_rolls`에서 `checkId`를 읽는다. 강행한 판정에는 `checkId`(처음 굴림)와 `pushedCheckId`(강행한 굴림)가 함께 오고, 단서의 `checkId`에는 `pushedCheckId`를 낸다. `coc_roll_narrate{requestId, rollId, text}`로 알린다. 판정은 조사자가 그곳에 닿은 뒤, 길 위가 아닐 때 굴려야 단서를 가져온다.
