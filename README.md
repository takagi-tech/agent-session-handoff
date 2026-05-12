# agent-session-handoff

Claude Code や Codex CLI などのコーディングエージェント間で、作業状態を引き継ぐためのワークフローと CLI です。

各ツールの内部セッションファイルを書き換えるのではなく、`HANDOFF.md` を「現在の作業状態を共有するファイル」として扱います。

## なぜ作ったか

Claude Code と Codex CLI にはそれぞれセッションを再開する仕組みがありますが、別のツールへそのまま移すことは想定されていません。

別のエージェントへ切り替えるときは、現在の目的・進捗・決定事項・次の作業を `HANDOFF.md` に明示してから渡す方が、確認しやすく安全です。

主な利用場面：

- Codex CLI で作業していたが、Claude Code に引き継ぎたい
- Claude Code で作業していたが、Codex CLI に戻したい
- セッション制限が近いので、現在の状態を保存したい
- 別のエージェントに渡す前に、作業状態を整理したい

## 構成

```text
agent-session-handoff/
├─ src/
│  └─ agent_session_handoff/
│     ├─ cli.py
│     └─ templates/
│        └─ HANDOFF.md        # 状態ファイルの雛形
└─ skills/
   ├─ claude-code/SKILL.md    # Claude Code 向けスキル定義
   └─ codex/SKILL.md          # Codex CLI 向けスキル定義
```

## インストール

```sh
pipx install git+https://github.com/takagi-tech/agent-session-handoff.git
```

`pipx` が入っていない場合：

```sh
brew install pipx
```

## スキルの登録

Claude Code や Codex CLI のスキルとして登録することで、「引き継いでください」などの自然な言葉でエージェントが動いてくれます。

以下の内容をコピーして、各エージェントのスキル置き場に `SKILL.md` として保存してください。リポジトリの `skills/` ディレクトリにも同じファイルがあります。

### Claude Code 用

保存先: `~/.claude/skills/agent-session-handoff/SKILL.md`

```markdown
---
name: agent-session-handoff
description: Claude Code、Codex CLI、その他のコーディングエージェント間で作業を引き継ぐとき、HANDOFF.mdを更新するとき、再開用プロンプトを作るとき、現在のセッション状態をチェックポイント化するときに使う。
---

# Agent Session Handoff

## 依頼パターンと実行手順

### 「HANDOFF.md から再開して」「引き継ぎを受けて」「続きをやって」

1. `HANDOFF.md` を読む
2. `git status` で現在の作業ツリーを確認する
3. 「次にやること」から作業を再開する
4. ユーザーの変更を上書きしない

---

### 「状態を確認して」「HANDOFF.md の状態を見て」

\`\`\`sh
session-handoff status
\`\`\`

HANDOFF.md の有無と git の変更状況を表示する。

---

### 「HANDOFF.md を作って」「チェックポイントを作って」「現在の状態を保存して」

\`\`\`sh
session-handoff init     # HANDOFF.md がない場合のみ
\`\`\`

その後、以下の内容で HANDOFF.md を更新する。

- 現在の作業ツリーを確認する（git status）
- 目的・現在の状態・直近の変更・決定事項・次にやること・注意点を埋める

---

### 「HANDOFF.md を更新して」

HANDOFF.md がなければ先に `session-handoff init` を実行する。

その後、現在の作業ツリーを確認し（git status）、各項目を最新の状態に書き直す。

---

### 「Codex CLI に引き継ぎたい」「Codex に渡して」

1. HANDOFF.md を最新の状態に更新する
2. `session-handoff check` で安全確認する
3. ユーザーに「同じプロジェクトで Codex CLI を起動して『HANDOFF.md から再開して』と依頼してください」と伝える

\`\`\`sh
session-handoff check
\`\`\`

---

### 「Claude Code に引き継ぎたい」「別の Claude セッションに渡して」

1. HANDOFF.md を最新の状態に更新する
2. `session-handoff check` で安全確認する
3. ユーザーに「同じプロジェクトで Claude Code を起動して『HANDOFF.md から再開して』と依頼してください」と伝える

\`\`\`sh
session-handoff check
\`\`\`

---

### 「公開して大丈夫か確認して」「秘密情報が混じっていないか確認して」

\`\`\`sh
session-handoff check
\`\`\`

問題があればファイル名と検出パターンを報告し、該当箇所をユーザーに確認する。

---

## 共通ルール

- 秘密情報、APIキー、内部ホスト名、非公開の会話ログを HANDOFF.md に書かない
- HANDOFF.md と実際のファイル状態が食い違う場合は、ファイルシステムを優先する
- CLIが使えない場合は、同じ内容を手動で確認して進める
```

### Codex CLI 用

保存先: `~/.codex/skills/agent-session-handoff/SKILL.md`

```markdown
---
name: agent-session-handoff
description: Codex CLI、Claude Code、その他のコーディングエージェント間で作業を引き継ぐとき、HANDOFF.mdを更新するとき、再開用プロンプトを作るとき、現在のセッション状態をチェックポイント化するときに使う。
---

# Agent Session Handoff

## 依頼パターンと実行手順

### 「HANDOFF.md から再開して」「引き継ぎを受けて」「続きをやって」

1. `HANDOFF.md` を読む
2. `git status` で現在の作業ツリーを確認する
3. 「次にやること」から作業を再開する
4. ユーザーの変更を上書きしない

---

### 「状態を確認して」「HANDOFF.md の状態を見て」

\`\`\`sh
session-handoff status
\`\`\`

HANDOFF.md の有無と git の変更状況を表示する。

---

### 「HANDOFF.md を作って」「チェックポイントを作って」「現在の状態を保存して」

\`\`\`sh
session-handoff init     # HANDOFF.md がない場合のみ
\`\`\`

その後、以下の内容で HANDOFF.md を更新する。

- 現在の作業ツリーを確認する（git status）
- 目的・現在の状態・直近の変更・決定事項・次にやること・注意点を埋める

---

### 「HANDOFF.md を更新して」

HANDOFF.md がなければ先に `session-handoff init` を実行する。

その後、現在の作業ツリーを確認し（git status）、各項目を最新の状態に書き直す。

---

### 「Claude Code に引き継ぎたい」「Claude に渡して」

1. HANDOFF.md を最新の状態に更新する
2. `session-handoff check` で安全確認する
3. ユーザーに「同じプロジェクトで Claude Code を起動して『HANDOFF.md から再開して』と依頼してください」と伝える

\`\`\`sh
session-handoff check
\`\`\`

---

### 「Codex CLI に引き継ぎたい」「別の Codex セッションに渡して」

1. HANDOFF.md を最新の状態に更新する
2. `session-handoff check` で安全確認する
3. ユーザーに「同じプロジェクトで Codex CLI を起動して『HANDOFF.md から再開して』と依頼してください」と伝える

\`\`\`sh
session-handoff check
\`\`\`

---

### 「公開して大丈夫か確認して」「秘密情報が混じっていないか確認して」

\`\`\`sh
session-handoff check
\`\`\`

問題があればファイル名と検出パターンを報告し、該当箇所をユーザーに確認する。

---

## 共通ルール

- 秘密情報、APIキー、内部ホスト名、非公開の会話ログを HANDOFF.md に書かない
- HANDOFF.md と実際のファイル状態が食い違う場合は、ファイルシステムを優先する
- CLIが使えない場合は、同じ内容を手動で確認して進める
```

## 使い方

スキルを登録したエージェントに、自然な言葉で依頼するだけです。

```
「HANDOFF.md を作って」         → HANDOFF.md を作成・現在の状態を書き込む
「Codex に引き継いで」          → HANDOFF.md を更新・安全確認まで自動で行う
「HANDOFF.md から再開して」     → HANDOFF.md を読んで続きから作業を再開する
```

CLI はエージェントが内部で使うほか、手動での状態確認や安全チェックにも使えます。

```sh
session-handoff status    # HANDOFF.md の有無と git status を表示する
session-handoff check     # 秘密情報パターンの簡易スキャン
```

## 大まかな流れ

```
[Claude Code で作業中]
        ↓
「HANDOFF.md を作って」と依頼
→ HANDOFF.md が作成・現在の状態が書き込まれる
        ↓
「Codex に引き継いで」と依頼
→ HANDOFF.md を更新・安全確認まで自動で行う
        ↓
同じプロジェクトで Codex CLI を起動
「HANDOFF.md から再開して」と依頼
→ 続きから作業が再開される
```

## License

MIT
