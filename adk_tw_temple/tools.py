import random
from typing import Dict, List, Optional

# Sample data: A few famous Guan Yin Fortune Stick (觀音靈籤) examples
# In a real app, this would be a full database or API.
FORTUNE_STICKS: Dict[int, Dict[str, str]] = {
    1: {
        "title": "上上籤 (The Best)",
        "poem": "開天闢地作良緣，吉日良時萬物全；若得此籤非小可，人行中正帝王宣。",
        "explanation": "This is a sign of great fortune and new beginnings. Whatever you plan will succeed if you act with integrity.",
        "category": "Career/General"
    },
    8: {
        "title": "上上籤 (Excellent)",
        "poem": "茂林松柏正興旺，雨雪風霜總莫傷；異日忽然成大用，功名成就棟樑材。",
        "explanation": "Resilience in tough times leads to great success later. Like a pine tree in snow, you will endure and thrive.",
        "category": "Study/Career"
    },
    32: {
        "title": "中平籤 (Average/Safe)",
        "poem": "前程杳杳定無疑，石中藏玉有誰知；一朝良匠分明剖，始覺其中碧玉奇。",
        "explanation": "Your potential is hidden like jade in a stone. Wait for the right opportunity or person to reveal your worth.",
        "category": "Talent/Career"
    },
    45: {
        "title": "上上籤 (Excellent)",
        "poem": "溫柔自古勝剛強，積善之門大吉昌；若是有人問我事，遇虎遇龍大吉昌。",
        "explanation": "Gentleness overcomes strength. Good deeds bring prosperity. Look for signs related to Tiger or Dragon years/months/people.",
        "category": "Relationships/General"
    },
    76: {
        "title": "下下籤 (Difficult)",
        "poem": "魚龍混雜意和同，耐守寒潭未濟中；不覺一朝頭角聳，禹門一跳到天宮。",
        "explanation": "Currently mixed with commoners, but wait patiently. Your time to leap the Dragon Gate will come unexpectedly.",
        "category": "Patience/Timing"
    }
}

FAMOUS_TEMPLES: Dict[str, List[str]] = {
    "Taipei": ["Longshan Temple (龍山寺)", "Xingtian Temple (行天宮)", "Baoan Temple (大龍峒保安宮)"],
    "New Taipei": ["Hongludi Nanshan Fude Temple (烘爐地南山福德宮)", "Zhulin Mountain Guanyin Temple (竹林山觀音寺)"],
    "Taichung": ["Dajia Jenn Lann Temple (大甲鎮瀾宮)", "Le Cheng Temple (樂成宮)"],
    "Tainan": ["Nankunshen Daitian Temple (南鯤鯓代天府)", "Grand Mazu Temple (大天后宮)"],
    "Kaohsi": ["Sanfeng Temple (三鳳宮)", "Guandi Temple (關帝廟)"]
}

def draw_fortune_stick() -> Dict[str, str]:
    """
    Simulates drawing a fortune stick (Kau Chim) from a Taiwanese temple.
    Returns a random stick with its poem and basic explanation.
    """
    stick_id = random.choice(list(FORTUNE_STICKS.keys()))
    result = FORTUNE_STICKS[stick_id]
    return {
        "stick_number": str(stick_id),
        "title": result["title"],
        "poem": result["poem"],
        "explanation": result["explanation"]
    }

def find_temples(city: str) -> List[str]:
    """
    Finds famous temples in a specific city in Taiwan.
    Supported cities: Taipei, New Taipei, Taichung, Tainan, Kaohsi.
    """
    # Normalize input slightly for better matching
    city_key = next((k for k in FAMOUS_TEMPLES.keys() if k.lower() in city.lower()), None)
    
    if city_key:
        return FAMOUS_TEMPLES[city_key]
    else:
        return ["Sorry, I don't have temple data for that city yet. Try major cities like Taipei, Taichung, or Tainan."]
