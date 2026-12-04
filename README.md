# TRPG-RULE

ChatGPT 프로젝트에서 AI 키퍼가 진행하는 한국어 생존 공포 TRPG의 **룰북**이다. 키퍼(ChatGPT)는 이 룰북을 읽고, 수치·판정·시간·저장은 연결된 MCP 엔진([trpg-engine](https://github.com/gusghdkrl-dotcom/trpg-engine))이 맡는다.

## 룰북은 어디에

- [`rules-v2/`](rules-v2/README.md): 현행 룰북 한 벌. 색인은 `rules-v2/README.md`.
  - `PROJECT_INSTRUCTIONS.md`: 키퍼가 항상 읽는 지침(ChatGPT 프로젝트 지침 칸에 넣는다).
  - `00`~`06`과 예시 `02a`·`04a`: 필요할 때 여는 담당 원문.
- `dist/TRPG-RULE-v2-project.zip`: 같은 커밋의 룰북으로 만든 설치본 하나.

**[최신 룰북 ZIP 다운로드](https://github.com/gusghdkrl-dotcom/TRPG-RULE/raw/refs/heads/main/dist/TRPG-RULE-v2-project.zip)**

## ChatGPT 프로젝트에 설치

1. ZIP을 받아 풉니다.
2. `rules-v2/PROJECT_INSTRUCTIONS.md` 내용을 프로젝트 지침 칸에 붙여 넣습니다.
3. 나머지 `rules-v2/*.md`와 `RULESET.md`를 프로젝트 파일로 올립니다(같은 이름은 교체, ZIP에 없는 옛 룰북 파일은 지움).
4. 대화에서 TRPG MCP 앱(커넥터)을 켭니다. 파일만 올려서는 도구가 연결되지 않습니다.
5. 기존 게임은 `requestId`로 이어 합니다. 룰북을 바꿔도 진행 중인 세계는 다시 만들지 않습니다.

자세한 순서는 ZIP 안의 `UPLOAD_GUIDE.txt`에 있다. 실제 캠페인 정본·세이브·인증정보는 이 저장소와 ZIP에 넣지 않는다.

## 검사와 내보내기

```
python3 scripts/rulebook.py check-v2    # 구조 검사(파일·색인·링크·코드 블록·지침 7,800자)
python3 scripts/rulebook.py export-v2   # 검사 후 dist/TRPG-RULE-v2-project.zip 다시 만듦
```

Windows에서는 `python` 앞에 `$env:PYTHONUTF8="1"`을 둔다. `main`에 올리면 GitHub Actions가 같은 내보내기를 다시 돌려 ZIP이 원문과 같은지 확인한다.

## 개발

작업 규칙은 [AGENTS.md](AGENTS.md) → [docs/PATCH_POLICY.md](docs/PATCH_POLICY.md) 순서로 읽는다. 변경 기록은 [DEVLOG.md](DEVLOG.md).

이 저장소는 2026-12-04에 `main` 하나로, 이전 이력 없이 새로 시작했다.
