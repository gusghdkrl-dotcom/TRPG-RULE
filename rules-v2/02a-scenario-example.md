# 02a · 시나리오 작성 예시

02-scenario의 기준을 **실제 제출 형태로, 생성 단계 순서대로** 보인 예시다. 규칙은 02·03이 정한다. 여기는 그 규칙을 채운 모습만 보인다. 단계마다 표의 "먼저 읽을 곳"을 읽고 이 문서의 그 절만 본다.

| 생성 단계 | 엔진 도구 | 먼저 읽을 곳 | 이 문서 |
|---|---|---|---|
| 원작 분석서 | `trpg_v2_submit_source_analysis` | 01 원작 분석서 | 1절 |
| 시나리오 뼈대 | `trpg_v2_submit_skeleton` | 02 1~5·7·8절 | 2절, 3절(실체 없는 시련) |
| 캐스팅 | `trpg_v2_propose_pc_candidates` | 03 1절 | 4절(예시 없음) |
| 팀 설정 | `trpg_v2_submit_team_brief` | 02 5절 | 5절 |
| 세계 재료 | `trpg_v2_submit_world_detail` | 02 6절, 03 3·4절 | 6절 |
| 합류 사건 | `trpg_v2_submit_majors` | 02 4·8절 | 7절 |
| 최종장(합류 사건 마지막 호출) | `trpg_v2_submit_majors`(`done:true`의 `finale`) | 02 7절, 06 1절 | 8절 |

**JSON은 엔진 예시 파일 그대로다.** 이 문서의 JSON 블록은 엔진 저장소 `v2/examples/`의 파일(또는 그 한 부분)과 같고, 엔진 시험 `v2/tests/examples.test.mjs`가 그 파일을 실제 검사기로 통과시킨다. 엔진 형식이 바뀌면 시험이 깨지고 예시 파일과 이 문서를 함께 고친다. 예시에 없는 조각은 지어 보이지 않고, 어디에 형식이 있는지만 적는다.

**어떻게 읽나.** 예시는 밀도와 구체성의 기준이지 틀이 아니다. 인물·사건·장소·문장을 다른 캠페인에 옮기지 않는다. 원작이 다르면 진상의 층도, 위협의 단계도, 최종 시련의 모양도 달라야 한다.

## 1. 원작 분석서 — 《죠스》(1975)

**가정:** 인지도 메이저, 장르 괴물·생물, 2인. 원작은 실제로 조사한다. 확인하지 못한 사실은 `facts`에 `unconfirmed`로 두거나 빼고, 이번 캠페인이 새로 만든 무대는 `adapted`로 표시한다.

```json
{
 "worldLaws": [
  {
   "condition": "사람이 물에 들어가 있거나 물가에 피가 흐른다",
   "effect": "상어가 물속 진동과 피 냄새를 따라 다가온다",
   "limit": "물 밖으로는 나오지 못한다. 그러나 작은 배는 아래에서 들이받혀 뒤집히고, 잔교 끝은 물과 한 몸이다",
   "counter": "물에서 나오고, 피를 물에 흘리지 않고, 큰 배와 작살·드럼통 부표로 위치를 붙든다"
  },
  {
   "condition": "여름 관광 성수기",
   "effect": "마을 의회와 상인들이 해변을 열어 두려고 사고를 덮는다",
   "limit": "시신과 목격자가 여럿이면 덮을 수 없다",
   "counter": "증거(검시 기록, 이빨 조각, 장부)를 사람들 앞에 내놓는다"
  }
 ],
 "representativeThreats": [
  {
   "name": "거대 백상아리",
   "behavior": "해안 가까이 머물며 물에 든 사람을 노리고, 배를 들이받는다",
   "senses": "물속 진동, 피 냄새",
   "attack": "물어 물속으로 끌고 들어간다",
   "weakness": "드럼통 부표가 박히면 잠수하지 못하고 수면에 드러난다",
   "memory": "피 냄새가 남은 물길은 하루 넘게 다시 찾아온다",
   "giveUp": "냄새가 끊기고 먹이가 없으면 반나절 뒤 사람 많은 물가로 옮겨 간다",
   "blockedBy": "뭍, 썰물 때 드러난 모래톱, 촘촘한 그물",
   "signature": "부표가 끌려가듯 물살을 거슬러 움직이고, 물린 자리는 반달 모양 이빨 자국이 줄지어 남는다",
   "chasePattern": "지느러미만 보이며 원을 좁히다가 아래에서 단번에 올라온다"
  }
 ],
 "iconicElements": [
  "밤바다 수영 중 첫 희생",
  "7월 4일 해변 개장",
  "현상금 낚시꾼이 몰린 부두",
  "노란 드럼통 부표",
  "작은 배로 나가는 상어 사냥",
  "압축 공기통",
  "고쳐 쓴 검시 기록"
 ],
 "lifeAndMood": {
  "era": "1975년 7월",
  "region": "뉴잉글랜드의 섬 휴양지 애미티",
  "daily": "여름 한철 관광객 장사, 어선과 페리, 굴과 조개잡이",
  "speech": "섬 토박이의 짧고 무뚝뚝한 말과 관광객의 도시 말씨",
  "money": "달러. 여름 석 달 장사가 섬의 1년을 먹여 살린다",
  "transport": "페리, 자전거, 작은 어선",
  "comms": "유선 전화, 경찰 무전, 섬 신문"
 },
 "horrorGrammar": "보이지 않는 물 아래의 공포. 위협은 좀처럼 모습을 보이지 않고 지느러미, 흔적, 사람들의 반응으로만 다가온다. 어른들은 돈 때문에 위험을 부정하고, 가장 안전해 보이는 여름 바다가 사냥터가 된다.",
 "fanMoments": ["물속에 늘어진 다리만 보이는 시점의 긴장","해변의 사람들이 일제히 물 밖으로 달아나는 순간","박아 넣은 드럼통이 다시 떠오르는 장면","이 배로는 부족하다는 깨달음"],
 "ongoingSourceEvent": {
  "summary": "남쪽 애미티 해변에서 브로디 서장이 연이은 상어 사고를 조사하고, 본 시장은 7월 4일 해변 개장을 밀어붙인다. 퀸트가 사냥 값을 부르고 해양학자 후퍼가 섬에 온다",
  "people": ["마틴 브로디","래리 본 시장","퀸트","매트 후퍼"],
  "places": ["애미티 남쪽 해변","애미티 경찰서","퀸트의 작업장","오르카호"]
 },
 "facts": [
  {"claim":"1975년 스티븐 스필버그 감독의 영화이며 피터 벤츨리의 1974년 소설이 원작이다","status":"confirmed"},
  {"claim":"무대는 가상의 섬 애미티다","status":"confirmed"},
  {"claim":"이번 캠페인의 북쪽 쿼호그 어항과 냉동 창고는 원작에 나오지 않는다","status":"adapted"}
 ],
 "sourceOrder": [0,6,2,1,4,3,5],
 "sourceCause": {
  "what": "애미티 앞바다에 자리 잡은 거대한 백상아리",
  "why": "먹이가 많은 여름 해안을 사냥터로 삼았다",
  "premiseCause": "natural",
  "scale": "town",
  "coreHorror": "늘 보던 여름 바다 아래에 나를 먹으려는 것이 있고, 어른들은 돈 때문에 그것을 부정한다"
 },
 "worldBestiary": [
  {
   "name": "뱀상어",
   "from": "《죠스》(1975) 현상금 낚시꾼들이 잡은 엉뚱한 상어",
   "behavior": "항구 근처에서 미끼를 물고, 잡히면 사람들이 범인을 잡았다고 착각한다"
  },
  {"name":"두 번째 백상아리","from":"《죠스 2》(1978)","behavior":"사고 해역의 작은 배와 아이들을 노리고 전선·불빛에 달려든다"},
  {"name":"현상금 사냥꾼 무리","from":"《죠스》(1975) 부두 장면","behavior":"총과 다이너마이트를 들고 아무 배나 몰려나가 피를 뿌린다"}
 ],
 "coreExperience": {"what":"작은 배로 바다에 나가 보이지 않는 거대 상어를 쫓고, 부표로 붙들어 맞선다","where":"애미티 앞바다"},
 "fanAssumptions": [
  {"id":"fa_culprit","about":"culprit","assumes":"사고를 덮는 건 본 시장 한 사람의 욕심이다"},
  {"id":"fa_solution","about":"solution","assumes":"베테랑 상어잡이와 큰 배로 나가 상어를 죽이면 끝난다"},
  {"id":"fa_safe","about":"safePlace","assumes":"해변을 닫고 물에만 안 들어가면 안전하다"},
  {"id":"fa_ally","about":"ally","assumes":"해양 연구소 사람들은 진실 편이다"},
  {"id":"fa_final","about":"finalThreat","assumes":"마지막에는 거대 백상아리와 맞선다"}
 ],
 "sourceFinalThreat": {"what":"거대 백상아리","entity":true,"why":"원작의 마지막 장면에서 사냥꾼들이 배 위에서 그 상어와 직접 맞선다"},
 "genreFrame": {
  "rules": [
   {
    "id": "gr_blood",
    "how": "상어는 물속의 피 냄새와 첨벙대는 진동으로 먹이를 찾는다. 조용히 떠 있는 사람보다 허우적대는 사람이 먼저 물린다",
    "basis": {"kind":"threat","ref":"거대 백상아리"},
    "fromList": "cre_senses"
   },
   {
    "id": "gr_amity",
    "how": "애미티 앞바다가 놈의 사냥터다. 배가 작을수록, 해변에서 멀어질수록 놈의 영역이다",
    "basis": {"kind":"worldLaw","ref":0},
    "fromList": "cre_territory"
   },
   {
    "id": "gr_bigger",
    "how": "처음엔 물린 시체와 지느러미뿐이다. 배 옆에 떠오른 몸이 배보다 길다는 것은 나중에야 안다",
    "basis": {"kind":"iconic","ref":0},
    "fromList": "cre_bigger"
   }
  ],
  "scenes": [
   {"id":"gs_fin","from":"list","listId":"cre_glimpse","how":"7월 4일 해변, 수면 위로 지느러미만 스치고 사라진다"},
   {
    "id": "gs_barrels",
    "from": "source",
    "basis": {"kind":"iconic","ref":3},
    "how": "노란 드럼통 부표가 물속으로 끌려 들어갔다 다시 떠오른다"
   },
   {
    "id": "gs_trap",
    "from": "twist",
    "listId": "cre_trap",
    "expect": "압축 공기통을 물리면 끝난다",
    "actual": "공기통을 문 놈이 배를 들이받아 사냥꾼이 바다에 빠진다",
    "how": "압축 공기통을 고기에 숨겨 던진다"
   }
  ]
 },
 "sourcePeople": [
  {
   "name": "마틴 브로디",
   "from": "source",
   "kind": "person",
   "who": "뉴욕에서 온 지 얼마 안 된 애미티의 경찰서장. 물을 무서워한다",
   "type": "protector",
   "fate": "alive"
  },
  {
   "name": "맷 후퍼",
   "from": "source",
   "kind": "person",
   "who": "해양학 연구소에서 온 젊은 상어 전문가",
   "type": "curious",
   "fate": "alive"
  },
  {
   "name": "퀸트",
   "from": "source",
   "kind": "person",
   "who": "상어 사냥으로 먹고사는 늙은 뱃사람",
   "type": "fixer",
   "fate": "alive"
  },
  {
   "name": "래리 본 시장",
   "from": "source",
   "kind": "person",
   "who": "여름 장사를 지키려는 애미티 시장",
   "type": "coverup",
   "fate": "alive"
  },
  {"name":"크리시 왓킨스","from":"source","kind":"person","who":"첫 희생자","type":"easygoing","fate":"gone"},
  {"name":"애미티 상인","from":"source","kind":"group","who":"여름 한 철 벌이에 한 해를 거는 가게 주인들"},
  {"name":"피서객","from":"source","kind":"group","who":"7월 4일 연휴에 몰려온 본토 사람들"},
  {"name":"어부와 현상금 사냥꾼","from":"source","kind":"group","who":"상금을 노리고 배를 끌고 나온 사람들"},
  {"name":"해안 경비대원","from":"world","kind":"group","who":"섬을 오가는 순찰정의 사람들"}
 ],
 "sourcePlaces": [
  {"name":"애미티 해수욕장","from":"source"},
  {"name":"오르카호","from":"source"},
  {"name":"애미티 부두","from":"source"},
  {"name":"시청 회의실","from":"source"},
  {"name":"연못 어귀","from":"source"},
  {"name":"등대 곶","from":"world"}
 ],
 "sourceThings": [
  {"name":"노란 부표통","from":"source"},
  {"name":"상어 우리","from":"source"},
  {"name":"압축 공기 탱크","from":"source"},
  {"name":"현상금 벽보","from":"source"},
  {"name":"물린 서프보드","from":"world"}
 ]
}
```

볼 점:
- `worldLaws`는 "상어가 위험하다"가 아니라 조건 → 결과 → 한계 → 대응이다. 판정과 피해의 근거가 되고, 플레이어가 배울 수 있다.
- `horrorGrammar`는 장르 설명이 아니라 이 작품의 공포가 작동하는 방식이다(보이지 않는 물 아래, 돈 때문에 부정하는 어른들).
- `fanAssumptions`는 원작을 아는 사람이 이번 이야기에서 당연히 여길 것이다. 뼈대의 진상 층이 이것을 뒤집는다. 원인과 마지막 위협은 뒤집지 않는다.
- `sourceFinalThreat.entity: true`: 원작의 마지막 위협이 몸을 가진 상어라서 최종 시련은 실체 보스다.

| 항목 | 나쁜 예 | 고친 예 |
|---|---|---|
| 세계 법칙 | 상어는 위험하다 | 사람이 물에 있으면 진동과 피 냄새를 따라온다 / 물 밖으론 못 나오지만 작은 배는 뒤집힌다 |
| 공포 문법 | 상어가 나오는 무서운 영화 | 가장 안전한 여름 바다가 사냥터가 되고, 어른들은 돈 때문에 부정한다 |
| 팬의 예상 | 상어가 나온다(사실일 뿐) | 베테랑과 큰 배로 나가 상어를 죽이면 끝난다 |

## 2. 시나리오 뼈대 — 《죠스》

**가정:** 2인. 주연 관계가 없는 사이(처음 보는 사람들). 공동 목표는 `grandCarrot.goal` 한 줄이고, 플레이어에게는 첫 사건 뒤에 열린다(02 5절).

```json
{
 "centralCause": {
  "summary": "거대 백상아리가 애미티 앞바다를 사냥터로 삼았다. 섬 북쪽 쿼호그 어항의 냉동 창고가 밤마다 흘려보내는 생선 찌꺼기 때문에, 상어는 해변이 아니라 항구 안쪽까지 드나든다.",
  "sourceLink": "원작의 그 상어다. 브로디 서장이 남쪽 해변을 지키는 동안 상어는 북쪽 어항의 배출구 냄새를 따라 항구 안까지 들어온다. 이 무대는 원작 사건의 북쪽 절반이다.",
  "startedAtMinute": -720,
  "irreversible": true
 },
 "premise": {"cause":"natural","scale":"town","stage":"town","threat":"mixed"},
 "grandCarrot": {
  "goal": "7월 4일 연휴가 끝나기 전에 상어를 항구로 끌어들이는 배출과 그것을 덮는 거래를 끊고, 상어를 처치하거나 섬에서 떼어 내 어항 사람들을 살린다.",
  "alreadyLost": "어제 새벽 굴을 따던 소년 토미 피어스가 방파제에서 사라졌다. 의회는 익사로 처리하고 수색을 끝냈다.",
  "atRisk": [
   {
    "npcId": "npc_hal",
    "where": "낡은 자기 배를 몰고 혼자 상어를 잡겠다며 새벽마다 항구 입구 물길로 나간다",
    "ifLost": "배가 뒤집혀 상어에게 끌려가고, 썰물 시각과 상어의 버릇을 아는 사람이 사라진다"
   }
  ],
  "ifUnchecked": [
   {
    "act": "seung",
    "atMinute": 720,
    "afterMajor": 2,
    "happens": "새벽 조개잡이 배가 항구 입구에서 뒤집혀 선원 한 명이 끌려간다. 의회는 '보트 사고'로 발표한다.",
    "pcImpact": "어항 사람들이 입을 닫고 PC에게 배를 빌려주지 않는다.",
    "deepens": {"where":"항구 입구 바깥 물길과 뒤집힌 배 주변","danger":"물에 빠진 사람을 건지려면 상어의 물길에 들어가야 한다"},
    "ifCut": {"cutBy":"새벽 조개잡이 배들의 출항을 막는다","keeps":"선원이 끌려가지 않는다","continuesVia":"th_council"}
   },
   {
    "act": "seung",
    "atMinute": 1800,
    "afterMajor": 4,
    "happens": "7월 4일 북쪽 해변 수영 대회가 강행되고, 물에 들어간 아이 둘이 다친다.",
    "pcImpact": "해안 경비대가 몰려와 북쪽 바다 출입을 막고, 의회는 PC들을 소동의 원인으로 지목한다.",
    "deepens": {"where":"북쪽 해변 수영 대회장과 그 앞 모래톱","danger":"얕은 물에 모인 사람들 사이로 등지느러미가 들어온다"},
    "ifCut": {"cutBy":"대회 전에 해변 출입을 막을 증거를 경비대에 넘긴다","keeps":"아이들이 다치지 않는다","continuesVia":"th_hunters"}
   },
   {
    "act": "jeon",
    "atMinute": 2880,
    "afterMajor": 6,
    "happens": "상어가 페리 잔교 아래까지 들어와 대기줄 끝의 사람들을 덮치고 페리 운항이 끊긴다.",
    "pcImpact": "섬을 떠날 길이 바다뿐인데, 그 바다에 상어가 있다.",
    "deepens": {"where":"페리 잔교 밑과 배출구 안쪽 수로(원작의 상어가 드나든 곳)","danger":"잔교 기둥 사이에서 상어와 마주한다"},
    "ifCut": {"cutBy":"대기줄을 언덕으로 옮기고 잔교를 닫는다","keeps":"잔교 습격이 일어나지 않는다","continuesVia":"th_shark"}
   }
  ]
 },
 "stage": {
  "name": "애미티섬 북쪽 쿼호그 어항",
  "areaIds": ["loc_breakwater","loc_outfall","loc_jetty","loc_ferry_pier","loc_harbor_mouth","loc_sandbar"],
  "containment": {
   "reason": "연휴 동안 의회가 페리 표를 관광객에게 먼저 돌리고, 폭풍 주의보로 작은 배 출항이 막혔다.",
   "releaseCondition": "상어를 처리하고 배출을 끊은 증거가 경찰이나 해안 경비대에 넘어가 페리가 다시 정상 운항한다."
  }
 },
 "truthLayers": [
  {
   "layer": 1,
   "fact": "어항 앞바다의 연이은 실종은 익사가 아니라 큰 상어의 공격이다. 상어는 해변이 아니라 방파제와 잔교 밑까지 들어온다.",
   "outerAppearance": "의회와 섬 신문은 익사와 보트 사고라고 한다. 해변은 닫혔으니 괜찮다고 한다.",
   "overturns": "fa_safe",
   "discoveryPaths": [
    {
     "id": "l1_pile_marks",
     "via": "location",
     "ref": "loc_breakwater",
     "how": "썰물 때 방파제 아래 나무 말뚝을 살핀다",
     "reveals": "사람 팔뚝 높이에 반달 모양으로 줄지어 박힌 이빨 자국이 있다",
     "tier": "core",
     "points": {"to":"loc_harbor_mouth","how":"방파제 말뚝의 긁힌 자국이 항구 입구 쪽으로 깊어진다"}
    },
    {
     "id": "l1_tooth",
     "via": "item",
     "ref": "it_tooth",
     "how": "토미 피어스의 굴 바구니를 뒤집어 본다",
     "reveals": "끊어진 바구니 끈에 톱니 달린 세모꼴 이빨 조각이 끼어 있다",
     "tier": "core",
     "points": {"to":"npc_dale","how":"이빨을 본 사람은 수산 시장의 데일을 찾으라고 한다"}
    },
    {
     "id": "l1_fin",
     "via": "phenomenon",
     "ref": "loc_harbor_mouth",
     "how": "새벽 항구 입구를 지켜본다",
     "reveals": "항로 부표보다 큰 지느러미가 원을 그리며 방파제 안으로 들어온다",
     "tier": "core",
     "points": {"to":"loc_outfall","how":"지느러미는 배수구 쪽으로 사라진다"}
    }
   ],
   "unlocks": {"means":["이빨 조각을 증거로 내밀 수 있다"],"avoid":["새벽과 해 질 녘에는 방파제·잔교 끝 물가에 서지 않는다"]}
  },
  {
   "layer": 2,
   "fact": "냉동 창고 주인 엘런 크레인이 의회 관광 기금에서 돈을 받고 밤마다 생선 찌꺼기를 항구 안 배출구로 흘려보낸다. 해양 연구소 조교 데일 코빈은 상어가 항구에 머문다는 결론을 지우고 연구비를 받았다.",
   "outerAppearance": "냉동 창고는 섬의 일자리를 지키는 사업장이고, 연구소는 상어가 이미 먼바다로 떠났다고 발표했다.",
   "overturns": "fa_culprit",
   "discoveryPaths": [
    {
     "id": "l2_outfall",
     "via": "location",
     "ref": "loc_outfall",
     "how": "자정에 냉동 창고 뒤 배출구를 지켜본다",
     "reveals": "피 섞인 찌꺼기가 쏟아지고 몇 분 뒤 항구 안쪽 물이 크게 갈라진다",
     "tier": "core",
     "points": {"to":"npc_dale","how":"배수구 밸브에 데일의 회사 표식이 찍혀 있다"}
    },
    {
     "id": "l2_ledger",
     "via": "item",
     "ref": "it_ledger",
     "how": "냉동 창고 사무실의 장부를 뒤진다",
     "reveals": "관광 기금에서 '위생 처리비'라는 이름으로 매달 크레인에게 돈이 나갔다",
     "tier": "core",
     "points": {"to":"loc_sandbar","how":"장부에 모래톱으로 나간 기록이 줄지어 있다"}
    },
    {
     "id": "l2_dale",
     "via": "npc",
     "ref": "npc_dale",
     "how": "데일 코빈에게 연구소 보고서 초안을 들이밀며 묻는다",
     "reveals": "상어가 항구에 머문다는 원래 결론이 위에서 지워졌다",
     "tier": "core",
     "points": {"to":"npc_hal","how":"데일이 할에게 물어보라며 말을 끊는다"}
    },
    {
     "id": "l2_fund_stub",
     "via": "location",
     "ref": "loc_outfall",
     "how": "배출구 옆 관리 상자의 젖은 서류 뭉치를 뒤진다",
     "reveals": "관광 기금 수표 부본에 엘런 크레인의 서명과 '배출 비용'이라는 메모가 남아 있다",
     "tier": "bonus",
     "points": {"to":"npc_dale","how":"부본 뒷면에 연구소 전화번호가 적혀 있다"}
    }
   ],
   "unlocks": {"trust":["데일 코빈을 설득하면 상어 이동 기록을 얻는다"],"means":["배출구를 닫는 수문 손잡이가 창고 지하에 있다"]}
  },
  {
   "layer": 3,
   "fact": "상어는 찌꺼기 냄새가 끊기면 반나절 안에 먹이를 찾아 사람이 가장 많은 물가로 간다. 배출만 끊으면 수영 대회 해변으로 향한다. 사람들을 살리려면 배출을 끊는 동시에 마지막 미끼로 상어를 썰물의 북쪽 모래톱까지 끌어내 부표를 박아야 한다.",
   "outerAppearance": "배출만 끊으면 상어가 떠날 것처럼 보이고, 큰 배만 구하면 바다에서 끝낼 수 있을 것처럼 보인다.",
   "overturns": "fa_solution",
   "discoveryPaths": [
    {
     "id": "l3_tracklog",
     "via": "item",
     "ref": "it_corbin_log",
     "how": "데일의 상어 이동 기록과 배출 시각을 나란히 맞춰 본다",
     "reveals": "배출이 멈춘 날마다 상어가 반나절 안에 남쪽 해변 쪽으로 옮겨 갔다",
     "tier": "core",
     "points": {"to":"loc_sandbar","how":"항적 기록이 모래톱에서 멈춘다"}
    },
    {
     "id": "l3_hal",
     "via": "npc",
     "ref": "npc_hal",
     "how": "늙은 상어잡이 핼 마시에게 굶은 상어를 끌어내는 법을 묻는다",
     "reveals": "굶은 상어는 피 냄새 띠를 따라 얕은 모래톱까지 올라온다. 거기서는 등이 드러난다",
     "tier": "core",
     "points": {"to":"loc_sandbar","how":"할이 모래톱 쪽을 턱짓한다"}
    },
    {
     "id": "l3_sandbar",
     "via": "location",
     "ref": "loc_sandbar",
     "how": "썰물 때 북쪽 모래톱을 직접 걸어 본다",
     "reveals": "썰물에는 물이 허리 깊이라 큰 몸이 들어오면 등이 드러나고, 부표를 박을 거리가 된다",
     "tier": "core",
     "points": {"to":"npc_hal","how":"모래톱에 할의 부표가 떠 있다"}
    },
    {
     "id": "l3_hal_tide",
     "via": "npc",
     "ref": "npc_hal",
     "how": "할에게 썰물 때 모래톱 물길이 어떻게 갈라지는지 캐묻는다",
     "reveals": "썰물 두 시간 전에만 북쪽 모래톱 안쪽으로 배가 들어갈 수 있다",
     "tier": "bonus",
     "points": {"to":"loc_sandbar","how":"할이 모래톱 들머리의 낡은 말뚝을 가리킨다"}
    }
   ],
   "unlocks": {"means":["피 냄새 띠로 상어를 모래톱까지 끌어낸다","드럼통 부표 셋으로 잠수를 막는다"],"places":["썰물 때의 북쪽 모래톱"]}
  }
 ],
 "threats": [
  {
   "id": "th_shark",
   "name": "백상아리",
   "tier": 2,
   "roles": ["chase"],
   "stages": [
    {
     "id": "th_shark_s1",
     "order": 1,
     "act": "seung",
     "on": {"enter":"loc_harbor_mouth"},
     "anchor": "start",
     "windowMinMinutes": 60,
     "windowMaxMinutes": 240,
     "does": "항구 입구에 지느러미가 보이고, 작은 배 주위를 맴돌다 사라진다",
     "omens": ["갈매기 떼가 한곳에 내려앉았다 흩어진다","부표 줄이 물살과 반대로 끌려간다"],
     "reach": {"how":"물가와 배 위의 사람이 목격한다","targets":["loc_harbor_mouth","loc_breakwater"]},
     "responses": ["물가에서 물러난다","배를 잔교에 묶고 기다린다","지느러미가 간 방향을 기록한다"],
     "ifCut": {
      "cutBy": "항구 입구에 그물을 치고 배출구 냄새를 끊는다",
      "keeps": "작은 배가 입구에서 습격당하지 않는다",
      "continuesVia": "th_hunters"
     }
    },
    {
     "id": "th_shark_s2",
     "order": 2,
     "act": "seung",
     "afterMajor": 3,
     "anchor": "prevStage",
     "windowMinMinutes": 300,
     "windowMaxMinutes": 900,
     "does": "방파제 아래와 잔교 밑까지 들어와 물에 다리를 담근 사람을 노린다",
     "omens": ["잔교 기둥에 붙은 따개비가 한 줄로 긁혀 떨어져 있다","밤에 배출구 쪽 물이 크게 출렁인다"],
     "reach": {"how":"물가에 있는 사람을 덮친다","targets":["loc_breakwater","loc_jetty","loc_outfall"]},
     "responses": ["물에서 나온다","다친 사람을 물가에서 끌어올린다","배출구 근처에 사람을 들이지 않는다"],
     "ifCut": {
      "cutBy": "방파제와 잔교의 물가 출입을 막고 사람을 물러나게 한다",
      "keeps": "물에 발을 담근 사람이 끌려가지 않는다",
      "continuesVia": "th_council"
     }
    },
    {
     "id": "th_shark_s3",
     "order": 3,
     "act": "jeon",
     "on": {"layer":3},
     "anchor": "prevStage",
     "windowMinMinutes": 600,
     "windowMaxMinutes": 1200,
     "does": "작은 배를 아래에서 들이받아 뒤집고, 물에 빠진 사람을 끌고 간다",
     "omens": ["배 밑바닥을 무언가가 길게 긁는 소리","드럼통 하나가 물속으로 끌려갔다가 멀리서 떠오른다"],
     "reach": {"how":"항구 안의 작은 배를 들이받는다","targets":["loc_harbor_mouth","loc_jetty"]},
     "responses": ["배를 잔교에 붙인다","물에 빠진 사람에게 구명 고리를 던진다","작살과 부표를 준비한다"],
     "ifCut": {"cutBy":"작은 배 출항을 모두 묶어 둔다","keeps":"배가 뒤집혀 사람이 빠지는 일이 멈춘다","continuesVia":"th_hunters"}
    },
    {
     "id": "th_shark_s4",
     "order": 4,
     "act": "jeon",
     "afterMajor": 7,
     "anchor": "prevStage",
     "windowMinMinutes": 600,
     "windowMaxMinutes": 1200,
     "does": "페리 잔교 아래까지 들어와 대기줄 끝의 사람들을 덮친다",
     "omens": ["페리 잔교 아래 물이 검붉게 흐려진다","잔교 끝 기둥이 한 번 크게 흔들린다"],
     "reach": {"how":"잔교 위의 사람을 물로 끌어내린다","targets":["loc_ferry_pier"]},
     "responses": ["대기줄을 잔교 안쪽으로 물린다","잔교 끝을 막는다","미끼로 상어를 다른 곳으로 끈다"],
     "ifCut": {
      "cutBy": "페리 대기줄을 잔교에서 언덕 위 창고로 옮긴다",
      "keeps": "잔교 습격이 일어나지 않고 페리 운항이 이어진다",
      "continuesVia": "th_council"
     }
    },
    {
     "id": "th_shark_s5",
     "order": 5,
     "act": "gyeol",
     "on": {"step":2},
     "anchor": "prevStage",
     "windowMinMinutes": 600,
     "windowMaxMinutes": 1500,
     "does": "썰물 모래톱 가장자리까지 올라와 얕은 물에 선 사람을 노린다",
     "omens": ["모래톱 물살이 거꾸로 돈다","갈매기 떼가 모래톱 위에서 한꺼번에 흩어진다"],
     "reach": {"how":"얕은 물에 선 사람을 물속으로 끌어간다","targets":["loc_sandbar"]},
     "responses": ["모래톱 높은 곳으로 오른다","부표로 물길을 막는다"],
     "ifCut": {
      "cutBy": "모래톱으로 가는 물길에 드럼통 부표를 줄지어 띄운다",
      "keeps": "모래톱 습격이 늦춰지고 최종장의 첫 국면이 유리해진다",
      "continuesVia": "th_hunters"
     }
    }
   ],
   "traits": {
    "senses": "물속 진동, 피 냄새",
    "attacks": ["물어 끌고 들어가기","배 들이받기"],
    "weakness": "드럼통 부표가 박히면 잠수하지 못한다",
    "chasePattern": "물속에서는 사람보다 훨씬 빠르다. 물 밖으로는 쫓지 못한다",
    "learnableLimits": ["물 밖으로 나오지 못한다","썰물 모래톱에서는 등이 드러난다"]
   },
   "outOfReach": "물에서 서너 걸음 떨어진 뭍과 언덕 위 창고, 북쪽 모래톱의 썰물 때 마른 땅까지는 오지 못한다",
   "grammar": {"chase":{"follows":"물속 진동과 피 냄새의 띠"}}
  },
  {
   "id": "th_council",
   "name": "의회의 입막음",
   "tier": 1,
   "roles": ["guard"],
   "stages": [
    {
     "id": "th_council_s1",
     "order": 1,
     "act": "seung",
     "on": {"enter":"loc_jetty"},
     "anchor": "start",
     "windowMinMinutes": 120,
     "windowMaxMinutes": 600,
     "does": "보안관 대리 보이드가 부두에서 상어 얘기를 하는 사람을 쫓아내고, 섬 신문은 익사 기사를 낸다",
     "omens": ["잔교 게시판의 '수영 주의' 쪽지가 떼어져 있다","상점 주인들이 PC를 보면 말을 멈춘다"],
     "reach": {"how":"질문하는 사람을 막고 소문을 끊는다","targets":["loc_jetty","npc_boyd"]},
     "responses": ["증거를 숨긴다","의회 밖의 사람을 찾는다","보이드에게 따로 말을 건다"],
     "ifCut": {
      "cutBy": "신문사에 이빨 조각과 사진을 먼저 넘긴다",
      "keeps": "부두 사람들이 상어 이야기를 할 수 있게 된다",
      "continuesVia": "th_shark"
     }
    },
    {
     "id": "th_council_s2",
     "order": 2,
     "act": "seung",
     "afterMajor": 4,
     "anchor": "prevStage",
     "windowMinMinutes": 600,
     "windowMaxMinutes": 1200,
     "does": "냉동 창고 앞에 경비를 세우고 사무실 장부를 치운다",
     "omens": ["창고 사무실 창에 늦게까지 불이 켜져 있다","트럭이 상자를 싣고 페리 잔교로 간다"],
     "reach": {"how":"창고 출입을 막는다","targets":["loc_outfall"]},
     "responses": ["장부가 실린 트럭을 쫓는다","다른 날 밤에 숨어 들어간다","크레인에게 거래를 건다"],
     "ifCut": {"cutBy":"장부를 치우기 전에 사무실에서 빼낸다","keeps":"배출 거래의 증거가 PC 손에 남는다","continuesVia":"th_hunters"}
    },
    {
     "id": "th_council_s3",
     "order": 3,
     "act": "jeon",
     "afterMajor": 7,
     "anchor": "prevStage",
     "windowMinMinutes": 900,
     "windowMaxMinutes": 1800,
     "does": "PC를 '관광 방해'로 유치장에 넣고 페리 표를 빼앗으려 한다",
     "omens": ["보이드가 PC의 숙소 앞에 차를 세워 둔다","섬 신문에 '외지인 소동' 기사가 실린다"],
     "reach": {"how":"PC를 붙잡아 가둔다","targets":["P1","P2","loc_ferry_pier"]},
     "responses": ["브로디 서장에게 직접 증거를 넘긴다","숨는다","의회 회의장에 증거를 들고 나선다"],
     "ifCut": {"cutBy":"해안 경비대 무전으로 체포 전에 외부에 알린다","keeps":"유치장에 갇히지 않고 페리 표도 지킨다","continuesVia":"th_shark"}
    },
    {
     "id": "th_council_s4",
     "order": 4,
     "act": "jeon",
     "on": {"layer":3},
     "anchor": "prevStage",
     "windowMinMinutes": 600,
     "windowMaxMinutes": 1500,
     "does": "의회가 냉동 창고 장부를 태우고 배출구 공사를 서두른다",
     "omens": ["창고 굴뚝에서 종이 타는 냄새가 난다","의회 사무실 불이 밤새 꺼지지 않는다"],
     "reach": {"how":"증거를 없애고 증인을 섬 밖으로 보낸다","targets":["loc_outfall"]},
     "responses": ["장부를 먼저 빼낸다","증인을 숨긴다"],
     "ifCut": {"cutBy":"창고 장부를 먼저 손에 넣는다","keeps":"거래의 증거가 남는다","continuesVia":"th_hunters"}
    },
    {
     "id": "th_council_s5",
     "order": 5,
     "act": "gyeol",
     "afterMajor": 9,
     "anchor": "prevStage",
     "windowMinMinutes": 600,
     "windowMaxMinutes": 1500,
     "does": "보안관 대리들이 마지막 페리 잔교를 막고 아무도 태우지 않는다",
     "omens": ["잔교 입구에 바리케이드가 선다","확성기로 '운항 중단'이 반복된다"],
     "reach": {"how":"페리로 떠나려는 사람을 붙잡는다","targets":["loc_ferry_pier","P1","P2"]},
     "responses": ["다른 길로 잔교에 닿는다","보이드를 설득한다"],
     "ifCut": {"cutBy":"보이드에게 상어의 증거를 보여 준다","keeps":"잔교가 열린 채로 남는다","continuesVia":"th_shark"}
    }
   ],
   "traits": {
    "senses": "소문과 신고",
    "attacks": ["체포","증거 압수"],
    "weakness": "여러 사람 앞에서 증거가 드러나면 버티지 못한다",
    "chasePattern": "차와 무전으로 섬 안을 돈다",
    "learnableLimits": ["브로디 서장은 의회 편이 아니다"]
   },
   "outOfReach": "해안 경비대 초소와 본토 신문사 지국 안에서는 보안관 대리가 손을 못 쓴다",
   "grammar": {"guard":{"protects":"냉동 창고와 관광 기금 장부","boundary":"창고 철문과 의회 사무실 문턱"}}
  },
  {
   "id": "th_hunters",
   "name": "현상금 낚시꾼들",
   "tier": 1,
   "roles": ["patrol"],
   "stages": [
    {
     "id": "th_hunters_s1",
     "order": 1,
     "act": "seung",
     "afterMajor": 2,
     "anchor": "start",
     "windowMinMinutes": 180,
     "windowMaxMinutes": 480,
     "does": "현상금이 붙자 외지 낚시꾼들이 잔교에 몰려 미끼 피를 물에 뿌린다",
     "omens": ["잔교에 피 묻은 미끼 통이 줄지어 놓인다","낯선 배들이 항구 입구에 닻을 내린다"],
     "reach": {"how":"잔교와 항구를 차지한다","targets":["loc_jetty","loc_harbor_mouth"]},
     "responses": ["낚시꾼들에게 물가가 위험하다고 알린다","미끼 피를 치운다","그들 배를 빌린다"],
     "ifCut": {"cutBy":"현상금이 가짜라는 소문을 낸다","keeps":"잔교에 미끼 피가 뿌려지지 않는다","continuesVia":"th_shark"}
    },
    {
     "id": "th_hunters_s2",
     "order": 2,
     "act": "seung",
     "on": {"noise":true},
     "anchor": "prevStage",
     "windowMinMinutes": 300,
     "windowMaxMinutes": 900,
     "does": "총과 다이너마이트를 든 무리가 밤 부두를 돌며 움직이는 것마다 쏜다",
     "omens": ["밤 부두에 총성이 한 번 울린다","다이너마이트 포장지가 잔교에 흩어져 있다"],
     "reach": {"how":"밤 부두의 사람을 위협한다","targets":["loc_jetty","loc_ferry_pier"]},
     "responses": ["불빛을 끄고 피한다","무리의 우두머리와 말한다","그들이 잡은 엉뚱한 상어를 확인한다"],
     "ifCut": {"cutBy":"다이너마이트 상자를 먼저 치운다","keeps":"밤 부두의 총격과 폭발이 멈춘다","continuesVia":"th_council"}
    },
    {
     "id": "th_hunters_s3",
     "order": 3,
     "act": "jeon",
     "afterMajor": 6,
     "anchor": "prevStage",
     "windowMinMinutes": 600,
     "windowMaxMinutes": 1200,
     "does": "작은 배로 몰려나가다 한 척이 뒤집히고 물에 빠진 사람이 생긴다",
     "omens": ["항구 입구에 배 여러 척이 엉켜 있다","누군가 구명 고리를 찾는 고함"],
     "reach": {"how":"항구 안에 물에 빠진 사람을 만든다","targets":["loc_harbor_mouth"]},
     "responses": ["물에 빠진 사람을 건진다","배들을 항구 밖으로 물린다"],
     "ifCut": {"cutBy":"작은 배들이 나가기 전에 연료를 빼 둔다","keeps":"낚시꾼 배가 뒤집혀 사람이 빠지지 않는다","continuesVia":"th_shark"}
    },
    {
     "id": "th_hunters_s4",
     "order": 4,
     "act": "jeon",
     "on": {"stage":"th_shark_s3"},
     "anchor": "prevStage",
     "windowMinMinutes": 600,
     "windowMaxMinutes": 1500,
     "does": "뒤집힌 배를 본 낚시꾼들이 다이너마이트를 항구 안에 던진다",
     "omens": ["항구 안에 물기둥이 솟는다","죽은 물고기가 수면을 뒤덮는다"],
     "reach": {"how":"폭발로 배와 잔교가 부서진다","targets":["loc_jetty","loc_harbor_mouth"]},
     "responses": ["배를 잔교 안쪽으로 뺀다","낚시꾼 우두머리를 말린다"],
     "ifCut": {"cutBy":"다이너마이트 상자를 먼저 치운다","keeps":"항구 안 배들이 남는다","continuesVia":"th_shark"}
    },
    {
     "id": "th_hunters_s5",
     "order": 5,
     "act": "gyeol",
     "on": {"step":2},
     "anchor": "prevStage",
     "windowMinMinutes": 600,
     "windowMaxMinutes": 1500,
     "does": "남은 낚시꾼들이 모래톱까지 배를 몰아 상어를 쫓는다",
     "omens": ["모래톱 쪽으로 배 엔진 소리가 몰려간다","수면에 미끼 피 띠가 길게 번진다"],
     "reach": {"how":"모래톱 물길이 배와 사람으로 막힌다","targets":["loc_sandbar"]},
     "responses": ["낚시꾼들을 물린다","그들의 배를 미끼로 쓴다"],
     "ifCut": {"cutBy":"낚시꾼들에게 물러날 이유를 준다","keeps":"최종장 물길이 비어 있다","continuesVia":"th_shark"}
    }
   ],
   "traits": {
    "senses": "소문, 피 냄새 나는 물",
    "attacks": ["엽총","다이너마이트"],
    "weakness": "현상금이 사라지거나 엉뚱한 상어를 잡으면 흩어진다",
    "chasePattern": "작은 배로 무리 지어 움직인다",
    "learnableLimits": ["밤에는 술에 취해 엉뚱한 곳을 쏜다"]
   },
   "outOfReach": "페리 잔교 너머 마을 언덕과 교회 마당에는 오지 않는다",
   "grammar": {"patrol":{"route":"잔교에서 방파제를 거쳐 배출구까지 밤 부두를 돈다","gaps":"새벽 세 시 무렵 술집으로 몰려가 한 시간쯤 비운다"}}
  }
 ],
 "encounterPool": [
  {"id":"pool_tiger","kind":"enemy","ref":"en_tiger","locations":["loc_jetty"],"maxCount":1},
  {
   "id": "pool_hunters",
   "kind": "enemy",
   "ref": "en_hunter",
   "locations": ["loc_jetty","loc_ferry_pier"],
   "maxCount": 4
  }
 ],
 "sourceCrossing": {
  "ongoingEventSummary": "남쪽 애미티 해변에서는 브로디 서장이 사고를 조사하고 본 시장이 7월 4일 개장을 밀어붙인다. 퀸트가 사냥 값을 부르고 후퍼가 섬에 도착한다.",
  "crossingPoints": [
   {
    "id": "x_bounty",
    "where": "쿼호그 어항 잔교",
    "how": "현상금 소식에 외지 낚시꾼들이 몰려와, 남쪽에서 벌어진 엉뚱한 상어 소동이 북쪽 잔교에서도 벌어진다"
   },
   {"id":"x_brody","where":"애미티 경찰서 북쪽 분소","how":"브로디 서장이 북쪽 실종 신고를 확인하러 들르지만, 의회 연락을 받고 남쪽으로 돌아간다"},
   {"id":"x_orca","where":"항구 입구 바깥","how":"연휴 뒤 오르카호가 북쪽 항구 앞을 지나간다. PC들이 부표를 박는 바로 그 바다다"}
  ]
 },
 "pcSlots": [
  {
   "slot": "P1",
   "situation": "P1은 어항 협동조합에 연휴 납품 서류를 전하러 왔고, 서류는 도착한 아침에 접수됐다.",
   "alreadyTouched": "수색이 끝난 방파제에서 끈이 톱니에 썰린 것처럼 끊긴 굴 바구니를 건져 올렸다."
  },
  {
   "slot": "P2",
   "situation": "P2는 냉동 창고의 멈춘 압축기를 고치러 왔고, 전날 저녁 수리를 끝내고 품삯을 받았다.",
   "alreadyTouched": "수리하며 본 압축기 가동 시간이 창고에 들어온 생선 양보다 훨씬 길었다."
  }
 ],
 "team": {
  "firstIncident": "두 사람이 선 부두 앞에서 조개잡이 배가 아래에서 들이받혀 기울고, 선원 하나가 물에 빠진다.",
  "whyTogether": "둘 다 그것이 사고가 아닌 것을 봤고, 의회는 두 사람을 소동을 일으킨 외지인으로 적어 페리 표를 묶었다. 상어를 항구에 붙잡아 두는 것을 끊고 상어를 막아야 두 사람도 어항 사람들도 살아 나간다.",
  "priorErrands": "서류 접수와 압축기 수리는 첫 사건 전에 끝났다. 접수증과 품삯 봉투는 두 사람의 지난 일로 남는다."
 },
 "sourceKnowledge": [
  {
   "approach": "identity",
   "gain": "상어라고 곧장 말하면 핼 마시가 일찍 귀를 기울인다",
   "stillNeeds": "의회가 믿게 하려면 이빨 조각 같은 물증이 따로 있어야 한다"
  },
  {
   "approach": "expert",
   "gain": "해양 연구소 조교 데일을 일찍 찾으면 상어의 습성을 빨리 안다",
   "stillNeeds": "데일의 지워진 결론을 되살릴 기록을 찾아야 한다"
  },
  {
   "approach": "direct",
   "gain": "원작처럼 배를 타고 바로 사냥에 나서면 상어를 일찍 본다",
   "stillNeeds": "이번 상어는 배출 냄새를 따라 항구 안에 있어 먼바다에서는 못 잡는다"
  },
  {
   "approach": "knownFix",
   "gain": "원작의 압축 공기통 수법은 상어를 한 번 크게 다치게 한다",
   "stillNeeds": "공기통은 냉동 창고 안에 있고, 끝내려면 모래톱에서 부표를 박아야 한다"
  }
 ],
 "finalBoss": {
  "id": "boss_shark",
  "form": "entity",
  "threatId": "th_shark",
  "tier": 2,
  "learnFrom": ["th_shark_s1","th_shark_s3","l1_fin","l3_hal"],
  "reuses": [
   {"ref":"l3_sandbar","how":"썰물 시각을 알아 둔 모래톱으로 상어를 끌어올려 등이 드러나게 한다"},
   {"ref":"l2_outfall","how":"배출구 찌꺼기를 미끼 띠로 다시 흘려 상어를 모래톱 쪽으로 이끈다"},
   {"ref":"th_shark_s2","how":"방파제 밑까지 들어오던 길목을 알기에, 부표를 실은 배를 그 물길 밖에 둔다"}
  ],
  "gimmick": {
   "what": "다치면 깊이 잠수해 숨을 돌리고, 배 바로 밑에서 다시 올라온다",
   "effect": "깊은 물에서 작살 몇 번 맞혀 봐야 사라졌다 돌아오고, 작은 배는 아래에서 들이받혀 뒤집힌다"
  },
  "phases": [
   {"trigger":"피 냄새 띠를 따라 모래톱 근처에 처음 올라올 때","change":"배 주위를 돌며 미끼만 채 가고 사람을 떠본다"},
   {"trigger":"부표가 하나 이상 박히면","change":"잠수하지 못하고 수면에서 배를 정면으로 들이받는다"},
   {"trigger":"부표가 셋 박히거나 크게 다치면","change":"얕은 모래톱으로 몸부림치며 올라와 물속에 선 사람을 노린다"}
  ],
  "weakness": {
   "what": "드럼통 부표가 박히면 잠수하지 못해 수면에 드러나고, 썰물 모래톱에서는 몸을 돌리기 어렵다",
   "learnFrom": ["l3_hal","l3_sandbar","th_shark_s3"]
  },
  "counter": "배출을 끊어 상어를 굶긴 뒤 피 냄새 띠로 썰물 모래톱까지 끌어내고, 작살로 드럼통 부표 셋을 박아 잠수를 막는다",
  "withoutCounter": "깊은 물에서 작은 배로 맞서면 상어가 아래에서 배를 뒤집고, 물에 빠진 사람을 하나씩 끌고 들어간다",
  "resolutions": [
   {
    "kind": "defeat",
    "how": "부표로 수면에 붙든 상어를 모래톱에서 작살과 총으로 쓰러뜨린다",
    "needs": "드럼통 부표 셋, 작살, 썰물 시각",
    "cost": "모래톱 물속에 선 사람이 크게 다칠 수 있다"
   },
   {
    "kind": "driveOff",
    "how": "배출을 끊고 마지막 미끼를 항구 밖 깊은 바다로 끌고 나가 상어를 섬에서 떼어 낸다",
    "needs": "배출을 멈출 장부 증거, 미끼를 실은 배",
    "cost": "상어는 살아서 다른 해안에 나타나고, 미끼 배는 잃는다"
   },
   {
    "kind": "escape",
    "how": "상어가 남쪽 해변을 덮치는 사이 장부를 들고 마지막 페리로 섬을 떠난다",
    "needs": "페리 표와 장부",
    "cost": "수영 대회 날 남쪽 해변에서 사람들이 다친다"
   }
  ]
 },
 "finalKey": {
  "items": [
   {
    "id": "fk_barrels",
    "itemId": "it_barrels",
    "obtainPaths": ["냉동 창고 뒤 빈 드럼통을 몰래 빼낸다","핼 마시를 데려가 자기 통이라며 되찾게 한다"]
   }
  ],
  "knowledge": [{"id":"fk_bait","truthLayerMin":3}],
  "preparations": [
   {
    "id": "fk_outfall_shut",
    "description": "냉동 창고 배출구 수문을 닫아 상어를 굶긴다",
    "obtainPaths": ["장부로 크레인을 압박해 직접 닫게 한다","밤에 창고 지하로 숨어 들어가 수문 손잡이를 부순다"]
   }
  ],
  "minimumToWin": {"items":1,"knowledge":1,"preparations":1}
 },
 "exitTrial": {
  "description": "상어를 처리한 뒤에도 폭풍 주의보 속 마지막 페리까지 가야 한다. 현상금 낚시꾼들의 배와 의회 경비가 잔교를 막고 있다.",
  "threatIds": ["th_hunters","th_council"],
  "releaseCondition": "상어 처리 증거를 브로디 서장이나 해안 경비대에 넘겨 페리 운항이 다시 열린다."
 }
}
```

볼 점:
- **원인은 그대로, 길은 새로.** 원인은 원작의 그 상어다. 바뀐 것은 길이다: 무대를 북쪽 어항으로 옮기고, 냉동 창고의 배출이 상어를 항구로 끌어들이는 거래를 붙였다.
- **진상 세 층이 팬의 예상을 하나씩 뒤집는다**(`overturns`). 발견 경로는 장소·물건·사람으로 갈리고, 핵심(`core`) 경로는 판정 없이 찾으며 `points`로 다음 걸음을 가리킨다.
- **모든 단계에 구간과 방아쇠가 있다.** 위협 단계 15개는 각각 `act`와 `on`(일어난 일) 또는 `afterMajor`(몇 번째 합류 사건 뒤)를 가진다. 예: 상어 1단계는 PC가 항구 입구에 들어서면(`on.enter`), 3단계는 일행이 진상 3층에 닿으면(`on.layer`), 현상금 무리 2단계는 소리가 나면(`on.noise`), 4단계는 상어 3단계가 일어나면(`on.stage`). 한 위협의 단계는 구간이 거꾸로 가지 않고, 위협 셋 모두 승·전에 단계가 있다(엔진은 둘 이상을 요구한다). 어떤 단계도 `gi`가 아니다: 기에는 첫 사건의 적만 움직인다(02 8절).
- **거대 당근 단계**(`ifUnchecked`)도 `act`·`afterMajor`를 가진다. 여기 적힌 `atMinute`는 선택 칸인 마감 시각이다: 그때까지 다른 방아쇠가 없어도 그 단계는 일어난다.
- **지킬 사람**(`grandCarrot.atRisk`): 목표가 "어항 사람들을 살린다"이므로 그 얼굴인 핼 마시(`npc_hal`, 핵심 NPC)를 적었다. 어디서 위험한지(`where`)와 잃으면 무엇이 사라지는지(`ifLost`)가 있고, 완전한 승리에는 그가 살아서 함께 탈출해야 한다(06).
- **`anchor`·`windowMinMinutes`·`windowMaxMinutes`**는 엔진 검사가 아직 요구하는 칸이라 채워 두었다. 구간 표시(`act`)가 있는 정본에서는 단계를 움직이지 않는다(단계는 위 방아쇠로만 일어난다).
- **`team`과 `pcSlots`**: 두 사람의 이전 용무는 첫 사건 전에 끝났고, 먼저 만진 것(끊긴 바구니, 압축기 가동 시간)만 다르다. `firstIncident`는 두 사람이 함께 겪는 첫 사건의 모습이다. 첫 장면이 아니라 도입 뒤(카드 턴 30 이후)에 온다.
- **최종 시련**(`finalBoss`)은 국면 셋(`phases`)이고, 기믹·약점을 앞선 단계와 단서에서 배운다(`learnFrom`). 끝내는 방법(`resolutions`) 셋은 대가가 다르다. 열쇠 물건(`finalKey.items`)의 얻는 길은 세계 재료와 맞는다: 드럼통(`it_barrels`)은 핼 마시의 부표라서 둘째 길이 "핼을 데려가 되찾게 한다"이다(6절 `lore`).
- **탈출은 하나다.** 뼈대의 `exitTrial`은 출항 시련의 이야기(무엇이 막고, 무엇이 풀리면 페리가 다시 뜨나)다. 실제로 건너는 자리와 판정은 합류 사건 마지막 호출의 `finale.exit`(8절)가 정하고, 엔진이 그것을 같은 `exitTrial`에 합친다. 둘을 서로 다른 탈출로 쓰지 않는다.
- `contract`·`crisis`는 쓰지 않는다. 엔진이 붙인다.

| 항목 | 나쁜 예 | 고친 예 |
|---|---|---|
| 중심 원인 | 사실 상어가 아니라 창고의 오염 때문이다(원인을 작게 바꿈) | 원작의 그 상어다. 창고의 배출이 항구 안까지 끌어들인다 |
| 진상 층 | 2층: 숨겨진 비밀이 있다 | 2층: 크레인이 관광 기금에서 돈을 받고 밤마다 배출한다 |
| 위협 단계 | 상어가 점점 위험해진다 | 페리 잔교 아래까지 들어와 대기줄 끝의 사람들을 덮친다 |
| 방아쇠 | 시간이 지나면 | `{"enter":"loc_harbor_mouth"}`, `{"layer":3}`, `afterMajor: 7` |
| 끝내는 방법 | 상어를 죽인다 | 미끼를 깊은 바다로 끌고 나가 떼어 낸다 / 필요한 것: 장부 증거와 미끼 배 / 대가: 상어는 살아남는다 |

## 3. 실체 없는 최종 시련 — 《힐 하우스의 유령》

원작의 마지막 위협이 존재가 아니라 장소·현상 자체일 때만(`sourceFinalThreat.entity: false`) `form:"ordeal"`로 쓴다. 맞설 괴물이나 사람이 있는 원작에서는 엔진이 반려한다(`final_ordeal_not_allowed`). 아래는 뼈대의 `finalBoss` 한 블록이다.

```json
{
 "id": "ordeal_house",
 "form": "ordeal",
 "threatId": "th_house",
 "tier": 3,
 "learnFrom": ["th_house_s2","l2_letters","l3_contract"],
 "reuses": [
  {"ref":"l2_letters","how":"앞에서 읽은 편지 속 이름들을 소리 내어 부르며 서로를 한 방에 붙잡아 둔다"},
  {"ref":"l3_contract","how":"계약서의 조건대로 새벽 햇빛이 드는 동쪽 방까지 버틴다"}
 ],
 "gimmick": {
  "what": "집이 밤마다 방과 복도의 이어짐을 바꾸고, 일행 중 가장 외로운 사람을 골라 '여기 남으라'고 부른다",
  "effect": "길을 외워도 소용없다. 부름에 대답한 사람은 스스로 서재 탑의 철제 계단을 오르고, 붙잡으러 간 사람까지 함께 위험해진다"
 },
 "phases": [
  {"trigger":"자정, 2층 복도에서 문 두드리는 소리가 시작될 때","change":"복도와 방의 이어짐이 바뀌어 일행이 흩어진다"},
  {"trigger":"한 사람이 자기 이름을 부르는 소리에 대답하면","change":"그 사람이 서재 탑 계단을 오르기 시작하고, 계단이 벽에서 떨어져 나가기 시작한다"},
  {"trigger":"새벽 4시가 지나도 일행이 흩어져 있으면","change":"집이 정문을 지우고, 남은 사람들의 방이 서로 닿지 않는다"}
 ],
 "hazards": [
  {
   "id": "hz_knock",
   "trigger": "자정, 복도의 문 두드림이 어느 방 앞에서 멈출 때",
   "target": "그 방 안의 모두",
   "where": "2층 복도 끝 방",
   "check": {"skill":"POW","required":"regular"},
   "sanTier": 3,
   "stop": "서로 손을 잡고 소리 내어 이름을 부르면 두드림이 다음 방으로 옮겨 간다"
  },
  {
   "id": "hz_stair",
   "trigger": "부름에 대답한 사람이 서재 탑 계단에 오를 때",
   "target": "계단 위의 사람과 붙잡으러 올라간 사람",
   "where": "서재의 철제 나선 계단",
   "check": {"skill":"민첩","required":"hard"},
   "hp": "3d6",
   "stop": "계단 아래 고정 볼트를 다시 조이거나, 올라간 사람을 등 뒤에서 끌어안아 함께 내려온다"
  },
  {
   "id": "hz_cold",
   "trigger": "아이 방 문 앞의 차가운 자리를 지날 때",
   "target": "지나가는 사람",
   "where": "2층 아이 방 문 앞",
   "check": {"skill":"건강","required":"regular"},
   "hp": "1d6",
   "stop": "아이 방 문을 열어 두고 불을 켜 두면 차가운 자리가 줄어든다"
  }
 ],
 "weakness": {
  "what": "집은 서로의 이름을 소리 내어 부르며 한 방에 모인 사람들을 갈라놓지 못한다. 새벽 햇빛이 들면 문이 제자리로 돌아온다",
  "learnFrom": ["l2_letters","th_house_s2","l3_contract"]
 },
 "counter": "모두 한 방에 모여 서로 이름을 부르며 새벽까지 버티고, 부름에 대답한 사람은 계단 볼트를 조인 뒤 끌어내린다",
 "withoutCounter": "흩어진 채 각자 길을 찾으면 집이 한 사람씩 탑 계단으로 불러올리고, 남은 사람은 문이 없는 방에 갇힌다",
 "resolutions": [
  {
   "kind": "rescue",
   "how": "부름을 받은 사람을 탑 계단에서 끌어내리고 새벽까지 한 방에서 함께 버틴다",
   "needs": "계단 볼트 위치, 서로 부를 이름, 한 방에 모일 시간",
   "cost": "집은 그대로 남아 다음 손님을 기다린다"
  },
  {
   "kind": "severSource",
   "how": "휴 크레인이 딸들에게 남긴 서약서를 찾아 집 밖 햇빛 아래에서 태운다",
   "needs": "서재 비밀 서랍의 서약서, 정문까지의 길",
   "cost": "태우는 사람이 집의 마지막 부름을 듣는다(이성 판정)"
  },
  {
   "kind": "escape",
   "how": "새벽 첫 햇빛에 정문이 돌아오는 순간 모두 함께 빠져나간다",
   "needs": "정문까지의 길, 모두가 한 방에 모여 있을 것",
   "cost": "집의 비밀은 묻히고, 누군가는 그 집에 이름을 남긴다"
  }
 ]
}
```

볼 점:
- 괴물 수치를 지어내지 않고, 위험(`hazards`)을 실제 값으로 둔다: 언제(`trigger`), 누구에게, 어디서, 어떤 판정으로 맞서고(`check`), 실패하면 얼마나(`hp`, `sanTier`), 무엇이 멈추게 하나(`stop`).
- 보스에 필적한다: 3등급이면 한 번에 12 이상과 이성 판정 3등급(02 7절).
- 쓰러뜨리기가 없다. 끝내는 방법은 구조·근원 차단·탈출이다.

## 4. 캐스팅

예시 파일이 없다. 후보의 형식은 `trpg_v2_propose_pc_candidates`의 도구 스키마, 기준은 03 1절(서로 다른 직업, 같은 공동 목표에 다른 몫)이다. 이 예시의 두 주연은 기록을 다루는 사람(P1)과 기계를 다루는 사람(P2)이다.

## 5. 팀 설정 — 《죠스》

고른 PC에 맞춰 쓴다. `skills`는 각 PC 시트의 기술 이름 그대로다. `goal`은 뼈대 `grandCarrot.goal`과 같은 문장이다(다르면 `team_goal_mismatch`, 빼면 엔진이 채운다).

```json
{
 "goal": "7월 4일 연휴가 끝나기 전에 상어를 항구로 끌어들이는 배출과 그것을 덮는 거래를 끊고, 상어를 처치하거나 섬에서 떼어 내 어항 사람들을 살린다.",
 "members": [
  {
   "slot": "P1",
   "past": "협동조합에 납품 서류를 전하러 왔고, 접수증을 받는 것으로 그 일은 끝났다.",
   "joins": "끊어진 굴 바구니를 건진 바로 그 아침에, 같은 톱니 자국을 낸 것이 사람을 물에 빠뜨리는 것을 봤다.",
   "contributes": "서류와 장부를 읽어 돈의 흐름과 시각이 어디서 어긋나는지 맞춰 낸다.",
   "skills": ["자료조사"],
   "needsOther": "기록으로 배출 시각을 알아도 창고 지하의 수문을 손볼 사람이 필요하다."
  },
  {
   "slot": "P2",
   "past": "냉동 창고의 압축기를 고치러 왔고, 전날 저녁 품삯을 받으며 수리를 끝냈다.",
   "joins": "자기가 살려 놓은 압축기가 밤마다 찌꺼기를 흘려보낸 시간만큼 돌고 있었다는 것을 알았다.",
   "contributes": "압축기와 수문, 배의 엔진처럼 큰 기계를 살리거나 세운다.",
   "skills": ["기계수리"],
   "needsOther": "수문을 언제 닫아야 상어가 해변으로 새지 않는지 기록을 맞춰 줄 사람이 필요하다."
  }
 ]
}
```

볼 점:
- **목표는 하나, 몫은 둘.** `contributes`가 서로 다르고, `needsOther`가 서로를 필요하게 만든다.
- **개인 목표·비밀·대가가 없다.** `past`는 끝난 일, `joins`는 눈앞에서 겪은 일이다.

| 항목 | 나쁜 예 | 고친 예 |
|---|---|---|
| 함께 지는 이유 | 친구라서 | 둘 다 배가 들이받히는 것을 봤고 페리 표가 함께 묶였다 |
| 각자의 몫 | 열심히 돕는다 | 배출 시각을 맞춰 낸다 / 수문과 엔진을 손본다 |

## 6. 세계 재료 발췌 — 《죠스》

세계 재료는 여섯 갈래로 나눠 낸다(02 생성 순서). 아래는 종류마다 몇 개만 뽑은 발췌라 수는 모자란다(소소한 사건만 최소 8개를 다 채웠다). 실제 정본은 02 8절의 분량(장소 12~16, 이름 있는 NPC 15, 사이드 12~16, 소소한 사건 8+)을 채운다.

```json
{
 "conditions": ["7월 초 여름밤은 9시에야 어두워진다","연휴 내내 폭풍 주의보로 바다가 거칠다"],
 "weather": {"season":"summer","climate":"coast"},
 "tide": {"highAt":"17:30"},
 "documents": [
  {
   "id": "doc_ledger_page",
   "kind": "ledger",
   "title": "냉동 창고 출하 장부의 한 장",
   "author": "창고 주임의 글씨",
   "date": "6월",
   "body": "6월 3일 — 대구 240상자 출하. 잔여 폐기 0.\n6월 10일 — 고등어 310상자 출하. 잔여 폐기 0.\n6월 17일 — 출하 없음. 위생 처리비 입금(관광 기금).\n6월 24일 — 출하 없음. 위생 처리비 입금(관광 기금).\n\n연필로 덧쓴 글씨: 폐기는 0인데 드럼통은 왜 매주 비는가.",
   "attach": {"pathId":"l2_ledger"}
  },
  {
   "id": "doc_report_draft",
   "kind": "note",
   "title": "찢긴 보고서 초안",
   "author": "D. 코빈",
   "pieces": [
    {
     "body": "…표지를 단 개체는 5월 말부터 항구 입구를 떠나지 않았다. 먹이가 매일 같은 자리에서 나오기 때문으로 보인다. 결론:",
     "attach": {"locationId":"loc_outfall"}
    },
    {
     "body": "이 개체는 항구에 머문다. 배출이 계속되는 한 떠나지 않을 것이다. (이 문단 전체에 붉은 줄이 그어져 있다.)",
     "attach": {"pathId":"l3_tracklog"}
    }
   ],
   "completes": "l2_dale"
  }
 ],
 "incidents": [
  {"id":"inc_gulls","text":"갈매기 떼가 생선 상자를 쪼다가 한꺼번에 날아오른다.","where":["shore","dock"],"when":"day"},
  {"id":"inc_radio","text":"잔교 끝 낚시꾼의 라디오에서 야구 중계가 지직거린다.","where":["dock"]},
  {"id":"inc_truck","text":"아이스크림 트럭의 종소리가 해변 쪽에서 가까워졌다 멀어진다.","when":"day"},
  {"id":"inc_flags","text":"연휴 깃발 줄이 바람에 한 번 크게 펄럭인다.","where":["road","dock","shore"]},
  {"id":"inc_compressor","text":"냉동 창고 압축기가 덜컹 멈췄다가 다시 돈다.","where":["loc_outfall"]},
  {
   "id": "inc_bell",
   "text": "항로 부표의 종이 밤바다에서 느리게 울린다.",
   "where": ["shore","dock","water"],
   "when": "night"
  },
  {"id":"inc_nets","text":"그물을 깁던 노인이 바늘을 입에 문 채 콧노래를 흥얼거린다.","where":["dock"],"when":"day"},
  {
   "id": "inc_dog",
   "text": "누군가의 개가 방파제 끝까지 뛰어갔다가 주인이 부르자 꼬리를 흔들며 돌아온다.",
   "where": ["shore","road"],
   "when": "day"
  }
 ],
 "puzzles": [
  {
   "id": "pz_locker",
   "kind": "lock",
   "title": "주임의 사물함 자물쇠",
   "prompt": "사물함 문 안쪽에 분필로 적힌 글: '첫 배가 들어온 해, 거꾸로.'\n벽의 액자에는 '크레인 수산 — 1948년 첫 출하'라고 적혀 있다.",
   "answer": ["8491"],
   "hint": "액자의 연도를 뒤에서부터 읽는다.",
   "attach": {"locationId":"loc_outfall"},
   "reward": {"pathId":"l2_ledger"}
  }
 ],
 "map": {
  "areas": [
   {"id":"ar_amity","name":"애미티 섬","x":55,"y":50,"kind":"island","note":"여름 휴양지. 연휴 손님으로 붐빈다"},
   {"id":"ar_mainland","name":"본토 항구","x":15,"y":30,"kind":"town","note":"페리로 40분"}
  ],
  "regions": [
   {"id":"rg_town","areaId":"ar_amity","name":"애미티 시내","open":true},
   {"id":"rg_harbor","areaId":"ar_amity","name":"어항과 방파제","open":false}
  ],
  "routes": [{"from":"ar_mainland","to":"ar_amity","how":"페리","minutes":40}]
 },
 "locations": [
  {
   "id": "loc_outfall",
   "name": "냉동 창고 뒤 배출구",
   "regionId": "rg_harbor",
   "pos": {"x":72,"y":64},
   "terrain": "shore",
   "look": "생선 기름이 번들거리는 배출구와 빈 드럼통 더미",
   "ambience": {"calm":"seaside_day","dread":"harbor_storm"},
   "connections": [{"to":"loc_jetty","minutes":4},{"to":"loc_breakwater","minutes":6}],
   "exits": ["창고 옆 좁은 자갈길을 따라 4분이면 어항 잔교","물가 바위를 타고 6분 내려가면 방파제 뿌리"],
   "hidingSpots": ["빈 드럼통 더미 뒤","창고 지하 수문실 계단 밑"],
   "items": ["it_barrels"],
   "conditions": ["바닥이 생선 기름으로 미끄럽다","배출구 바로 앞은 발이 닿지 않는 깊은 물","자정에는 찌꺼기 냄새로 숨쉬기 힘들다"]
  }
 ],
 "npcs": [
  {
   "id": "npc_hal",
   "name": "핼 마시",
   "age": 67,
   "profession": "은퇴한 상어잡이",
   "appearance": "한쪽 귀가 없는 늙은 어부, 소금기에 하얗게 바랜 모자",
   "looks": {"face":"깊게 팬 주름과 가는 눈","hair":"짧게 깎은 흰 머리","mark":"왼쪽 귀가 없다","outfit":"소금기에 바랜 모자와 기름 먹인 작업복"},
   "knownBy": ["P1"],
   "depth": "core",
   "basis": "어부와 현상금 사냥꾼",
   "type": "fixer",
   "typeLine": "상어는 자기만 안다고 믿는다. 누가 작살을 잘못 쥐면 말없이 빼앗아 고쳐 쥐여 준다",
   "origin": {"kind":"resident","since":"이 섬에서 나고 자랐다"},
   "incident": {"exposure":"saw","line":"토미가 사라지기 전날 밤, 배출구 근처 물 위로 올라온 지느러미를 잔교 끝에서 봤다"},
   "want": {
    "line": "토미 일을 신고하지 않은 걸 누구에게든 털어놓고 용서받는 것",
    "about": "npc_tommy_mother",
    "toward": "avoid",
    "ifLeft": "토미 어머니가 잔교에 찾아오면 핼은 헛간 문을 걸고 나오지 않는다. 그녀는 문 앞에 꽃을 두고 간다"
   },
   "first": "낯선 사람이 잔교에 들어서면 그물 깁던 손을 멈추고 신발부터 본다. 뱃사람 신발이 아니면 다시 그물을 집는다",
   "crisis": {"does":"작살을 들고 물가로 먼저 뛰어든다. 남이 막아도 듣지 않는다","effect":"lead"},
   "protects": ["자기 헛간의 작살과 드럼통","토미 가족"],
   "knows": ["굶은 상어는 피 냄새 띠를 따라 얕은 모래톱까지 올라온다","냉동 창고가 밤마다 무언가를 흘려보낸다는 것"],
   "doesNotKnow": ["의회 기금에서 크레인에게 돈이 나간다는 것"],
   "hides": [
    {
     "what": "토미가 사라지기 전날 밤, 배출구 근처에서 지느러미를 보고도 신고하지 않았다",
     "why": "크레인 창고에서 헐값에 얼음을 얻어 겨우 배를 유지하고 있어서, 창고 일이 알려지면 배를 잃는다"
    }
   ],
   "voice": {
    "samples": ["바다는 거짓말을 안 해. 거짓말은 뭍에서 하지.","그놈은 배고플 때 얕은 데로 와. 배부를 땐 너희 따위 안 봐."],
    "honorific": "반말",
    "register": "짧고 거칠다"
   },
   "schedule": [
    {"fromMinute":0,"toMinute":300,"locationId":"loc_jetty","doing":"잔교 끝에서 그물을 깁는다"},
    {"fromMinute":300,"toMinute":1440,"locationId":"loc_hal_shed","doing":"헛간에서 술을 마시며 작살을 간다"}
   ],
   "ifPcAbsent": "연휴 둘째 날 밤 혼자 작은 배를 끌고 나가 상어를 잡으려다 배가 뒤집힌다",
   "helpLimit": "작살과 드럼통은 빌려주지만, 크레인 창고에 대해서는 증거를 보기 전엔 말하지 않는다",
   "guards": [{"ask":"secret","what":"크레인 창고 밤일에 대해 아는 것을 털어놓는 일","protects":"잔교의 늙은 어부들","opensWhen":[{"clue":"l2_ledger"}],"how":"창고 장부를 찾아 눈앞에 보인다","find":"사물함 문 안쪽의 분필 글씨와 크레인 수산 액자를 살핀다"}],
   "refuses": "의회 사람과 같은 자리에 서는 것",
   "quirk": "상어 얘기만 나오면 무섭게 진지하다가, 갈매기가 모자를 채 가면 온 잔교를 뛰어다니며 욕을 한다",
   "values": ["정직함","용감함"],
   "socialSkill": 55,
   "profile": {
    "likes": "새벽 썰물 때의 잔교, 독한 럼 한 모금",
    "dislikes": "넥타이 맨 의회 사람들, 상어를 그냥 '물고기'라고 부르는 말",
    "fears": "토미 어머니의 얼굴을 다시 마주하는 것"
   },
   "favoriteGift": "철물점의 새 낚싯줄 한 타래(헛간의 줄은 다 삭았다)",
   "personalStories": [
    {
     "id": "ps_hal_boat",
     "ask": "압류 딱지가 붙기 전에 자기 배 '메리 엘런'의 엔진 부품을 크레인 창고에서 몰래 되찾아 와 달라",
     "steps": "냉동 창고 뒤 배출구 옆의 부품 상자를 열고, 잔교의 핼에게 가져간다",
     "reward": "상어가 배를 들이받는 순간 핼이 키를 꺾어 한 번 피하게 한다",
     "clueFragment": {"pathId":"l2_outfall","text":"부품 상자 옆 배수 밸브는 밤 열 시마다 열린다"}
    },
    {
     "id": "ps_hal_tommy",
     "ask": "토미 어머니에게 그날 밤 자기가 본 것을 대신 전해 달라. 자기는 그 집 문을 두드릴 수 없다",
     "steps": "토미의 집에 가서 핼의 말을 전하고, 어머니의 대답을 핼에게 가져온다",
     "reward": "최종전에서 핼이 자기 작살을 PC에게 넘기고 드럼통을 직접 박는다",
     "clueFragment": {"pathId":"l3_hal","text":"굶은 상어는 피 냄새 띠를 따라 얕은 모래톱까지 올라온다"}
    }
   ],
   "lie": {
    "claim": "토미가 사라진 날 밤엔 배출구 근처에 가지도 않았다",
    "truth": "그날 밤 핼은 배출구 옆에서 크레인 창고의 얼음을 받다가 지느러미를 보고도 신고하지 않았다",
    "breakers": ["l2_outfall"],
    "lieLine": 1,
    "afterBreak": "confess",
    "testimony": [
     {
      "line": "그날은 독감이라 하루 종일 헛간에 누워 있었어.",
      "pressed": "난로 옆에서 땀만 뻘뻘 흘렸지. 장화? 그건 아침에 젖은 거고.",
      "tell": "장화 쪽으로 눈길이 갔다가 얼른 돌아온다."
     },
     {
      "line": "배출구? 난 그 근처엔 얼씬도 안 해. 냄새가 지독하거든.",
      "pressed": "얼음은…… 크레인네 창고에서 받긴 했지. 낮에. 낮에 말이야.",
      "tell": "말하면서 손가락에 낀 비늘을 바지에 문지른다."
     },
     {
      "line": "토미는 바다를 무서워할 줄 몰랐어. 그게 다야.",
      "pressed": "그 애가 부두 끝에서 손 흔들던 게 마지막이야.",
      "tell": "토미 이름에서 목소리가 갈라진다."
     }
    ],
    "motive": "guilt",
    "askBack": {
     "question": "……내가 그날 봤다고 치자고. 그럼 내가 그 애를 죽인 거야?",
     "answers": [
      {"text":"당신 탓이 아닙니다. 지금 말하면 다음 아이는 살릴 수 있어요.","fits":"yes"},
      {"text":"그건 들어 봐야 알죠.","fits":"maybe"},
      {"text":"신고 안 했으면 공범이나 마찬가지죠.","fits":"no"}
     ]
    },
    "confessLine": "……봤어. 지느러미를. 문짝만 한 걸. 근데 그걸 누가 믿어 줘.",
    "afterHelp": "크레인 창고 뒷문 열쇠가 어디 있는지 알려 준다"
   },
   "turnConditions": [
    {"to":"ally","condition":"PC가 토미의 이빨 조각을 보여 주며 그를 탓하지 않는다"},
    {"to":"flee","condition":"보이드가 그의 배를 압류하겠다고 위협한다"}
   ],
   "stats": {"HP":11},
   "sheet": {
    "characteristics": {"STR":55,"CON":60,"SIZ":60,"DEX":45,"APP":35,"INT":60,"POW":55,"EDU":40},
    "san": 48,
    "luck": 35,
    "skills": {"던지기":60,"조종(배)":70,"자연사":55,"듣기":50},
    "inventory": [{"name":"녹슨 작살","sizeClass":"large","quantity":1,"desc":"자루에 소금 결정이 낀 손작살"}],
    "knowsNpcs": ["npc_boyd","npc_crane"]
   },
   "onThreat": "바다 쪽을 보지 않으려 등을 돌리고 그물만 만진다"
  }
 ],
 "enemies": [
  {
   "id": "en_white",
   "name": "애미티의 백상아리",
   "appearance": "작은 배보다 긴 회색 등과 하얀 배, 수면 위로 드러나는 세모 지느러미와 검고 둥근 눈",
   "tier": 2,
   "threatId": "th_shark",
   "attacks": [
    {"name":"물어 끌고 들어가기","damageExpr":"2d6+DB","range":"접촉(물속·물가)","skill":"물기"},
    {"name":"배 들이받기","damageExpr":"1d6","range":"배 한 척","skill":"들이받기"}
   ],
   "chasePattern": {"speed":"fast","givesUpRounds":3},
   "sanTier": 2,
   "stats": {"HP":32,"DB":"1d6","DEX":60,"물기":55,"들이받기":50,"장갑":2},
   "tier2Banish": "부표 셋이 박히고 크게 다치면 깊은 바다로 물러나 다시 돌아오지 않는다",
   "origin": "source",
   "basis": "거대 백상아리",
   "memory": "피 냄새가 남은 물길은 하루 넘게 다시 돌아와 맴돈다",
   "giveUp": "냄새가 끊기고 먹이가 없으면 반나절 뒤 사람 많은 물가로 옮겨 간다",
   "blockedBy": "뭍, 썰물에 드러난 모래톱, 촘촘한 그물",
   "signature": "부표가 물살을 거슬러 끌려가고, 물린 자리에 반달 모양 이빨 자국이 줄지어 남는다",
   "weakness": {
    "what": "굶은 채 얕은 모래톱으로 올라오면 등이 드러나 부표를 박을 수 있다",
    "learnFrom": ["l3_hal","l3_sandbar","th_shark.th_shark_s2"]
   }
  }
 ],
 "items": [
  {
   "id": "it_barrels",
   "name": "노란 드럼통 부표 세 개",
   "sizeClass": "haul",
   "locationId": "loc_outfall",
   "quantity": 3,
   "desc": "빈 노란 드럼통에 밧줄과 작살 고리를 단 것. 물에 띄우면 사람 둘이 매달려도 가라앉지 않는다",
   "lore": "핼 마시가 상어잡이 때 쓰던 부표다. 크레인이 찌꺼기를 담아 버리려고 빌려 가서 돌려주지 않다가, 감사가 나온다는 소식에 비워서 창고 뒤에 숨겼다. 통 안쪽에 아직 비린 기름이 말라붙어 있다",
   "concealed": {
    "where": "냉동 창고 뒤 빈 드럼통 더미 맨 아래, 방수포 밑",
    "requires": "자정 배출 때 경비가 자리를 비우는 틈을 노리거나, 핼 마시가 위치를 알려 준다"
   },
   "lies": {
    "kind": "noisy",
    "how": "빈 드럼통 더미를 무너뜨려야 맨 아래 세 개가 나온다. 쇠통 구르는 소리가 부두 끝까지 울린다",
    "quietBy": ["밧줄로 위의 통을 하나씩 매달아 내리기","자정 배출 소음에 맞춰 끌어내기"]
   },
   "ownerId": "npc_hal"
  }
 ],
 "kitMoments": [
  {
   "slot": "P1",
   "item": "방수 손전등",
   "locationId": "loc_outfall",
   "how": "자정 배출 때 수문실 계단 밑은 빛 한 점 없다. 손전등이 있으면 드럼통 더미 아래 방수포를 찾아낸다"
  },
  {
   "slot": "P1",
   "item": "나일론 밧줄 한 타래",
   "locationId": "loc_outfall",
   "how": "배출구 앞 깊은 물에 빠진 사람을 끌어올리거나 드럼통 셋을 한 줄로 묶어 부표를 만든다"
  },
  {
   "slot": "P1",
   "item": "아버지의 수중 칼",
   "locationId": "loc_outfall",
   "how": "상어가 물고 끌어갈 때 아가미를 찔러 한 번 놓치게 만든다"
  }
 ],
 "start": {
  "settling": {
   "unease": [
    "어항 잔교에 앉은 갈매기들이 물 쪽으로는 한 마리도 내려앉지 않는다",
    "굴 따는 아이들이 오늘은 하나도 보이지 않는데, 아무도 그 이유를 말하지 않는다",
    "식당 주인이 '해산물 오늘 없음' 팻말을 걸었다가 손님이 오자 급히 뗀다",
    "새벽 3시, 항구 안쪽에서 무언가 큰 것이 수면을 치는 소리가 한 번 들린다"
   ],
   "traces": [
    {"what":"방파제 아래 말뚝에 반달 모양으로 줄지어 파인 자국","enemyId":"en_white"},
    {"what":"잔교 끝에 묶어 둔 고깃배 그물이 통째로 찢겨 물에 늘어져 있다","enemyId":"en_white"},
    {"what":"섬 신문 구석 '익사 사고' 기사 옆, 누군가 볼펜으로 지느러미를 그려 놓았다","enemyId":"en_white"}
   ]
  }
 },
 "redHerrings": [
  {
   "id": "rh_tiger",
   "claim": "잔교에 매달린 뱀상어가 바로 아이들을 문 그 상어다",
   "foundAt": "loc_outfall",
   "points": "npc_dale",
   "refutedBy": "l3_tracklog",
   "alsoUseful": "데일은 그 뱀상어의 배를 갈라 보자며 연구소 냉장 창고 열쇠를 빌려주고, 거기서 항적 기록 이야기를 꺼낸다",
   "believedBy": "npc_dale",
   "why": "자기 배로 그 뱀상어를 잡아 올린 날, 시장이 사진을 찍고 상금을 줬다. 아니라면 그 돈을 돌려줘야 한다"
  }
 ],
 "townAttitude": {"kind":"hushed","how":"애미티 사람들은 상어 이야기가 나오면 관광철 걱정으로 말을 돌린다"},
 "departures": [],
 "outsideHelp": {
  "means": "항만 사무소의 해안 경비대 무선",
  "ifCalled": "해안 경비대 순시선 한 척이 잠수부 둘을 싣고 온다",
  "why": "시장이 '상어는 이미 잡혔다'고 먼저 보고해서, 경비대는 7월 4일 행사가 끝난 뒤에야 확인하러 나선다",
  "arrivesAtMinute": 3000,
  "withExit": {
   "kind": "meet",
   "how": "순시선은 행사가 끝난 뒤에야 항구 밖에 닿아 마지막 페리를 호위한다. 그 전에 PC가 모래톱에서 상어를 묶어 두고, 막힌 잔교를 지나 그 페리에 스스로 올라야 한다(출항 시련)"
  }
 }
}
```

볼 점:
- **핼 마시는 가까워질 거리와 거짓말을 함께 지닌다.** 거짓말(`lie.claim`)은 숨기는 것(`hides`)과 같은 일이고, 깨는 증거(`breakers`)는 정상 경로의 핵심 단서 `l2_outfall`이다. 증언 셋 중 둘째 줄이 거짓말이다(`lieLine: 1`, 0부터 센다). 그 줄을 말할 때의 버릇(`tell`)은 손가락의 비늘을 바지에 문지르는 것이다.
- **허당끼**(`quirk`): 상어 앞에서 진지한 늙은 어부가 갈매기에게 모자를 뺏기면 잔교를 뛰어다닌다. 웃음의 원칙은 04 5절.
- **인계 후보에게 `sheet`**: PC를 잃은 플레이어가 이어받을 수 있게 실제 값이 있다(05 7절). 이 발췌는 엔진 예시 파일 그대로라 `sheet.carries`, 인계 후보 수(주연 수 + 1명 이상)와 다른 조건(03 3절 '인계 후보'), 땅의 생김새 `map.features`와 장소의 `use`(02 6절 '지도'), 추적 사이드·사건 대비·뒤따르는 위기·`fullWin.ends`(02 1·4·6절)를 보이지 않는다: 실제 제출에는 모두 있어야 한다.
- **보스 적이 뼈대와 맞는다**: `th_shark`의 2등급 적, HP 32, 한 번에 최대 18, 이성 판정 2등급, 퇴거 조건, 약점을 배울 곳(`learnFrom`)이 뼈대의 단서·단계 id다.
- **최종장 열쇠 물건은 숨어 있다**(`concealed`)고, 시끄럽게 놓여 있다(`lies.kind:"noisy"`, 조용히 꺼내는 길 `quietBy`).
- **`start.settling`**은 기의 도입을 채우는 재료다: 위화감은 평소와 어긋난 작은 것, 흔적은 위협이 실제로 남긴 것이다(04 0-1절).
- **물건의 주인과 이야기가 맞는다**: 드럼통(`it_barrels`)의 주인은 핼 마시(`ownerId:"npc_hal"`)이고, `lore`가 그것이 왜 크레인 창고 뒤(`loc_outfall`)에 있는지 말한다(크레인이 빌려 가서 돌려주지 않았다). 뼈대의 열쇠 얻는 길도 같은 이야기다(2절).
- **바깥의 도움**(`outsideHelp`)에 언제와 왜가 있고, `withExit:"meet"`라 도움은 출항 시련의 끝에서 받을 뿐 최종장을 대신 치르지 않는다. 탈출 수단은 하나다: 순시선은 출항 시련이 태우는 바로 그 마지막 페리를 호위할 뿐, 따로 태워 주는 배가 아니다(2절 "탈출은 하나다").
- **소소한 사건**(`incidents`)은 8개로, 정본의 최소 개수와 같다(02 8절 분량 표).

| 항목 | 나쁜 예 | 고친 예 |
|---|---|---|
| 출구 | 북쪽 길, 남쪽 길 | 창고 옆 좁은 자갈길을 따라 4분이면 어항 잔교 |
| NPC가 숨기는 것 | 사정이 있다 | 지느러미를 보고도 신고하지 않았다 / 창고에서 얼음을 헐값에 얻어 배를 유지해서 |
| 위화감 | 분위기가 이상하다 | 굴 따는 아이들이 오늘은 하나도 보이지 않는데 아무도 이유를 말하지 않는다 |

## 7. 합류 사건

**전체 사건의 예시 파일은 없다.** 형식은 `trpg_v2_submit_majors`의 도구 스키마(엔진 `v2/src/schemas.mjs`의 `MAJOR`), 기준은 02 4절·8절이다. 쓸 때 지킬 것만 요약한다(엔진이 반려한다):
- `act`: 첫 사건은 `gi` 하나뿐이고 `order:1`, `core:true`다. 그 뒤 승(`seung`) 5~6개, 전(`jeon`) 3~4개(3인은 하나 더). 순서대로 구간이 거꾸로 가지 않는다.
- 진상: 2층을 여는 반전(`twist.layer:2`)은 승·전 사건에만, 3층은 전 사건에만.
- 필수 사건(`core:true`)마다 `answers` 1개 이상. 아래는 그 한 항목의 예다(엔진 시험이 형식을 검사하는 조각, 이 죠스 판의 첫 사건: 물에 빠진 선원을 끌어올린다. `target`이 첫 사건 안의 것이다).
- 뼈대 방아쇠가 가리키는 사건·장소·물건 id는 마지막 호출(`done:true`)에서 실제로 있는지 검사된다.

```json
{
 "id": "ans_pull_sailor",
 "does": "상어가 다시 돌아오기 전에 물에 빠진 선원을 부두로 끌어올린다",
 "skills": ["수영","던지기","관찰"],
 "target": ["선원","사람","밧줄"],
 "verbs": ["끌어","당기","던지","던져","건지","건져"]
}
```

`does`는 카드의 판정 목적이 된다. `target`(대상 낱말)과 `verbs`(동사 어간)가 플레이어의 말에 함께 들어가야 이 대응으로 인정된다. `skills`는 쓸 수 있는 기술이다.

## 8. 최종장 — 《죠스》

합류 사건 마지막 호출(`done:true`)에 함께 내는 `finale`이다. 국면은 뼈대 `finalBoss.phases`와 순서·개수가 같고(셋), 장소와 물건은 세계 재료에 있는 것만 쓴다.

```json
{
 "bossLocationId": "loc_sandbar",
 "phases": [
  {
   "goal": "피 냄새 띠를 흘려 상어를 썰물 모래톱까지 끌어올린다",
   "skills": ["조종","자연사"],
   "target": ["미끼","찌꺼기","상어"],
   "verbs": ["뿌리","흘리","붓","끌"]
  },
  {
   "goal": "드럼통 부표를 작살에 걸어 상어에게 박아 잠수를 막는다",
   "skills": ["던지기","격투"],
   "target": ["작살","부표","드럼통"],
   "verbs": ["던지","던져","박","꽂","찌르","찔러"],
   "items": ["it_barrels"]
  },
  {
   "goal": "얕은 물에서 몸부림치는 상어에게서 서로를 떼어 내고 마지막 부표를 고정한다",
   "skills": ["회피","기계수리"],
   "target": ["밧줄","부표","상어","동료"],
   "verbs": ["묶","감","당기","당겨","끌어"]
  }
 ],
 "exit": {
  "locationId": "loc_ferry_pier",
  "crossing": {
   "goal": "막힌 잔교를 지나 마지막 페리에 함께 오른다",
   "skills": ["설득","잠행","회피"],
   "target": ["페리","배","잔교"],
   "verbs": ["타","오르","올라","건너"]
  }
 }
}
```

볼 점:
- **국면마다 실제 행동이다.** 목표·기술·대상·동사가 그 장면의 것이다. 2국면은 드럼통(`items`)을 일행이 지녀야 열린다.
- **쓰는 양**(`spend{물건id:개수}`)은 이 예시에 없다. 쓰면 국면마다 적고, 모자라면 엔진이 판정 전에 막고 남은 양을 기록한다(`means_missing{need, have}`, 06 1절). "모두 얼마가 드는지"를 따로 적는 칸은 엔진에 없다.
- **탈출**(`exit`)은 건너는 자리(`locationId`)와 건너기 판정(`crossing`)이다. 엔진이 뼈대 `exitTrial`에 합치므로 탈출은 하나다(2절).
- 보스가 나오는 국면(`finalBoss.appearsAtPhase`)은 이 예시에서 생략했다(기본값 0: 첫 국면을 넘기면 시련 장소에 나온다, 06 1절).
