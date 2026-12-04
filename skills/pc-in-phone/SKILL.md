---
name: pc-in-phone
description: PC의 선택한 화면과 AI 질문 창을 휴대폰 PWA로 묶는다.
---

# 내 PC를 폰 안으로 만들기

## 1. 먼저 설명

사용자에게 만들 결과를 한 문단으로 설명한다. 기존 배포 폴더를 열거나 복사하지 않는다.

## 2. PC 화면 찾기

`python scripts/discover.py`를 실행한다. 찾은 화면 목록을 새로 보여 준 뒤, 폰에 넣을 화면을 사용자가 고르게 한다. 선택 전에는 `apps.json`을 만들지 않는다.

## 3. 선택만 기록

`template/apps.example.json`을 참고해 `template/apps.json`을 만든다. 주소는 직접 포트 주소 대신 로컬 서버를 거치는 상대 경로나 같은 기기 연결 경로를 쓴다. `server/bridge.config.example.json`을 참고해 사용자가 고른 작업 폴더만 `allowed_dirs`에 넣는다.

## 4. 실행과 검사

`python server/bridge.py --port 8787`을 실행하고 `python scripts/selftest.py`가 통과하는지 확인한다.

## 5. 같은 기기 연결

연결 도구 로그인 상태를 사용자가 직접 확인하게 한다. 로그인되어 있으면 `tailscale serve --bg 8787` 방법과 `https://<pc이름>.<tailnet>.ts.net` 형식 주소를 안내한다. 인터넷 전체 공개 기능은 안내하거나 켜지 않는다.

## 6. 휴대폰 처음 실행

주소를 연다. 처음 한 번만 화면의 코드 버튼에서 PC에 표시된 비밀 코드를 입력한다. 아이폰은 공유 메뉴에서 홈 화면에 추가, 안드로이드는 브라우저 메뉴에서 앱 설치를 선택한다.

## 7. 안전 확인

`references/security.md`의 7개 항목을 하나씩 확인하고 결과를 새로 보고한다.

## 8. 끝 보고

만든 파일, 연결 주소 형식, 다음에 추가할 항목을 짧게 보고한다. 다음 항목 예: 앱 목록 편집, 폴더 바로가기, 작업 상태 표시.
