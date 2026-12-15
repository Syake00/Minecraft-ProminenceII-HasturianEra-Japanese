# -*- coding: utf-8 -*-
# Keys whose English text was changed by the pack's own resource packs (Prominent-UI, Enhanced Boss Bars)
# while the mod's original ja_jp still had the old wording. Retranslated to match the pack.
MANUAL = {
 'puffish_skills': {
  'text.puffish_skills.skills': 'タレント',
  'text.puffish_skills.points_left': '残りタレントポイント: ',
  'tooltip.puffish_skills.current_level': '現在のタレントレベル: %s',
  'category.puffish_skills.skills': 'タレント',
  'key.puffish_skills.open': 'タレントツリーの開閉',
  'chat.puffish_skills.new_point': '§e新たなタレントポイントを獲得しました！ §6§l%s§r§6 を押してタレントツリーを開こう。',
  'gamerule.puffish_skills:announceNewPoints': 'タレントポイント獲得の通知',
  'command.puffish_skills.no_such_skill': '%sというIDのタレントはありません',
  'command.puffish_skills.skills.unlock.success.single': '%3$sの%2$sカテゴリでタレント %1$s をアンロックしました',
  'command.puffish_skills.skills.unlock.success.multiple': '%3$s人のプレイヤーの%2$sカテゴリでタレント %1$s をアンロックしました',
  'command.puffish_skills.skills.lock.success.single': '%3$sの%2$sカテゴリでタレント %1$s をロックしました',
  'command.puffish_skills.skills.lock.success.multiple': '%3$s人のプレイヤーの%2$sカテゴリでタレント %1$s をロックしました',
  'command.puffish_skills.skills.reset.success.single': '%2$sの%1$sカテゴリのタレントをすべてリセットしました',
  'command.puffish_skills.skills.reset.success.multiple': '%2$s人のプレイヤーの%1$sカテゴリのタレントをすべてリセットしました',
 },
 # Enhanced Boss Bars replaces these names with custom-font glyphs (the boss-bar artwork) or empties them;
 # Japanese must use the very same values, otherwise the vanilla ja_jp names would cover the artwork.
 'minecraft': {
  'event.minecraft.raid': '\ue903', 'entity.minecraft.wither': '\ue901', 'entity.minecraft.ender_dragon': '\ue902',
  'event.minecraft.raid.raiders_remaining': '', 'event.minecraft.raid.victory': '', 'event.minecraft.raid.defeat': '',
 },
}

# Simply Swords: the official ja_jp still carries names from older versions / wrong strings.
# Re-aligned with the current English and with the names used elsewhere in this translation.
_UNIQUE = {
 'fire': 'ブリムストーン', 'bramble': '野生の掌握', 'storm': '嵐', 'watcher': '瞬かぬ狩り', 'plague': '弔鐘',
 'emberire': '残り火の憤怒', 'volcanicfury': '炉の鎖', 'ferocity': '猛り', 'rend': '魂裂き', 'soul': '魂の融合',
 'steal': '魂の強奪', 'soulpyre': '魂の鎖', 'frostfall': '氷結の憤怒', 'moltenedge': '炉の心臓',
 'livyatan': 'リヴァイアサンの航跡', 'icewhisper': '永久凍土', 'arcanethyst': '秘術の猛攻', 'thunderbrand': 'サンダーブリッツ',
 'stormsedge': 'ストームブレイク', 'lichblade': '魂の苦悶 I', 'stormbringer': 'ショック・デフレクト', 'shadowmist': '影の舞踏',
 'harbinger': '深淵の軍旗', 'sunfire': '正義の軍旗', 'whisperwind': '致命の明滅', 'emberlash': 'くすぶり',
 'waxweaver': '蝋織り', 'hiveheart': 'ハイヴマインド', 'starsedge': '星辰の再演', 'wickpiercer': '明滅の憤怒',
}
_RUNIC = {
 'levitation': '浮遊', 'speed': '神速', 'slowness': '失速', 'freeze': '凍結', 'wildfire': '大火', 'zephyr': '旋風',
 'shielding': '庇護', 'stoneskin': '堅牢', 'trailblaze': '狂炎', 'weaken': '衰弱', 'unstable': '恣意',
 'activedefence': '先鋒', 'frostward': '涼域', 'momentum': '疾脚', 'imbued': '付与', 'pincushion': '針鼠',
 'ward': '自傷', 'immolation': '心中', 'unidentified': '????',
}
MANUAL['simplyswords'] = {
 'item.simplyswords.runic_tablet': 'ルーンの石板',
 'item.simplyswords.netherfused_gem': 'ネザー融合の宝石',
 'item.simplyswords.empty_runic_slot': '◇§7  ルーンソケット',
 'item.simplyswords.empty_nether_slot': '◇§7  ネザーソケット',
 'item.simplyswords.filled_runic_slot': '[ ルーン融合の宝石 ]',
 **{f'item.simplyswords.{k}sworditem.tooltip1': f'ユニーク効果：{v}' for k, v in _UNIQUE.items()},
 **{f'item.simplyswords.{k}sworditem.tooltip1': f'ルーンの力：{v}' for k, v in _RUNIC.items()},
}

# Keys used by mod code but defined in NO language file of the mod (not even en_us), so the game
# shows the raw key in every language. Found with tools/find_missing_keys.py. We ship both en_us and ja_jp.
UPSTREAM_MISSING = {
 'archon': {'attribute.name.generic.mana_regen_speed': ('Mana Regen Speed', 'マナ回復速度')},
 'more_rpg_classes': {'attribute.name.more_rpg_classes.tenacity': ('Tenacity', '状態異常耐性')},
 'testosterone': {'attribute.testosterone.step_height_addition': ('Step Height Bonus', '段差の高さ増加')},
 'estrogen': {'attribute.name.estrogen.show_boobs': ('Show Boobs', '胸の表示')},
}
