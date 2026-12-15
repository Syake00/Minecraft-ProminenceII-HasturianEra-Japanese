# Prominence II: Hasturian Era 日本語化 — 翻訳ガイド & 用語集

## 1. 絶対ルール（書式）
- 書式コードはそのまま保持し、対応する語句に付け直す：`§a` `§l` `§r` `&6` `&7&o` など（§/& + 0-9a-fk-or）。
- プレースホルダーは数・種類・順序の意味を保持：`%s` `%d` `%1$s` `%2$s` `%%` `{0}` `{duration}` `{damage}` など `{...}` 内は翻訳しない。語順上必要なら `%s` を `%1$s` `%2$s` に置き換えて並べ替えてよい（ただし元が `%s` 複数のときのみ、全てを番号付きに統一）。
- 改行 `\n`（JSON上の改行文字）や `%n%` の数を保持。Patchouli マクロ `$(...)`、`<...>` タグ、`[...]` リンク記法、`{@pagebreak}`、`{image:...}` は変更しない。
- JSONテキストコンポーネント（例 `[ "text", { "text": "...", "clickEvent": {...} } ]`）は構造・キー・clickEvent値を一切変えず、表示テキスト（"text" の値や先頭文字列）だけ翻訳する。
- キー名・ID・コマンド（/xxx）・キー操作名（R Key → Rキー 程度はOK）・URL・数値は変更しない。
- スペイン語・ポルトガル語の文はそのまま残す（翻訳対象外）。`&8English` というラベルは `&8日本語` にする。
- 英語のままが自然なもの（MOD名・ブランド名：Applied Energistics 2, Create, Tech Reborn, Botania, FTB Quests, EMI, JEI, Sodium, Iris, Xaero 等、略語 DPS/AoE/HP/XP/FPS/GUI/RF/EU）は英語のままで良い。

## 2. 文体
- UIラベル・ボタン・設定名：簡潔な体言止め（「〜を有効化」「〜の表示」）。句点不要。
- 説明文・ツールチップ：です・ます調を避け、ゲームUIらしい常体〜体言止め（「〜する。」「〜を得る。」）。ただしシステムからプレイヤーへの案内・チュートリアル・クエスト説明は「〜しよう」「〜してください」でもよい（同一テキスト内で統一）。
- 句読点は全角「、」「。」「！」「？」、括弧は「（）」「」。英数字は半角。日本語の語間にスペースを入れない。
- アイテム名はバニラ流儀（「鉄のリング」「ネザライトの剣」）。既存MODの既訳があればそれに合わせる → `ref_pairs.tsv`（英語\t日本語）を `grep -P "^英語名\t" ref_pairs.tsv` で検索して既存訳を優先。
- 台詞（dialogue）：キャラクターの口調を保つ。神格（スケラク）は威厳ある古風な口調（「〜である」「〜せよ」「汝」「よく来た、フレイムボーンよ」）。ドワーフは豪快・ぶっきらぼう（「〜だ」「〜じゃねえ」「ワシ」）。不気味な存在（ハスター、虚無、????）は不穏で詩的に。
- 古語英語（thou, hath, thy, shalt）の伝承文は文語調（「〜せし」「〜なり」「汝」「〜たもう」）で荘厳に。
- ジョーク・ミーム（"I am Speed", "Smurfing", "Don't forget the fly swatter"）は日本語のゲーマーに伝わる軽妙な訳に（例：「俺はスピードだ」「スマーフィング（ちびっこ化）」「ハエたたきを忘れずに」）。

## 3. 固有名詞・用語（必ずこの訳を使う）
| English | 日本語 |
|---|---|
| Prominence (event / pack) | プロミネンス（パック名タイトル "Prominence II: Hasturian Era" は英語のままでも可） |
| Hasturian Era | ハスター時代 |
| Hastur | ハスター |
| Flameborn | フレイムボーン |
| S'kellak | スケラク |
| Creator of All Things | 万物の創造主 |
| Eternal Being(s) | 永遠なる存在 |
| Eternal Force(s) | 永遠の力 |
| Eternal Challenge | 永遠の試練 |
| Primordial (being) | 原初の存在 |
| Primordial Forge | 原初の炉 |
| Primordial Abyss | 原初の深淵 |
| Primordial Essence | 原初のエッセンス |
| Void | 虚無 |
| Void's Invasion | 虚無の侵攻 |
| Void-Touched | 虚無に触れし |
| Unholy (Prominent lore) | 不浄 |
| Unholy Hourglass | 不浄の砂時計 |
| Unholy Prison | 不浄の牢獄 |
| Vaaz / Kingdom of Vaaz | ヴァーズ / ヴァーズ王国 |
| Vaazkar | ヴァーズカル |
| Dwarf / Dwarves | ドワーフ |
| Serkonid | セルコニド |
| Cinders (currency) | シンダー |
| Cinderstone / Cinderstone Trophy | シンダーストーン / シンダーストーンのトロフィー |
| Aberration(s) | 異形 |
| Cultist(s) | 教団員 |
| Zealot | 狂信者 |
| The Faceless One / Faceless | 顔なき者 / 顔なき |
| Timekeep / The Timekeep | 時の城塞 |
| Artifact (weapon) | アーティファクト |
| Mythic (challenge level) | ミシック |
| Affix(es) | アフィックス |
| Challenge | チャレンジ |
| Talent / Talent Tree / Fate Talent | タレント / タレントツリー / 運命のタレント |
| Illusion of the X (transmog item) | Xの幻影 |
| Transmog / Transmogrification | トランスモグ |
| Tier I/II/III/IV | ティアI/II/III/IV |
| Recommended Level | 推奨レベル |
| Spell / Spell Power / Spell Book | 呪文 / 呪文威力 / 呪文書 |
| Arcane / Fire / Frost / Holy / Lightning / Soul / Healing (magic school) | 秘術 / 炎 / 氷 / 神聖 / 雷 / 魂 / 回復 |
| Magic Resistance | 魔法耐性 |
| Cooldown | クールダウン |
| Rune | ルーン |
| Questbook | クエストブック |
| Wizard / Paladin / Priest / Rogue / Warrior / Archer / Bard / Death Knight / Battlemage / Forcemaster / Berserker / Spellblade | ウィザード / パラディン / プリースト / ローグ / ウォリアー / アーチャー / バード / デスナイト / バトルメイジ / フォースマスター / バーサーカー / スペルブレード |
| Gauntlet (Nether boss) | ガントレット |
| Obsidilith | オブシディリス |
| Night Lich | ナイトリッチ |
| Lich King | リッチキング |
| Conjunctivius | コンジャンクティヴィウス |
| Jean (Ender Dragon name) | ジャン |
| Frostmourne | フロストモーン |
| Fyr'alath | フィララス |
| Ekavar | エカヴァル |
| Orion | オリオン |
| Apophis | アポフィス |
| Supernova | スーパーノヴァ |
| Thunderwrath | サンダーラス |
| Gh'aj | グハージ |
| A'zhar | アズハル |
| Ash'edar | アシェダル |
| Ama'gul | アマグル |
| Skillet | スキレット |
| Fury of a Thousand Fists | 千拳の怒り |
| Mirgaff | ミルガフ |
| Bromo | ブロモ |
| Gu'mas | グマス |
| Etyr | エティル |
| Radin | ラディン |
| Firel | ファイレル |
| Icewhisper | アイスウィスパー |
| Overworld / Nether / End | オーバーワールド / ネザー / エンド |
| Ender Dragon / Wither (mob) | エンダードラゴン / ウィザー |

上記にない固有名詞は、カタカナ音訳（地名・人名）または意味訳（称号・技名）で自然に。同じチャンク内では一貫させること。

## 4. カタカナで統一するゲーム用語（追加ルール・最優先）
ゲームで一般的に使われる用語はカタカナにする：
Common→コモン / Uncommon→アンコモン / Rare→レア / Epic→エピック / Legendary→レジェンダリー / Mythic→ミシック / Unique→ユニーク / Rarity→レアリティ / Reforge・Reforging→リフォージ / Affix→アフィックス / Socket→ソケット / Buff→バフ / Debuff→デバフ / Stack→スタック / Critical (Strike/Chance/Damage)→クリティカル（会心は使わない）/ Tier→ティア / Talent→タレント / Cooldown→クールダウン / Haste→ヘイスト。
※「Mythic」は以前の「神話級」を廃止し「ミシック」に統一。

## 5. カスタムフォントのアイコン文字（絶対厳守）
英文中の「凌 籠 弄 縷 陋 勒 聾 牢 鹿 雷 賂 壟 綾 論 肋 凜 稜 菱 磊 怒 陵」などの漢字、ꦘ ꦙ ꬁ などの記号、私用領域の文字（-）は、独自フォントでアイコンとして描画される特殊な文字（CJK互換漢字 U+F900台など）である。見た目が同じでも普通の漢字とは別の文字コードなので、**翻訳では絶対に打ち直さず、英文から1文字ずつコピーして同じ位置に残すこと**。また訳文の通常の語にこれらの漢字を使わないこと。
