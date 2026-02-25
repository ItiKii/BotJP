# dicionarios.py
"""
Módulo com todos os dicionários de japonês
"""

# ==========================
# HIRAGANA BÁSICO
# ==========================
HIRAGANA_BASIC = {
    "あ": "a", "い": "i", "う": "u", "え": "e", "お": "o",
    "か": "ka", "き": "ki", "く": "ku", "け": "ke", "こ": "ko",
    "さ": "sa", "し": "shi", "す": "su", "せ": "se", "そ": "so",
    "た": "ta", "ち": "chi", "つ": "tsu", "て": "te", "と": "to",
    "な": "na", "に": "ni", "ぬ": "nu", "ね": "ne", "の": "no",
    "は": "ha", "ひ": "hi", "ふ": "fu", "へ": "he", "ほ": "ho",
    "ま": "ma", "み": "mi", "む": "mu", "め": "me", "も": "mo",
    "や": "ya", "ゆ": "yu", "よ": "yo",
    "ら": "ra", "り": "ri", "る": "ru", "れ": "re", "ろ": "ro",
    "わ": "wa", "を": "wo", "ん": "n"
}

# ==========================
# HIRAGANA DAKUTEN
# ==========================
HIRAGANA_DAKUTEN = {
    "が": "ga", "ぎ": "gi", "ぐ": "gu", "げ": "ge", "ご": "go",
    "ざ": "za", "じ": "ji", "ず": "zu", "ぜ": "ze", "ぞ": "zo",
    "だ": "da", "ぢ": "ji", "づ": "zu", "で": "de", "ど": "do",
    "ば": "ba", "び": "bi", "ぶ": "bu", "べ": "be", "ぼ": "bo",
    "ぱ": "pa", "ぴ": "pi", "ぷ": "pu", "ぺ": "pe", "ぽ": "po"
}

# ==========================
# HIRAGANA COMBINADO
# ==========================
HIRAGANA_COMBINED = {
    "きゃ": "kya", "きゅ": "kyu", "きょ": "kyo",
    "しゃ": "sha", "しゅ": "shu", "しょ": "sho",
    "ちゃ": "cha", "ちゅ": "chu", "ちょ": "cho",
    "にゃ": "nya", "にゅ": "nyu", "にょ": "nyo",
    "ひゃ": "hya", "ひゅ": "hyu", "ひょ": "hyo",
    "みゃ": "mya", "みゅ": "myu", "みょ": "myo",
    "りゃ": "rya", "りゅ": "ryu", "りょ": "ryo",
    "ぎゃ": "gya", "ぎゅ": "gyu", "ぎょ": "gyo",
    "じゃ": "ja", "じゅ": "ju", "じょ": "jo",
    "びゃ": "bya", "びゅ": "byu", "びょ": "byo",
    "ぴゃ": "pya", "ぴゅ": "pyu", "ぴょ": "pyo"
}

# ==========================
# KATAKANA BÁSICO
# ==========================
KATAKANA_BASIC = {
    "ア": "a", "イ": "i", "ウ": "u", "エ": "e", "オ": "o",
    "カ": "ka", "キ": "ki", "ク": "ku", "ケ": "ke", "コ": "ko",
    "サ": "sa", "シ": "shi", "ス": "su", "セ": "se", "ソ": "so",
    "タ": "ta", "チ": "chi", "ツ": "tsu", "テ": "te", "ト": "to",
    "ナ": "na", "ニ": "ni", "ヌ": "nu", "ネ": "ne", "ノ": "no",
    "ハ": "ha", "ヒ": "hi", "フ": "fu", "ヘ": "he", "ホ": "ho",
    "マ": "ma", "ミ": "mi", "ム": "mu", "メ": "me", "モ": "mo",
    "ヤ": "ya", "ユ": "yu", "ヨ": "yo",
    "ラ": "ra", "リ": "ri", "ル": "ru", "レ": "re", "ロ": "ro",
    "ワ": "wa", "ヲ": "wo", "ン": "n"
}

# ==========================
# KATAKANA DAKUTEN
# ==========================
KATAKANA_DAKUTEN = {
    "ガ": "ga", "ギ": "gi", "グ": "gu", "ゲ": "ge", "ゴ": "go",
    "ザ": "za", "ジ": "ji", "ズ": "zu", "ゼ": "ze", "ゾ": "zo",
    "ダ": "da", "ヂ": "ji", "ヅ": "zu", "デ": "de", "ド": "do",
    "バ": "ba", "ビ": "bi", "ブ": "bu", "ベ": "be", "ボ": "bo",
    "パ": "pa", "ピ": "pi", "プ": "pu", "ペ": "pe", "ポ": "po"
}

# ==========================
# KATAKANA COMBINADO
# ==========================
KATAKANA_COMBINED = {
    "キャ": "kya", "キュ": "kyu", "キョ": "kyo",
    "シャ": "sha", "シュ": "shu", "ショ": "sho",
    "チャ": "cha", "チュ": "chu", "チョ": "cho",
    "ニャ": "nya", "ニュ": "nyu", "ニョ": "nyo",
    "ヒャ": "hya", "ヒュ": "hyu", "ヒョ": "hyo",
    "ミャ": "mya", "ミュ": "myu", "ミョ": "myo",
    "リャ": "rya", "リュ": "ryu", "リョ": "ryo",
    "ギャ": "gya", "ギュ": "gyu", "ギョ": "gyo",
    "ジャ": "ja", "ジュ": "ju", "ジョ": "jo",
    "ビャ": "bya", "ビュ": "byu", "ビョ": "byo",
    "ピャ": "pya", "ピュ": "pyu", "ピョ": "pyo"
}

# ==========================
# DICIONÁRIO DE KANA (TODOS)
# ==========================
KANA_DICT = {
    "hiragana_basic": HIRAGANA_BASIC,
    "hiragana_dakuten": HIRAGANA_DAKUTEN,
    "hiragana_combined": HIRAGANA_COMBINED,
    "katakana_basic": KATAKANA_BASIC,
    "katakana_dakuten": KATAKANA_DAKUTEN,
    "katakana_combined": KATAKANA_COMBINED,
    "hiragana_all": {**HIRAGANA_BASIC, **HIRAGANA_DAKUTEN, **HIRAGANA_COMBINED},
    "katakana_all": {**KATAKANA_BASIC, **KATAKANA_DAKUTEN, **KATAKANA_COMBINED}
}

# ==========================
# DICIONÁRIO DE VOCABULÁRIO EXPANDIDO
# ==========================
DICIONARIO_DICT = {
    # Números 1-10 com KANJI (agora a chave é o kanji, e português está dentro do dicionário)
    "numeros_1_10": {
        "一": {"portugues": "1", "hiragana": "いち", "katakana": "イチ", "romaji": "ichi"},
        "二": {"portugues": "2", "hiragana": "に", "katakana": "ニ", "romaji": "ni"},
        "三": {"portugues": "3", "hiragana": "さん", "katakana": "サン", "romaji": "san"},
        "四": {"portugues": "4", "hiragana": "よん / し", "katakana": "ヨン / シ", "romaji": "yon / shi"},
        "五": {"portugues": "5", "hiragana": "ご", "katakana": "ゴ", "romaji": "go"},
        "六": {"portugues": "6", "hiragana": "ろく", "katakana": "ロク", "romaji": "roku"},
        "七": {"portugues": "7", "hiragana": "なな / しち", "katakana": "ナナ / シチ", "romaji": "nana / shichi"},
        "八": {"portugues": "8", "hiragana": "はち", "katakana": "ハチ", "romaji": "hachi"},
        "九": {"portugues": "9", "hiragana": "きゅう", "katakana": "キュウ", "romaji": "kyuu"},
        "十": {"portugues": "10", "hiragana": "じゅう", "katakana": "ジュウ", "romaji": "juu"}
    },
    
    # Números 11-99 (expandido)
    "numeros_11_99": {
        "十一": {"portugues": "11", "hiragana": "じゅういち", "katakana": "ジュウイチ", "romaji": "juuichi"},
        "十二": {"portugues": "12", "hiragana": "じゅうに", "katakana": "ジュウニ", "romaji": "juuni"},
        "十三": {"portugues": "13", "hiragana": "じゅうさん", "katakana": "ジュウサン", "romaji": "juusan"},
        "十四": {"portugues": "14", "hiragana": "じゅうよん", "katakana": "ジュウヨン", "romaji": "juuyon"},
        "十五": {"portugues": "15", "hiragana": "じゅうご", "katakana": "ジュウゴ", "romaji": "juugo"},
        "十六": {"portugues": "16", "hiragana": "じゅうろく", "katakana": "ジュウロク", "romaji": "juuroku"},
        "十七": {"portugues": "17", "hiragana": "じゅうなな", "katakana": "ジュウナナ", "romaji": "juunana"},
        "十八": {"portugues": "18", "hiragana": "じゅうはち", "katakana": "ジュウハチ", "romaji": "juuhachi"},
        "十九": {"portugues": "19", "hiragana": "じゅうきゅう", "katakana": "ジュウキュウ", "romaji": "juukyuu"},
        "二十": {"portugues": "20", "hiragana": "にじゅう", "katakana": "ニジュウ", "romaji": "nijuu"},
        "三十": {"portugues": "30", "hiragana": "さんじゅう", "katakana": "サンジュウ", "romaji": "sanjuu"},
        "四十": {"portugues": "40", "hiragana": "よんじゅう", "katakana": "ヨンジュウ", "romaji": "yonjuu"},
        "五十": {"portugues": "50", "hiragana": "ごじゅう", "katakana": "ゴジュウ", "romaji": "gojuu"},
        "六十": {"portugues": "60", "hiragana": "ろくじゅう", "katakana": "ロクジュウ", "romaji": "rokujuu"},
        "七十": {"portugues": "70", "hiragana": "ななじゅう", "katakana": "ナナジュウ", "romaji": "nanajuu"},
        "八十": {"portugues": "80", "hiragana": "はちじゅう", "katakana": "ハチジュウ", "romaji": "hachijuu"},
        "九十": {"portugues": "90", "hiragana": "きゅうじゅう", "katakana": "キュウジュウ", "romaji": "kyuujuu"},
        "百": {"portugues": "100", "hiragana": "ひゃく", "katakana": "ヒャク", "romaji": "hyaku"}
    },
    
    # Cores (expandido)
    "cores": {
        "vermelho": {"hiragana": "あか", "katakana": "アカ", "romaji": "aka"},
        "azul": {"hiragana": "あお", "katakana": "アオ", "romaji": "ao"},
        "verde": {"hiragana": "みどり", "katakana": "ミドリ", "romaji": "midori"},
        "amarelo": {"hiragana": "きいろ", "katakana": "キイロ", "romaji": "kiiro"},
        "preto": {"hiragana": "くろ", "katakana": "クロ", "romaji": "kuro"},
        "branco": {"hiragana": "しろ", "katakana": "シロ", "romaji": "shiro"},
        "rosa": {"hiragana": "ぴんく", "katakana": "ピンク", "romaji": "pinku"},
        "roxo": {"hiragana": "むらさき", "katakana": "ムラサキ", "romaji": "murasaki"},
        "laranja": {"hiragana": "おれんじ", "katakana": "オレンジ", "romaji": "orenji"},
        "marrom": {"hiragana": "ちゃいろ", "katakana": "チャイロ", "romaji": "chairo"},
        "cinza": {"hiragana": "はいいろ", "katakana": "ハイイロ", "romaji": "haiiro"},
        "dourado": {"hiragana": "きんいろ", "katakana": "キンイロ", "romaji": "kiniro"},
        "prateado": {"hiragana": "ぎんいろ", "katakana": "ギンイロ", "romaji": "giniro"},
        "bege": {"hiragana": "ベージュ", "katakana": "ベージュ", "romaji": "beiju"},
        "turquesa": {"hiragana": "ターコイズ", "katakana": "ターコイズ", "romaji": "taakoizu"}
    },
    
    # Palavras Básicas (expandido)
    "palavras_basicas": {
        "olá": {"hiragana": "こんにちは", "katakana": "コンニチハ", "romaji": "konnichiwa"},
        "obrigado": {"hiragana": "ありがとう", "katakana": "アリガトウ", "romaji": "arigatou"},
        "sim": {"hiragana": "はい", "katakana": "ハイ", "romaji": "hai"},
        "não": {"hiragana": "いいえ", "katakana": "イイエ", "romaji": "iie"},
        "desculpe": {"hiragana": "ごめんなさい", "katakana": "ゴメンナサイ", "romaji": "gomennasai"},
        "tchau": {"hiragana": "さようなら", "katakana": "サヨウナラ", "romaji": "sayounara"},
        "água": {"hiragana": "みず", "katakana": "ミズ", "romaji": "mizu"},
        "comida": {"hiragana": "たべもの", "katakana": "タベモノ", "romaji": "tabemono"},
        "casa": {"hiragana": "いえ", "katakana": "イエ", "romaji": "ie"},
        "escola": {"hiragana": "がっこう", "katakana": "ガッコウ", "romaji": "gakkou"},
        "carro": {"hiragana": "くるま", "katakana": "クルマ", "romaji": "kuruma"},
        "trem": {"hiragana": "でんしゃ", "katakana": "デンシャ", "romaji": "densha"},
        "avião": {"hiragana": "ひこうき", "katakana": "ヒコウキ", "romaji": "hikouki"},
        "livro": {"hiragana": "ほん", "katakana": "ホン", "romaji": "hon"},
        "caneta": {"hiragana": "ぺん", "katakana": "ペン", "romaji": "pen"},
        "mesa": {"hiragana": "つくえ", "katakana": "ツクエ", "romaji": "tsukue"},
        "cadeira": {"hiragana": "いす", "katakana": "イス", "romaji": "isu"},
        "janela": {"hiragana": "まど", "katakana": "マド", "romaji": "mado"},
        "porta": {"hiragana": "とびら", "katakana": "トビラ", "romaji": "tobira"},
        "televisão": {"hiragana": "テレビ", "katakana": "テレビ", "romaji": "terebi"},
        "computador": {"hiragana": "コンピューター", "katakana": "コンピューター", "romaji": "konpyuutaa"},
        "celular": {"hiragana": "けいたい", "katakana": "ケイタイ", "romaji": "keitai"},
        "relógio": {"hiragana": "とけい", "katakana": "トケイ", "romaji": "tokei"},
        "dinheiro": {"hiragana": "おかね", "katakana": "オカネ", "romaji": "okane"}
    },
    
    # Saudações (expandido)
    "saudacoes": {
        "bom dia": {"hiragana": "おはよう", "katakana": "オハヨウ", "romaji": "ohayou"},
        "boa tarde": {"hiragana": "こんにちは", "katakana": "コンニチハ", "romaji": "konnichiwa"},
        "boa noite": {"hiragana": "こんばんは", "katakana": "コンバンハ", "romaji": "konbanwa"},
        "até amanhã": {"hiragana": "またあした", "katakana": "マタアシタ", "romaji": "mata ashita"},
        "bem vindo": {"hiragana": "いらっしゃいませ", "katakana": "イラッシャイマセ", "romaji": "irasshaimase"},
        "parabéns": {"hiragana": "おめでとう", "katakana": "オメデトウ", "romaji": "omedetou"},
        "como vai": {"hiragana": "おげんきですか", "katakana": "オゲンキデスカ", "romaji": "ogenki desu ka"},
        "prazer em conhecer": {"hiragana": "はじめまして", "katakana": "ハジメマシテ", "romaji": "hajimemashite"},
        "saúde": {"hiragana": "かんぱい", "katakana": "カンパイ", "romaji": "kanpai"},
        "obrigado pela refeição": {"hiragana": "ごちそうさまでした", "katakana": "ゴチソウサマデシタ", "romaji": "gochisousama deshita"},
        "bom apetite": {"hiragana": "いただきます", "katakana": "イタダキマス", "romaji": "itadakimasu"},
        "desculpe incomodar": {"hiragana": "すみません", "katakana": "スミマセン", "romaji": "sumimasen"}
    },
    
    # Família (expandido)
    "familia": {
        "mãe": {"hiragana": "はは", "katakana": "ハハ", "romaji": "haha"},
        "pai": {"hiragana": "ちち", "katakana": "チチ", "romaji": "chichi"},
        "irmão": {"hiragana": "あに", "katakana": "アニ", "romaji": "ani"},
        "irmã": {"hiragana": "あね", "katakana": "アネ", "romaji": "ane"},
        "irmão mais novo": {"hiragana": "おとうと", "katakana": "オトウト", "romaji": "otouto"},
        "irmã mais nova": {"hiragana": "いもうと", "katakana": "イモウト", "romaji": "imouto"},
        "avô": {"hiragana": "おじいさん", "katakana": "オジイサン", "romaji": "ojiisan"},
        "avó": {"hiragana": "おばあさん", "katakana": "オバアサン", "romaji": "obaasan"},
        "tio": {"hiragana": "おじ", "katakana": "オジ", "romaji": "oji"},
        "tia": {"hiragana": "おば", "katakana": "オバ", "romaji": "oba"},
        "primo": {"hiragana": "いとこ", "katakana": "イトコ", "romaji": "itoko"},
        "filho": {"hiragana": "むすこ", "katakana": "ムスコ", "romaji": "musuko"},
        "filha": {"hiragana": "むすめ", "katakana": "ムスメ", "romaji": "musume"},
        "marido": {"hiragana": "おっと", "katakana": "オット", "romaji": "otto"},
        "esposa": {"hiragana": "つま", "katakana": "ツマ", "romaji": "tsuma"},
        "família": {"hiragana": "かぞく", "katakana": "カゾク", "romaji": "kazoku"}
    },
    
    # Dias da Semana (expandido)
    "dias_semana": {
        "domingo": {"hiragana": "にちようび", "katakana": "ニチヨウビ", "romaji": "nichiyoubi"},
        "segunda": {"hiragana": "げつようび", "katakana": "ゲツヨウビ", "romaji": "getsuyoubi"},
        "terça": {"hiragana": "かようび", "katakana": "カヨウビ", "romaji": "kayoubi"},
        "quarta": {"hiragana": "すいようび", "katakana": "スイヨウビ", "romaji": "suiyoubi"},
        "quinta": {"hiragana": "もくようび", "katakana": "モクヨウビ", "romaji": "mokuyoubi"},
        "sexta": {"hiragana": "きんようび", "katakana": "キンヨウビ", "romaji": "kinyoubi"},
        "sábado": {"hiragana": "どようび", "katakana": "ドヨウビ", "romaji": "doyoubi"},
        "semana": {"hiragana": "しゅう", "katakana": "シュウ", "romaji": "shuu"},
        "fim de semana": {"hiragana": "しゅうまつ", "katakana": "シュウマツ", "romaji": "shuumatsu"}
    },
    
    # Meses do ano (novo)
    "meses": {
        "janeiro": {"hiragana": "いちがつ", "katakana": "イチガツ", "romaji": "ichigatsu"},
        "fevereiro": {"hiragana": "にがつ", "katakana": "ニガツ", "romaji": "nigatsu"},
        "março": {"hiragana": "さんがつ", "katakana": "サンガツ", "romaji": "sangatsu"},
        "abril": {"hiragana": "しがつ", "katakana": "シガツ", "romaji": "shigatsu"},
        "maio": {"hiragana": "ごがつ", "katakana": "ゴガツ", "romaji": "gogatsu"},
        "junho": {"hiragana": "ろくがつ", "katakana": "ロクガツ", "romaji": "rokugatsu"},
        "julho": {"hiragana": "しちがつ", "katakana": "シチガツ", "romaji": "shichigatsu"},
        "agosto": {"hiragana": "はちがつ", "katakana": "ハチガツ", "romaji": "hachigatsu"},
        "setembro": {"hiragana": "くがつ", "katakana": "クガツ", "romaji": "kugatsu"},
        "outubro": {"hiragana": "じゅうがつ", "katakana": "ジュウガツ", "romaji": "juugatsu"},
        "novembro": {"hiragana": "じゅういちがつ", "katakana": "ジュウイチガツ", "romaji": "juuichigatsu"},
        "dezembro": {"hiragana": "じゅうにがつ", "katakana": "ジュウニガツ", "romaji": "juunigatsu"}
    },
    
    # Comidas (novo)
    "comidas": {
        "arroz": {"hiragana": "ごはん", "katakana": "ゴハン", "romaji": "gohan"},
        "pão": {"hiragana": "パン", "katakana": "パン", "romaji": "pan"},
        "peixe": {"hiragana": "さかな", "katakana": "サカナ", "romaji": "sakana"},
        "carne": {"hiragana": "にく", "katakana": "ニク", "romaji": "niku"},
        "frango": {"hiragana": "とりにく", "katakana": "トリニク", "romaji": "toriniku"},
        "ovo": {"hiragana": "たまご", "katakana": "タマゴ", "romaji": "tamago"},
        "leite": {"hiragana": "ぎゅうにゅう", "katakana": "ギュウニュウ", "romaji": "gyuunyuu"},
        "queijo": {"hiragana": "チーズ", "katakana": "チーズ", "romaji": "chiizu"},
        "fruta": {"hiragana": "くだもの", "katakana": "クダモノ", "romaji": "kudamono"},
        "maçã": {"hiragana": "りんご", "katakana": "リンゴ", "romaji": "ringo"},
        "banana": {"hiragana": "バナナ", "katakana": "バナナ", "romaji": "banana"},
        "laranja": {"hiragana": "オレンジ", "katakana": "オレンジ", "romaji": "orenji"},
        "morango": {"hiragana": "いちご", "katakana": "イチゴ", "romaji": "ichigo"},
        "chá": {"hiragana": "おちゃ", "katakana": "オチャ", "romaji": "ocha"},
        "café": {"hiragana": "コーヒー", "katakana": "コーヒー", "romaji": "koohii"},
        "cerveja": {"hiragana": "ビール", "katakana": "ビール", "romaji": "biiru"},
        "vinho": {"hiragana": "ワイン", "katakana": "ワイン", "romaji": "wain"},
        "sushi": {"hiragana": "すし", "katakana": "スシ", "romaji": "sushi"},
        "macarrão": {"hiragana": "ラーメン", "katakana": "ラーメン", "romaji": "raamen"}
    },
    
    # Animais (novo)
    "animais": {
        "cachorro": {"hiragana": "いぬ", "katakana": "イヌ", "romaji": "inu"},
        "gato": {"hiragana": "ねこ", "katakana": "ネコ", "romaji": "neko"},
        "pássaro": {"hiragana": "とり", "katakana": "トリ", "romaji": "tori"},
        "peixe": {"hiragana": "さかな", "katakana": "サカナ", "romaji": "sakana"},
        "cavalo": {"hiragana": "うま", "katakana": "ウマ", "romaji": "uma"},
        "vaca": {"hiragana": "うし", "katakana": "ウシ", "romaji": "ushi"},
        "porco": {"hiragana": "ぶた", "katakana": "ブタ", "romaji": "buta"},
        "rato": {"hiragana": "ねずみ", "katakana": "ネズミ", "romaji": "nezumi"},
        "urso": {"hiragana": "くま", "katakana": "クマ", "romaji": "kuma"},
        "elefante": {"hiragana": "ぞう", "katakana": "ゾウ", "romaji": "zou"},
        "tigre": {"hiragana": "とら", "katakana": "トラ", "romaji": "tora"},
        "leão": {"hiragana": "ライオン", "katakana": "ライオン", "romaji": "raion"},
        "macaco": {"hiragana": "さる", "katakana": "サル", "romaji": "saru"},
        "coelho": {"hiragana": "うさぎ", "katakana": "ウサギ", "romaji": "usagi"}
    }
}

# ==========================
# Nomes amigáveis para categorias
# ==========================
NOMES_CATEGORIA = {
    "numeros_1_10": "🔢 Números 1-10 (Kanji)",
    "numeros_11_99": "🔢 Números 11-99 (Kanji)",
    "cores": "🌈 Cores",
    "palavras_basicas": "📝 Palavras Básicas",
    "saudacoes": "👋 Saudações",
    "familia": "👨‍👩‍👧 Família",
    "dias_semana": "📅 Dias da Semana",
    "meses": "📆 Meses do Ano",
    "comidas": "🍣 Comidas",
    "animais": "🐶 Animais"
}