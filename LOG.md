# LOG

## Ver.0.0.138 — 2026-12-01
- Import the latest user-provided 171-pose calibration set into the game and sprite-calibrator built-in defaults. New storage namespace prevents older browser presets from overriding this attachment.
- Okita Soji: removed detached fragments from clash_vertical and launch; redrew clash_push and struggle within their established frame heights.
- Nakamura Hanjiro (Kirino Toshiaki): removed detached fragments from high_recover, mid_windup, jumpcut2, launch, getup1; redrew/repaired high_attack2, mid_thrust2, low_slash, down and the listed cropped action frames, preserving transparent backgrounds and established target frame heights.
- Katsura Kogoro: removed two stray disconnected fragments from hit; reviewed clash_push for crop/spill.
- Takasugi Shinsaku: repaired severe horizontal image spill across the high_attack frame; this asset is what the game resolves for the reported high_attack2 phase because there is no separate high_attack2 file.
- Updated sprite frame metrics, per-character manifests, cache keys, calibration JSON, and quality audit.
- Checks: inline JavaScript syntax, alpha transparency and frame decode checks, connected-component audit of reported frames, and visual contact-sheet review.
- Drive first: correction package, app files, calibration/audit data, manifests, and sprite assets saved under Drive “Ver.0.0.138 スプライト修正・校正”.
- GitHub: main updated in commit 16c4fe5d91f425846bcac9051eabf09da7137eea; GitHub Pages confirmed serving 幕末剣戟 0.0.138 at https://sunscrewdream-hue.github.io/bakumatsu-kengeki/?v=138&fresh=20261201-r138.

## Ver.0.0.139 — 2026-12-01
- Map selection now uses the project's Map.jpeg Japan map instead of the fighting-stage street background; the six location markers align with the printed regions. Optimized 1600x900 WebP asset.
- Fixed sprite-calibrator storage: old browser storage copied whole character baseline tables and overwrote newer built-in values. It now retains only explicitly saved character.pose overrides and merges them onto current 171-pose defaults.
- Removed historical-stature and global base-height normalization from calibrated sprites. The tool's per-pose pixel heights now drive game rendering directly; uncalibrated frames use the 210px Ryoma baseline.
- Checks: game/tool built-ins each retain 171 poses matching the calibration attachment; stale baseline storage no longer overrides pose values; inline JavaScript passes syntax validation; all 60 public asset references return HTTP 200; live map screen visibly loads the Japan map.
- Drive first: complete 336-file app/assets package and updated individual files saved under Drive “Ver.0.0.139 Map背景・サイズ校正修正”.
- GitHub: main updated in commit 8a9fd508995f6aaa9fefccdc266412bf1b9d98db; Pages confirmed serving 幕末剣戟 0.0.139 at https://sunscrewdream-hue.github.io/bakumatsu-kengeki/?v=139&fresh=verify2.

## Ver.0.0.140 — 2026-12-01
- Fixed battle-stage backdrop assignment: every location now uses the dedicated street fight stage, while its location-specific `start-*.webp` is used only by the 4-second location intro.
- Checks: all six location config entries use the fight stage asset; opening presentation retains its per-location image; inline JavaScript syntax checked; deployed asset smoke check planned.
- Drive first: complete 336-file app/assets package and release files saved under Drive “Ver.0.0.140 戦闘背景修正”.
- GitHub: main updated in commit 7162014500eb52a6b2f4170b4f886e810f8423cd; Pages verified at https://sunscrewdream-hue.github.io/bakumatsu-kengeki/?v=140&fresh=check-after-deploy. In the Nagasaki flow, the harbor illustration appeared for the location intro and the regular street stage appeared after the intro.

## Ver.0.0.141 — 2026-12-01
- Cleaned detached image fragments outside the two title mode-button images (討伐 / 対戦), including stray pixels below the frame. Updated PNG and WebP variants and cache keys.
- Checks: button asset alpha/edge review and game script syntax validation; browser click-state visual verification pending.
- Drive first: the complete Ver.0.0.141 package was saved under the project folder; main was then updated in the following button-scale correction commit.

## Ver.0.0.142 — 2026-12-02
- Fixed title mode-button selection: removed the 1.055x transform from hover/selected states; gold glow and brightness feedback remain without enlarging the button artwork.
- Checks: both 1P/2P selections retain the 84 × 137px button size with computed transform none; public Pages flow verified for both buttons entering the correct player-selection screen.
- Drive first: complete 336-entry package saved to “Ver.0.0.142 選択ボタン拡大修正” before the GitHub update.
- GitHub: index.html updated on main in commit 08c609cd89af16d9e9bec24ea2001cf144529fc4; Pages verified at https://sunscrewdream-hue.github.io/bakumatsu-kengeki/?v=142&fresh=20261202-nobuttonscale; both buttons retained their normal size and opened player selection.

## Ver.0.0.143 — 2026-12-02
- Restored the intended 1.055x hover/selected enlargement and gold glow on the title mode cards.
- Fixed the unintended brown rectangle during press: the global pressed-button background now excludes mode cards; mode-card pressed state keeps its transparent backing so the wood image remains visible.
- Checks: on public Pages, both 1P and 2P were inspected while :active; background-color remained transparent, each wood background image stayed loaded, and transform remained matrix(1.055), preserving the intended enlargement/glow without the brown overlay. Both enter the correct fighter-selection screen.
- Drive first: complete package and app files saved under “Ver.0.0.143 押下時の背景上書き修正” before GitHub.
- GitHub: index.html updated on main in commit 2f8563997dd6a1ca45797ac12c7245980c379e48; Pages verified at https://sunscrewdream-hue.github.io/bakumatsu-kengeki/?v=143&fresh=20261202-pressfix.

## Ver.0.0.144 — 2026-12-02
- Standardized title, fighter-select, and map prompts around the directional pad plus ○ confirm / × back.
- In the map screen, × returns one level to fighter selection; another × there returns to title. The explicit map title-return button remains available for pointer users.
- Checks: reviewed menu gamepad flow and labels; public interaction verification not requested.
- Drive first: complete package and app files saved under “Ver.0.0.144 十字キー・○×操作案内” before GitHub.
- GitHub: index.html updated on main in commit f0fdf0bf29b8698a83b61327ac7df9185080d252.

## Ver.0.0.145 — 2026-12-02
- Removed the explicit title-return buttons from fighter select and map.
- × now returns directly to title from both screens; on-screen prompts match.
- Drive first: changed index.html and LOG.md stored under 05_プログラム before GitHub; no ZIP generated.
- GitHub: index.html updated on main in commit b17083c4c85be4dc6fa17b1abed072538d457727.


## Ver.0.0.146 — BGM切替の復旧
- 原因：Ver.0.0.137で、Driveの素材フォルダに存在していた対戦BGM `bgm_final_stance_game.mp3` を「素材なし」と誤判定し、対戦開始時の参照をタイトル曲へ置換していた。さらにタイトル曲と同じパスを指定しても音源を切り替えないため、対戦中もタイトル曲が流れていた。
- Driveの正規素材 `04_素材/bgm/bgm_final_stance_game.mp3` をゲーム用に復元し、タイトル・対戦・勝利・敗北を個別の定数で管理。試合開始、勝敗確定、タイトル復帰、再戦、タブ復帰の経路を整理して一貫して切り替える。
- 曲の変更時は再生位置を先頭に戻し、音量・ミュート設定は維持する。不要な重複切替も除去。
- Driveの05_プログラム「Ver.0.0.146 BGM切替復旧」にindex.html、LOG.md、対戦BGMを保存してからGitHub mainへ反映。
- GitHub main: index.htmlと対戦BGMをcommit 604be7c5a7066ba3d9c9e85b6f80de1ebfbfb52aで反映。

## Ver.0.0.147 — マップ画面から人物選択へ戻る
- マップ画面でコントローラーの×、またはEscapeを押すと人物選択画面へ戻るよう変更。マップ上の操作案内も「×：人物選択へ戻る」に統一。人物選択画面の×／Escapeはタイトルへ戻る既存動作を維持。
- Driveの05_プログラムへindex.htmlとLOG.mdを先行保存してからGitHub mainへ反映する。ZIPは作成しない。
- GitHub main: index.html commit fdd6607821cbd982aef21b6ec6127322c7290256。
## Ver.0.0.148 — 勝利後の停止とマップ案内を修正
- マップ画面の×操作案内を「人物選択へ戻る」に統一。実際の×操作も人物選択画面へ戻り、人物選択画面の×はタイトルへ戻る。
- 勝敗決定後は、音声再生中も結果画面と選択肢を表示。音声が終わる前に○を押した場合は予約し、セリフ再生後に進行する。音声のendedイベント失敗や再生エラーでも進行が止まらないよう例外処理と最大9秒の安全解除を追加。
- 画面タイトルをVer.0.0.148へ更新。Driveの05_プログラムへ先行保存し、GitHub mainへ反映。ZIPは作成しない。
- Drive素材補足：Ver.0.0.148のゲーム使用スプライト一覧をDriveへ格納。桂小五郎の実行用WebP25枚と龍馬の走行・拳銃・起き上がり4枚をDrive内の現行版フォルダに整理。これらのゲーム実行素材は既にGitHubに存在し、今回は素材コード・画像のGitHub変更なし。


## Ver.0.0.149 — 龍馬メインスプライト更新
- Drive採用版22コマ（仰向けダウン）を2750×2550の透過WebPに変換。旧画像は保持し、ロード失敗時のフォールバックに使用。
- 5列6段・550×425セル。ダウン19、起き上がり24、専用突き25を新シートに対応。待機基準で共通等比縮尺、足元アンカーを設定。特殊素材（走行・防御歩行・鍔迫り合い・拳銃・起き上がり専用・下段斬り）は既存経路を保持。
- アンカー横位置は目視推定。実機プレイ・刀の連続性・当たり判定との一致は要確認。

## Ver.0.0.153 — 半次郎表示・対戦ロード修正
- 公開152のCanvas ellipse引数不足による描画中断を再現し修正。採用34コマ・縮尺・アンカー維持。
- 選択2人とステージを最大6並列ロード、decode完了待ち、4秒紹介、待機表示、タイムアウト・自動/手動再試行・人物選択復帰、キャッシュ再利用。
- 旧半次郎描画経路を除去。調整ツールも新アトラスへ。旧画像は公開動作確認後削除予定。
- 構文検査・Node VMで全7キャラ描画とロードの成功/失敗/再試行/キャンセルを検証済み。公開ブラウザ検査はこれから。
- Driveにindex.html、sprite-calibrator.html、LOGを先行保存。
