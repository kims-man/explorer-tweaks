# 탐색기 설정 (explorer_tweaks)

Windows 탐색기에 날짜 기능을 더하는 작은 AutoHotkey v2 프로그램입니다. 64비트 Windows용이며, 인터넷에 접속하지 않습니다.

| 조작 | 동작 |
|---|---|
| Win+E | 바탕화면을 이름순으로 열기 |
| Win+W | 바탕화면을 최근 수정순으로 열기 |
| 같은 폴더에서 Ctrl+C → Ctrl+V | `문서 - 복사본` 대신 `260915-문서` |
| Ctrl+Shift+N | 새 폴더 이름 앞에 날짜 넣기 |
| 바탕화면 → 보관 폴더로 이동 | `보고서 1015 초안` → `1015 보고서 초안` |

트레이 아이콘을 오른쪽 클릭하면 날짜 형식과 보관 폴더를 고를 수 있습니다. **보관 폴더를 정하지 않으면 마지막 기능은 꺼져 있습니다.** 설정은 프로그램 옆 `explorer_tweaks_config.ini`에 저장됩니다.

## 빌드

AutoHotkey v2를 설치하고 `py build.py`를 실행하면 `dist/explorer_tweaks.exe`가 만들어집니다.

## 라이선스

이 저장소의 스크립트는 MIT입니다. exe에는 AutoHotkey v2 실행기(GPL v2, `AutoHotkey-license.txt`)가 들어 있으며, 그 소스는 https://github.com/AutoHotkey/AutoHotkey 에 있습니다.
