# 📱 pc-in-phone — Put Your PC (and Your AI Agents) in Your Pocket

**내 PC를 폰 안으로** · [English](#english) · [한국어](#한국어)

[![YouTube](https://img.shields.io/badge/YouTube-Watch%20the%20video-red?logo=youtube)](https://youtu.be/pIkC3Vu9YqI)
[![Channel](https://img.shields.io/badge/YouTube-Subscribe-red?logo=youtube)](https://www.youtube.com/@jaeha-x2f)
![License](https://img.shields.io/badge/license-PolyForm%20Noncommercial-blue)
![Works with](https://img.shields.io/badge/works%20with-Claude%20Code%20%7C%20Codex-black)

> Tell Claude Code or Codex **"Use the pc-in-phone skill to put my PC in my phone"** — the AI looks around your PC, finds the dev screens and AI tools you already run, and builds **your own phone home-screen app** for them. Private, over Tailscale. No app store, no cloud server, no new dependencies.

🎬 **Full walkthrough video:** https://youtu.be/pIkC3Vu9YqI

---

## English

### What it does
- 🔍 **Discovers** the local web screens running on your PC (dashboards, dev servers, tools) and the AI CLIs you have installed.
- 🏠 **Builds a phone home screen** (a PWA — a web app you "Add to Home Screen") with an icon for each screen you pick.
- 🤖 **Lets you instruct Claude Code / Codex from your phone** — send a task, watch progress, read the result, continue the session.
- 🔒 **Stays private** — the PC server listens on `127.0.0.1` only, reaches your phone through Tailscale (your own devices only), and needs a one-time code.

### Quick start (let your AI do it)
1. Clone this repo.
2. Open Claude Code or Codex in the folder and say:
   `Use skills/pc-in-phone/SKILL.md to put my PC in my phone.`
3. Pick which screens go on your phone, open the address on your phone, tap **Add to Home Screen**. Done.

Manual steps: [SKILL.md](skills/pc-in-phone/SKILL.md) · Tailscale setup: [tailscale.md](skills/pc-in-phone/references/tailscale.md) · Safety: [security.md](skills/pc-in-phone/references/security.md)

### Why this exists
AI coding agents are powerful, but they chain you to your desk: waiting approvals, stalled sessions, "is it done yet?". I run my whole one-person business with a team of AI agents on one PC, and this is the setup I use to run it from my phone. This repo is the free, minimal version so you can build yours.

### About the author
Hi, I'm **JH** — not a professional developer. I build and run a one-person company with an **AI agent team** (Claude Code, Codex and more): dashboards, automation, YouTube production, all orchestrated from one PC and controlled from my phone. On my channel I share real, working AI systems — what worked, what broke, and how to copy it.

▶ **Watch & subscribe:** https://www.youtube.com/@jaeha-x2f (Korean with English subtitles)

---

## 한국어

### 이게 뭔가요
클로드 코드나 코덱스에게 **「pc-in-phone 스킬로 내 PC를 폰 안으로 넣어줘」**라고 하면, AI가 내 PC에서 돌고 있는 화면(대시보드·개발 서버·도구)과 AI 명령줄을 찾아 **나만의 폰 홈 화면 앱**을 만들어 줍니다. 테일스케일(내 기기끼리만 잇는 사설망)로 연결해서 밖에서도 내 PC를 폰으로 부립니다.

### 빠른 시작 3단계
1. 이 레포를 내려받습니다.
2. 그 폴더에서 클로드 코드나 코덱스를 열고 `skills/pc-in-phone/SKILL.md 로 내 PC를 폰 안으로 넣어줘` 라고 말합니다.
3. 폰에 넣을 화면을 고르고, 안내된 주소를 폰에서 열어 **홈 화면에 추가**하면 끝입니다.

직접 하고 싶다면:
1. `python scripts/discover.py` 로 PC에서 찾은 화면을 봅니다.
2. 고른 화면만 `template/apps.json`에, 허용할 작업 폴더만 `server/bridge.config.json`에 적습니다(예시 파일을 복사해 만듭니다).
3. `python server/bridge.py --port 8787` 을 실행하고 폰에서 안내된 내부 연결 주소를 엽니다.

처음 실행하면 한 번만 입력할 비밀 코드가 화면에 뜹니다. 이 코드는 공유하지 마세요.

### 안전한 사용
- 서버는 PC 안의 `127.0.0.1`에서만 열립니다.
- AI 요청은 비밀 코드가 있어야 보낼 수 있습니다.
- 허용 목록에 넣은 작업 폴더 밖에서는 AI를 실행할 수 없습니다.
- 인터넷 전체에 공개하는 기능은 쓰지 않습니다.

### 더 꾸미고 싶다면
위젯(숫자 자동 갱신)·테마·알림 배지·실제로 겪은 실수와 해결법은 전자책에 정리했습니다 → https://kmong.com/gig/837656

### 만든 사람
비개발자 1인 운영자 **JH**입니다. AI 에이전트 팀(클로드 코드·코덱스 등)으로 대시보드·자동화·유튜브 제작까지 PC 한 대에서 돌리고 폰으로 지휘합니다. 실제로 돌아가는 AI 시스템을 유튜브에서 그대로 공개합니다 → https://www.youtube.com/@jaeha-x2f

---

## Verify / 검증

```text
python -X utf8 scripts/selftest.py
python -X utf8 scripts/discover.py
```

## License / 라이선스

- **Free for noncommercial use** — personal, study, research (PolyForm Noncommercial 1.0.0).
  개인·공부·연구 등 **돈 벌지 않는 사용은 무료**입니다.
- **Commercial use requires a separate license** (paid products/services, reselling). Open an issue to contact.
  유료 제품·서비스에 넣거나 되파는 **상업적 이용은 별도 상업 라이선스**가 필요합니다. 이슈(문의 게시판)로 연락 주세요.
- Please credit this project when you share or modify it. / 나누거나 고쳐 쓸 때는 출처를 꼭 표시해 주세요.
- Full terms / 전체 조건: [`LICENSE`](LICENSE)

⭐ If this helped, a star and a subscribe help me keep sharing. / 도움이 됐다면 별(⭐)과 구독 부탁드립니다.
