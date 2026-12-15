# Prominence™ II: Hasturian Era - 日本語化プロジェクト

CurseForge の Modpack **Prominence™ II: Hasturian Era**（Minecraft 1.20.1 / Fabric、2026年12月10日公開）を、
原作の文脈・雰囲気（ダークファンタジー／クトゥルフ風の伝承、キャラクターの口調、ジョーク）を保ったまま
日本語で遊べるようにするための翻訳ファイル一式です。

> 現状、v4.1.12にのみ対応しています。他のバージョンでも大半は機能しますが、クエストファイルは上書きするため
> バージョンが違うとクエスト内容が巻き戻る可能性があります。

## 内容

| パス | 内容 |
|---|---|
| `dist/ProminenceII-Japanese.zip` | 日本語化リソースパック（ビルド済み）。全MODの不足している `ja_jp` を補完 |
| `resourcepack/ProminenceII-Japanese/` | 上記リソースパックのソース（`assets/<modid>/lang/ja_jp.json`、`assets/<modid>/patchouli_books/<book>/ja_jp/`） |
| `overrides/config/ftbquests/` | 日本語化済みクエストブック（FTB Quests）。`config/config/ftbquests` も同内容 |
| `overrides/config/fancymenu/` | タイトル画面・ESCメニュー・ようこそ画面・ロード画面ヒント等の日本語化 |
| `overrides/config/starterkit/` | スターターキットの説明文 |
| `overrides/config/memorysettings.json` ほか | メモリ不足警告・バージョン不一致メッセージ |
| `tools/` | 抽出・ビルドに使ったスクリプト（再ビルド・更新用） |
| `docs/glossary.md` | 翻訳ガイドと用語集（訳語・文体・書式コードのルール） |

### 翻訳範囲
- **MOD の言語ファイル**：パックに含まれる 667 ファイル（MOD・リソースパック・データパック、jar 内同梱 MOD も含む）を解析し、
  既存の `ja_jp` に存在しないキー約 42,000 件を補完。
  - うち約 5,300 件は各 MOD の新しいバージョン（Modrinth / CurseForge）に含まれる公式日本語訳を流用（英文が一致するもののみ）。
  - 残りは用語集に基づいて新規翻訳。Prominent（パック専用MOD）の伝承・NPC台詞・アーティファクト武器・タレント等は特に口調と世界観を重視。
  - Chipped の装飾ブロック約 7,000 種は「素材名（装飾の種類）」形式で統一。
  - パック側リソースパックが英語を書き換えている箇所（スキル→タレント 等）は、書き換え後の英文に合わせて再翻訳。
- **手引き書（Patchouli）**：Zenith（年代記）、Modern Industrialization、Enchanted: Witchcraft、Ad Astra（Astrodux）、Archon（グリモワール）、
  AdventureZ、Mythic Mounts、Croptopia、BetterEnd の各ガイドブック本文（約2.9万語）を日本語化。Botania・Mine Cells の手引き書は言語キー方式のため言語ファイル側で対応。
- **クエスト**：全32章・約3,400行。英語／スペイン語併記のページは英語ページを日本語に置き換え（`&8日本語`）、スペイン語ページは残しています。
- **UI**：FancyMenu で作られたメニュー、ヒント（Did you know?）、キャラクター作成画面、チュートリアル武器選択など。

### 翻訳対象外
- 画像に描かれた英文字（クエストブックの見出し画像、ようこそ画面の画像など）
- 開発者向けの設定ファイルのコメント、クラッシュレポート用テキスト
- 固有のブランド名・MOD名（Applied Energistics 2, Create など）は英語のまま

## 導入方法

### 方法A：リソースパックだけ使う（MODの日本語化のみ）
1. [Release](https://github.com/Syake00/Minecraft-ProminenceII-HasturianEra-Japanese/releases)から`ProminenceII-Japanese.zip`をダウンロードしてください。
1. ダウンロードしたファイルをインスタンスの `resourcepacks` フォルダーに入れます。
2. ゲーム内の「設定 → リソースパック」で **ProminenceII-Japanese を一番上** に移動して有効化します。
3. 「設定 → 言語」で **日本語** を選びます。

### 方法B：完全日本語化（推奨）
1. [Release](https://github.com/Syake00/Minecraft-ProminenceII-HasturianEra-Japanese/releases)から`overrides.zip`をダウンロードしてください。
1. インスタンスフォルダー（`mods` フォルダーがある場所）を開きます。
2. `overrides/` の中身(config)を、インスタンスフォルダーに **上書きコピー** します。
   - `overrides/config/...` → インスタンスの `config/...`
   - リソースパックは上書き時点で読み込まれますが、Paxi（`config/paxi/resourcepacks/`）を使わない場合は方法Aと同様に `resourcepacks` に入れて有効化してください。
4. 「設定 → 言語」で **日本語** を選びます。

> ⚠ クエストファイルを上書きしても進行状況（クリア状況）はワールド側に保存されているため消えません。
> ただしマルチプレイの場合、クエスト翻訳は **サーバー側** の `config/ftbquests` を置き換える必要があります（クエストはサーバーから配信されるため）。
> リソースパックはクライアント側だけで機能します。

## 主な用語

| English | 日本語 |
|---|---|
| Flameborn | フレイムボーン |
| S'kellak, Creator of All Things | スケラク、万物の創造主 |
| Hastur / Hasturian Era | ハスター / ハスター時代 |
| The Void / Void's Invasion | 虚無 / 虚無の侵攻 |
| Eternal Beings / Eternal Challenge | 永遠なる存在 / 永遠の試練 |
| Primordial Forge | 原初の炉 |
| Unholy Hourglass | 不浄の砂時計 |
| Kingdom of Vaaz | ヴァーズ王国 |
| Cinders | シンダー |
| Talent / Artifact | タレント / アーティファクト |
| Common / Uncommon / Rare / Epic / Legendary / Mythic / Unique | コモン / アンコモン / レア / エピック / レジェンダリー / ミシック / ユニーク |
| Rarity / Reforge / Affix / Socket | レアリティ / リフォージ / アフィックス / ソケット |
| Critical / Haste / Buff / Debuff / Stack | クリティカル / ヘイスト / バフ / デバフ / スタック |

ゲームで一般的に使われる用語はカタカナで統一しています（詳細は `docs/glossary.md`）。

## 再ビルド（開発者向け）
`tools/` のスクリプトで再生成できます（作業データの準備が必要）。

```bash
python3 tools/build.py <作業ディレクトリ> .
```

```bash
python3 tools/apply_config.py <元のoverrides> overrides
```

## ライセンス・クレジット
- 原作 Modpack：Prominence™ II: Hasturian Era（ElocinDev ほか）。各 MOD の権利は各作者に帰属します。
- 流用した公式日本語訳は各 MOD の翻訳者に帰属します。
- 本リポジトリは非公式の日本語化ファンプロジェクトです。
