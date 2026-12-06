# 1단계 여섯 번째 작업: SAN과 광기

쪽수는 K 수호자 룰북 23135의 인쇄 쪽. "구현"은 로컬 시험 통과 상태이며 1단계 완료가 아니다.

## 파일

| 파일 | 내용 | 근거 |
|---|---|---|
| `src/sanity.mjs` | 손실식, SAN 판정, 손실 정산, 일시적·부정기·영구 광기, 신화 지식, 시간 경과 | p.154–156, 163–164, 169 |
| `src/commands/sanity.mjs` | 노출, 비자발 행동, 발작, 망상·현실 검증, 회복 명령 | p.154–169 |
| `src/sanity-gate.mjs` | 광기가 다른 명령에 거는 제한과 벌점 주사위, 라운드·시간 경과 정산 | p.156–159, 162, 164 |
| `src/data/sanity.mjs` | 발작표 VII·VIII, 공포증·집착 표 IX·X (등록부에서 생성, 시험으로 일치 확인) | p.157, 159–161 |

## 흐름

1. `san.check` — 노출. 1D100을 현재 SAN과 비교하고 손실을 정산한다.
2. 실패했으면 `san.involuntary` — 키퍼가 비자발 행동을 지정한다. 성공하면 손실이 있어도 없다.
3. 광기가 시작됐으면 `san.bout` — 실시간 또는 요약. 비자발 행동이 남아 있으면 그것부터 넣는다. 발작을 처리하기 전에는 그 조사자가 움직이지 못하고, 시계를 움직이는 명령(`time.advance`, `treatment.medicine`)도 거부된다. 죽은 조사자의 대기는 시간을 막지 않는다. 전투·추격 중에는 요약을 고를 수 없다.
4. 실시간 발작은 전투·추격의 라운드 종료가, 그 밖에서는 `san.boutRound`가 센다. 요약 발작은 시간이 지나거나 `san.endBout`로 끝난다.
5. 이후는 기저 광기. 1점이라도 잃으면 새 발작이 대기한다.
6. 회복: `time.advance`(일시적), `san.rest`, `san.treatment`, `san.recover`.

## 명령

| 명령 | 입력 | 결과의 주요 값 |
|---|---|---|
| `san.check` | `investigatorId`, `encounterId`, `source`, `loss`("1/1D6"), `mythos`, `creature` | `roll`, `passed`, `fumble`, `loss{lost,before,after,day,onset,int,temporary,mythos,bout}`, `involuntary`, `next`, `open` |
| `san.involuntary` | `checkId`, `kind`(jump·cry·movement·combat·freeze·other), `description` | `next` |
| `san.bout` | `mode`(realtime·summary), `choose`, `description`, `hours`+`hoursReason`, `phobia`, `mania`; 항목을 고른 때 `affliction`·`place`·`entryIndex`, 강도는 `carriesPossession`·`possession`·`kept`·`cashKept`+`keptReason` | `entry`, `limits`, `rounds` 또는 `hours`, `review`, `phobia`·`mania`, `battered`, `robbed` |
| `san.boutRound` / `san.endBout` | — / `reason`, `spared`(battered·robbed) | 남은 라운드 / 통제권 반환, 아직 일어나지 않은 것의 되돌림 |
| `san.backstory` | `category`, `text` 또는 `remove`, `index`, `playerAgreed` | 발작당 한 번(끝난 뒤에도 다음 발작 전까지) |
| `san.newDay` | `reason` | 하루 누적 초기화 |
| `san.delusion` / `san.realityCheck` | `description`, `endsPrevious` / `doubts` | 실패면 1점 손실과 발작 |
| `san.exposure` | `kind`, `name`, `active`, `reason`, `index`(생성 때 시트에 적은 공포증·집착을 등록) | 벌점 주사위가 걸리는 상태 |
| `san.analystAid` | `analyst`, `aim`(ignore·delusion), `kind`, `name` | 정신분석 성공으로 공포증·집착을 잠시 무시하거나 망상을 알아봄 (p.162–163) |
| `committal.admit` / `evaluate` | `basis`(voluntary·observation·assessment·guardian), `institution`, `reason`, `rating`; 근거별 입력 / `evidence`, `days` | `confinement` |
| `committal.court` / `leave` | `ruling`(discharge·commit·guardianship), `ground`, `guardian` / `way`(own_choice·guardian·court·escape) | `confinement` |
| `san.rest` / `san.recover` | `safePlace`, `goodNight` / `reason` | 일시적 / 부정기 회복 |
| `san.treatment` | `care`(private·institution), `rating`+`ratingReason`, `safeFromTrauma` | `result`(success·no_progress·rebels), `cured` |
| `san.therapy` | `analyst`, `monthSpent`, `remove` | SAN 증가 또는 공포증·집착 제거 |
| `san.selfHelp` / `san.keyConnection` | `index`, `occasion`, `action`, `revision`, `unrelatedToMythos` / `index`, `checkId` | 성공 +1D6, 실패 −1과 항목 개정 |
| `san.award` | `investigatorIds`, `dice`, `occasion` | 각자 굴림, 최대 SAN 상한 |

현재 상태는 `core.sanity(id)`가 `phase`(sane·bout·underlying·permanent)와 `awaiting`(involuntary·bout)으로 돌려준다.

## 발작표 대조 (50차, p.156–159)

코어가 적는 것은 시간, 제한(`limits`), 수치, 배경이고, 무엇을 어떻게 하는지는 키퍼가 `description`과 서술로 정한다. 발작마다 시트의 `insanity.bouts`에 방식·항목·시간·제한·키퍼의 서술·배경 변경·끝난 까닭이 남는다.

| 항목 | 원문이 정한 것 → 코어 | 키퍼에게 맡긴 것 |
|---|---|---|
| 모든 발작 | 통제권은 키퍼(조사자의 행동에는 `keeperControl`), 발작 중 SAN 손실 없음, 배경 한 항목 변경·추가·삭제 | 행동을 지정할지 지침만 줄지, 어느 항목을 |
| VII 1 기억상실 | 1D10 라운드 | 무엇을 잊었는지 |
| VII 2 심인성 장애 | 라운드, `affliction`(blindness·deafness·limbs) 기록 | 그 장애가 막는 행동과 벌점 |
| VII 3·4 폭력·편집증 | 라운드 | 대상과 행동 |
| VII 5 중요한 사람 | `review`로 배경의 중요한 사람을 돌려주고 `entryIndex` 기록 | 누구를 그로 여기고 어떻게 구는지 |
| VII 6·8 기절·히스테리 | `incapacitated`: 차례를 넘기는 것과 대응하지 않는 것만 | 묘사 |
| VII 7 공황 도주 | `compelled_to_get_away`: 남의 응급처치·의학·간병을 거부(남을 두고 감) | 수단과 경로. 싸움·추격의 행동은 `keeperControl` |
| VII 9 공포증 | 새 공포증을 시트·배경에 적고, 발작 동안은 대상이 있는 것으로 노출(벌점은 p.159대로) | 상상 속 대상 |
| VII 10 집착 | 새 집착을 시트·배경에 | 채우려는 행동. 주사위 벌점은 p.159가 기저 광기에 두므로 자동으로 걸지 않음 |
| VIII 요약 공통 | 1D10시간(키퍼가 이유를 대면 다른 값), `away_from_the_scene` | 깨어난 곳과 그사이의 일 |
| VIII 2 강도 | 현금과 들고 있던 기록 장비를 없앰(`lost`), 소중한 소유물은 Luck 판정 후 잃으면 배경에 표시(핵심 연결이면 잃음) | 값없거나 몸에 없던 것(`kept`·`cashKept`와 이유), 기록 없는 소지품 글 |
| VIII 3 구타 | HP를 광기 전 값의 절반으로, 중상 아님, 올리지 않음 | 경위 |
| VIII 4 폭력 | 시간 | 흔적·기억·상대·살해 여부 |
| VIII 5·6 이념·중요한 사람 | `review`·`entryIndex` | 어떻게 드러내고 다가갔는지 |
| VIII 7 수용 | `place`(psychiatric_ward·police_cell) | 그곳의 사정. 병원 절차는 S03 |
| VIII 8 도주 | 시간 | 어디까지 |
| VIII 9·10 공포증·집착 | 시트·배경에 적음 | 조치·탐닉의 모습 |
| 끼어듦(p.158) | `san.endBout`의 `spared`: 구타·강도 중 아직 일어나지 않았던 것을 되돌림 | 무엇이 이미 일어났는지 |
| 조우 기록(p.157) | 종류가 정해진 괴물의 `san.check`는 광기 여부와 무관하게 "Encounters with Strange Entities"에 적고 잃은 SAN을 더함 | 문구 다듬기(`san.backstory`), 종류 없는 만남 |

## 정신병원 (51차, p.165–166)

상태는 조사자 시트의 `confinement`(status inside·released·at_large, 근거, 시설, 입소 시각, 기한, 평점, 후견인, 박탈된 권리, 이력). 근거가 있는지는 키퍼가 정하고 코어는 갈래와 기한을 지킨다. 설득·면담의 판정은 키퍼가 따로 연다.

| 구분 | 원문 → 코어 |
|---|---|
| 입원 판단: 자의 | 빈 자리, 추천인(references), 비용 지불(또는 무료 시설). 증상이 없어도 됨. 스스로 나감 (p.165) |
| 입원 판단: 관찰 | 면허 있는 의사가 최대 72시간. 증거가 없으면 기한에 저절로 풀림. 심각한 장애의 증거가 모이면 `committal.evaluate`로 평가 수용 (p.165) |
| 입원 판단: 감정 | 의사의 증명: 자신·타인에 대한 위험 + 스스로를 돌볼 수 없어 보임. 기한은 보통 60–180일, 벗어나면 이유. 의사가 재정·운전·치료 결정 권리를 거둘 수 있음 (p.166) |
| 법원 | 퇴원, 수용(무능력 판정 또는 치료를 대가로 한 권리 포기 + 후견인; 범죄적 정신이상은 법원이 후견인), 후견인의 다른 계획(의학적 뒷받침; 자택·항해 등). 감정 기한 전이면 이유. 기한이 지나면 `assessment_period_over`로 알림 (p.165–166) |
| 수용 중 시간 | 시계가 흐르며 이력과 기한이 남음. 부정기 광기의 한 달은 입소 뒤(마지막 치료 뒤)부터 시설에서 보낸 30일 |
| 수용과 장면 (52차) | 사건 안의 수용자는 시설에 속하는 장소(`placeIds`, 사건 안에서는 반드시 적고 지금 서 있는 곳을 포함해야 함. 도착한 뒤에 입소) 밖으로 이동·되돌아감·운반·도주 도착이 거부됨(`confined`). 밖을 향하던 이동은 입소 때 끊김. 벗어나려면 퇴원·해제·탈주를 먼저 |
| 치료 판정 | 수용 중이면 `san.treatment`는 institution만, 수용 중이 아니면 institution 불가. 성공 범위는 입소 때의 평점(기본 50, 5–95)이며 치료 명령·카드는 평점을 받지 않음(52차). 나머지 결과는 p.164–165의 기존 처리 |
| 퇴원 조건 | 후견인을 설득, 직원이 법원에 회복을 알려 법원이 풀어 줌(후견 해제), 담을 넘음(`at_large`, 후견·박탈 유지). 광기가 나아도 법적 수용은 저절로 끝나지 않음 (p.166) |

## SAN 회복 경로 대조 (52차, p.155·165·167–169)

| 원문 | 경로 | 코어 | 시험 |
|---|---|---|---|
| p.167 ① | 키퍼 보상: 식은 같고 각자 굴림, 감액·삭제는 키퍼 | `san.award` | K08.S035 계열 |
| p.167 ② | 기능 90%: 2D6 | `development.phase`, `training.roll`(52차에 추가) | K08.S036, K08.T012#0, 훈련 카드의 저장·재개 |
| p.167 ③ | 정신분석: 월 1회, +1D3, 대실패 −1D6와 치료 종료, 공포증·집착 제거 | `san.therapy` | K08.S037·S038 계열 |
| p.167–169 ④ | 자가 치료: SAN 판정, +1D6 / −1과 항목 수정, 핵심 연결 | `san.selfHelp`, `san.keyConnection` | K08.S039 계열 |
| p.169 | 최대 SAN 상한, 괴물에 익숙해짐과 성장 단계의 −1 | `gainSanity`, `san.check`, `development.phase` | K08.S041, 상한 시험 |
| p.164–165 | 광기 회복에 딸린 +1D3(사설·시설 치료) | `san.treatment` | K08.S025 계열 |
| p.155 | 손실식 예시 12행 | `SAN_COSTS`, `coc_san_guide` | K08.T002, 등록부 대조 |
| p.165 | 손실 심각도 5구간 | `SAN_SEVERITY`, `coc_san_guide` | K08.T011, 등록부 대조 |

p.168은 삽화다. p.169의 선택 규칙(광기의 통찰, 신화 단련, 다중 SAN 판정)은 회복 경로가 아니며 S05에 남는다.

## 여러 조건이 동시에 성립할 때의 순서

원문은 조건을 각각 적을 뿐 순서를 정하지 않는다. 아래 순서는 **구현 결정**이고, 각 단계의 조건 자체는 원문이다.

| 순서 | 처리 | 원문 |
|---|---|---|
| 0 | 발작 중이면 손실도 판정도 없음 | p.156, 164 |
| 1 | 판정. 대실패면 실패 쪽 최댓값, 아니면 성공·실패 쪽을 굴림 | p.154 |
| 2 | 같은 종류 신화 괴물의 누적 상한 적용 | p.169 |
| 3 | 현재 SAN에서 빼고 하루 누적에 더함 | p.154, 156 |
| 4 | SAN 0이면 영구 광기. 여기서 끝(INT·발작·신화 지식·비자발 행동 없음) | p.156 |
| 5 | 부정기 광기가 없고 하루 누적이 하루 시작 SAN의 1/5 이상이면 부정기 광기. INT 판정 없음 | p.156 |
| 6 | 그렇지 않고 제정신이며 한 판정에서 5점 이상 잃었으면 INT 판정. 성공이면 일시적 광기(1D10시간), 실패면 억압 | p.155–156 |
| 7 | 새 광기가 신화 원인이면 신화 지식 +5(첫 번째)·+1, 최대 SAN 갱신 | p.163–164 |
| 8 | 새 광기이거나 이미 광기 중의 손실이면 발작 하나를 대기 | p.156, 158 |
| 9 | 판정이 실패였으면 비자발 행동 대기. 입력은 비자발 행동 → 발작 순서 | p.154 |

한 번의 손실이 5와 6을 함께 채우면 부정기만 적용하고 결과 `open`에 남긴다. 일시적 광기 중에 5를 채우면 두 상태가 함께 남고 발작이 새로 열린다.

## 저장과 재개

손실·시간·발작 라운드는 조사자 시트와 캠페인 시계에 저장한다. 같은 `requestId`를 다시 보내면 저장된 결과를 돌려주고 다시 정산하지 않는다. 파일 저장소로 발작 도중 새 코어를 열어 SAN·신화 지식·남은 라운드·광기 만료 시각·하루 누적·시계가 그대로인지, 반복 요청과 `time.advance`가 한 번만 반영되는지 시험한다(`tests/sanity.test.mjs` 마지막 시험).

## 원문이 정하지 않아 택한 처리 (모두 구현 결정)

| 항목 | 처리 |
|---|---|
| 하루의 경계 | 키퍼가 `san.newDay`로 선언(p.156은 키퍼에게 맡김). 첫 손실 때 기준값을 잡음 |
| 1/5의 산술 | 정확히 1/5 이상(SAN 43은 9부터). 내림 관례(8)를 쓰지 않음 |
| 이미 광기 중 5점 이상 손실 | INT를 다시 굴리지 않고 지속 시간을 다시 정하지 않음. `open` 표시 |
| 기저 광기의 추가 발작 | 신화 지식을 더하지 않음. 새 광기(일시적·부정기)가 시작될 때만 |
| 대실패의 범위 | 일반 판정의 대실패 범위를 현재 SAN에 적용 |
| 실시간 발작의 시간 | 1D10 한 번이 지속 라운드이자 표의 "1D10 라운드" |
| 전투 밖의 실시간 발작 | `san.boutRound`로 세거나 `time.advance`가 지나면 끝남 |
| 치료 중 반발의 손실 | 판정 결과의 손실이 아니므로 일시적 광기를 일으키지 않음. 부정기(1/5)·영구는 적용 |
| 정신분석 대실패의 손실 | 위와 같음 |
| 신화 지식으로 최대 SAN이 내려갈 때 | 현재 SAN을 최댓값까지 낮춤. 손실로 세지 않음 |
| 요약 발작 "구타" | 광기가 시작된 손실 때의 HP를 기억해 그 절반(내림)까지. 1 아래로는 내리지 않고, 이미 더 낮으면 그대로. 중상 표시 없음 |
| 요약 발작 "강도"의 범위 | "값있는 것"은 현금 전부와 들고 있는 기록 장비 전부가 기본. 두고 다니는 장비와 자산은 그대로 |
| 도둑맞은 소유물이 핵심 연결일 때 | 핵심 연결을 잃음 |
| 시설 치료의 입소 요구 | 입소 기록 없이는 institution 치료를 열지 않음. 이전 저장의 기록 없는 시설 치료는 입소를 먼저 적어야 함 |
| 재정 권리 박탈 | 구매와 자산 현금화에 `guardianConsent`(동의한 사람)를 요구. 운전·치료 결정은 기록만 |
| 관찰 72시간의 끝 | 증거 입력이 없으면 자동 해제 |
| 도주 발작의 제한 | 남을 돌보는 명령만 막음 |
| 배경 변경의 때 | 발작 중 또는 끝난 뒤 다음 발작 전까지. 삭제는 소유물·특징·신화 물품만 |
| 치료의 한 달 | 30일 |
| 자가 치료 횟수 | 키퍼가 정한 기회(`occasion`)마다 한 번 |
| 비자발 행동 대기 | 그 조사자의 `san.check`·`bout`·`delusion`·`realityCheck`·`rest`·`treatment`·`recover`·`therapy`·`analystAid`·`selfHelp`를 막음. 다른 행동까지 막지는 않음 |
| 비자발 행동의 범위 | 겪은 일에 대한 `san.check`의 실패에만 둠. p.154는 실패한 SAN 판정 일반에 대해 적지만, 현실 검증·자가 치료·치료 판정 같은 되돌아보는 판정에는 대기를 만들지 않음 |
| 하루가 끝나는 다른 때 | `san.newDay` 외에 숙면(`san.rest`), 한 달 치료, 성장 단계에서도 하루 누적을 비움 |
| 영구 광기와 전투 | 참가자로 남아 공격의 대상이 될 수 있고 `none`으로만 대응함. 차례는 건너뜀. 성장 단계·Luck 회복 없음 |
| 요약 발작과 장면 | 집단 Luck, 치료·간병·분석 조력, 전투·추격 시작에 넣을 수 없음. 추격 시작은 대기 중인 발작도 거부 |
| 정신분석의 일시 무시 | 지속 시간이 원문에 없어 키퍼가 `san.exposure`로 되돌림. 대실패의 추가 결과도 키퍼 |
| 정신분석 도움의 재시도 | 같은 망상·노출에 실패한 뒤에는 `push`(방법, 예고한 결과, 키퍼 승인)로 한 번 더(p.84). 강행 실패·대실패면 닫힘. 계속 중인 노출이나 같은 망상(띄어쓰기·대소문자·문장부호만 다른 설명 포함)을 다시 선언해도 유지되며, 키퍼가 노출을 끝냈다가 새로 시작하거나 `endsPrevious`로 이전 망상의 끝을 밝히면 새 대상. 시트의 공포증·집착 한 항목은 하나로만 등록됨 |

## 구현하지 않은 것

- 공포증·집착의 벌점 주사위가 아직 붙지 않는 굴림: SAN 판정(원문은 공포증을 SAN·현실 확인에서 빼고, 집착의 "모든 굴림"에 SAN이 드는지는 따로 정하지 않음. 원문 확인 대기), 접촉 주문의 확률 굴림, 성장·훈련·노화의 굴림. 요약 발작의 귀중품 Luck은 발작 중이라 p.159의 집착 벌점(기저 광기)을 걸지 않는다. 49차에 전투·사격·추격·치료·정신분석에는 붙였다.
- 발작 중 무의식적인 주문 시전·유물 작동·서적 읽기(p.157의 배경 상자)는 주문·서적 명령이 발작 중을 거부하므로 서술로만 남는다.
- 선택 규칙: 광기의 통찰, 신화 단련, 다중 SAN 판정(p.169), 기억상실 초기화(p.163).
- 시설의 비용 산정, 운전·치료 결정 권리 박탈의 강제, 탈주 뒤의 추적, 주(州)마다 다른 법 절차(원문도 정하지 않음).
- 90% 도달 SAN 보상은 성장 단계와 훈련의 굴림에 붙는다. 신화서가 크툴루 신화를 90 이상으로 올리는 경우(숙달로 보지 않음)와 생성 때 90 이상인 기능에는 붙지 않는다.
- 주문·서적·괴물의 개별 SAN 손실값은 해당 장에서 연결한다.
