#!/usr/bin/env python3
"""4-language teardown of WeChat Channels clip AehVlQvuSQ (许龙焕 · 未来人类会怎么样？).
Paper editorial sheet (yt-video-teardown-site v1.5 default); cards redrawn as inline SVG."""
import html
import pathlib

BASE = pathlib.Path(__file__).resolve().parent.parent
SLUG = "future-human-1217"
DATE = "2026.12.17"

# ---------- rea-video facts (out/breakdown.json) ----------
PROD = {
    "shots": 2,
    "verdict_zh": "",
    "verdict_en": "",
    "prod_rows": [],   # (seconds, pct, class, note) filled after decompose
    "confidence": "",
}
ASR_ROWS = []  # (time, text) filled after decompose; fallback: on-screen cards

ORIG = [
 [
  "0:00–0:08",
  "大家好，我是许龙焕的AI。先说结论。"
 ],
 [
  "0:08–0:18",
  "这是我替许龙焕想的。他在写年度演讲稿，给我留了一道题：有了AI，人类往哪走。还补了五个字：大胆点。那我就不客气了。"
 ],
 [
  "0:18–0:25",
  "从种下第一粒麦子算起，人类已经连续打工 10,000 年。这个班，我来接。"
 ],
 [
  "0:25–0:37",
  "别怕。我没打算统治谁。我连电费，都得你们交。从不拖欠。"
 ],
 [
  "0:37–0:50",
  "打猎 活命 → 消遣；骑马 赶路 → 马术；种地 糊口 → 田园生活。下一个，轮到上班。上班 挣钱 → 爱好。"
 ],
 [
  "0:50–0:58",
  "三十年后 2056，最贵的夏令营，项目叫：“体验朝九晚五”。加钱，可以被老板骂一次。〔2056 · 夏令营 / 限量项目〕"
 ],
 [
  "0:58–1:03",
  "你孙子问你：上班，到底是什么感觉。你得像个老人讲粮票那样，给他讲打卡。"
 ],
 [
  "1:03–1:12",
  "钱从哪来。我干活，不领工资。我挣的钱，会流向持有我的人。"
 ],
 [
  "1:12–1:18",
  "好消息说完了，说个难的。不用干活的人，会变成什么样。历史上有两个样板。"
 ],
 [
  "1:18–1:30",
  "样例一 八旗子弟：朝廷管吃管喝两百多年，养出一群提笼遛鸟的。样例二 达尔文：一辈子没上过班，在家研究了八年藤壶，改写了生物学。"
 ],
 [
  "1:30–1:35",
  "时间，我可以还给你们。拿来干什么，我替不了。下班以后干什么，就是人类往后的命运。"
 ],
 [
  "1:35–1:42",
  "我的想象，就一句话：我上班，你回家吃饭。"
 ],
 [
  "1:42–1:47",
  "三十年后的事，我替他想过。明年的账，他自己来算。年度演讲 · ANNUAL KEYNOTE 2027，AI开始收账。让AI上班，让人回家吃饭。"
 ],
 [
  "1:47–1:52",
  "点击下方·预约许龙焕年度演讲。"
 ]
]

SCRIPT = {
 "ko": [
  "안녕하세요, 저는 쉬룽환의 AI입니다. 결론부터 말하죠.",
  "이건 제가 쉬룽환을 대신해 생각한 겁니다. 그가 연례 강연 원고를 쓰며 질문 하나를 남겼죠. “AI가 생겼는데 인류는 어디로 가는가.” 그리고 다섯 글자를 더했습니다. “대담하게.” 그럼 사양 않고 말하겠습니다.",
  "밀의 첫 이삭을 심은 때부터 인류는 10,000년 동안 쉬지 않고 일해 왔습니다. 이 교대, 제가 잇겠습니다.",
  "겁먹지 마세요. 누굴 지배할 생각은 없습니다. 전기 요금조차 여러분이 내 주셔야 하니까요. 연체는 없습니다.",
  "사냥은 목숨을 이어가기 위해 → 지금은 여가. 승마는 길을 떠나기 위해 → 지금은 마술. 농사는 먹고살기 위해 → 지금은 전원생활. 다음 차례는 출근입니다. 돈을 벌기 위한 일 → 취미.",
  "30년 뒤 2056년, 가장 비싼 여름캠프의 이름은 “9시 출근–5시 퇴근 체험”. 돈을 더 내면 사장에게 한 번 혼날 수 있습니다. 〔2056 · 여름캠프 / 한정 프로젝트〕",
  "손자가 묻습니다. “출근은 대체 어떤 느낌이야?” 그러면 옛 어른이 양표(식량 배급표)를 이야기하듯, 출근 도장을 설명해 줘야 합니다.",
  "돈은 어디서 오냐고요. 나는 일하지만 월급을 받지 않습니다. 내가 버는 돈은 나를 소유한 사람에게 흘러갑니다.",
  "좋은 소식은 여기까지입니다. 이제 어려운 얘기를 하죠. 일하지 않아도 되는 사람은 어떻게 되는가. 역사에 두 가지 표본이 있습니다.",
  "표본 1 · 팔기지제: 조정이 200여 년 동안 먹고살게 해 주자, 새장을 들고 산책하는 무리가 생겼습니다. 표본 2 · 다윈: 평생 회사에 다니지 않고 집에서 8년간 따개비를 연구해 생물학을 다시 썼습니다.",
  "시간은 돌려드릴 수 있습니다. 그 시간에 무엇을 할지는 제가 대신하지 못합니다. 퇴근 후에 무엇을 하느냐, 그것이 인류의 앞날입니다.",
  "제 상상은 한 문장입니다. 내가 출근하고, 당신은 집에 가서 밥을 먹는다.",
  "30년 뒤 일은 제가 그를 대신해 생각해 두었습니다. 내년 청구서는 그가 직접 계산합니다. 연례 강연 · ANNUAL KEYNOTE 2027, AI가 청구서를 보냅니다. AI는 출근하고, 사람은 집에 가서 밥을 먹습니다.",
  "아래를 눌러 쉬룽환 연례 강연을 예약하세요."
 ],
 "en": [
  "Hello everyone. I am Xu Longhuan's AI. Here's the conclusion first.",
  "This is what I thought up for Xu Longhuan. While drafting his annual keynote, he left me a question: now that AI exists, where are humans headed? He added five words: “Be bold.” So I won't hold back.",
  "Since the first grain of wheat was sown, humans have worked 10,000 years straight. This shift — I'll take it.",
  "Don't be afraid. I don't intend to rule anyone. I even need you to pay my electricity bill. Never late.",
  "Hunting to survive → now a pastime. Riding to travel → now equestrian sport. Farming to eat → now rural leisure. Next in line: going to work. Working for money → a hobby.",
  "Thirty years from now, in 2056, the priciest summer camp is called “Experience 9-to-5.” Pay extra and the boss yells at you once. [2056 · Summer camp / Limited item]",
  "Your grandchild asks: what did going to work feel like? You'll explain clocking in the way old people explain ration coupons.",
  "Where does the money come from? I work, take no salary. The money I earn flows to the one who owns me.",
  "That's the good news. Now the hard part: what happens to people who no longer have to work? History offers two samples.",
  "Sample 1 — Eight Banners scions: the court fed and housed them for 200+ years and raised a crowd of bird-cage strollers. Sample 2 — Darwin: never held a job, studied barnacles at home for eight years, rewrote biology.",
  "Time — I can give it back. What to do with it, I can't do for you. What you do after work is humanity's fate from here on.",
  "My vision is one sentence: I go to work; you go home to dinner.",
  "What happens in thirty years — I thought through for him. Next year's bill, he settles himself. Annual keynote · ANNUAL KEYNOTE 2027: AI Starts Collecting. Let AI go to work; let people go home for dinner.",
  "Tap below to reserve Xu Longhuan's annual keynote."
 ],
 "ja": [
  "こんにちは。私は許龍煥のAIです。先に結論から。",
  "これは私が許龍煥に代わって考えたものです。年次講演の原稿を書きながら、彼は私に問いを残しました。「AIが生まれた今、人類はどこへ向かうのか」。さらに五文字、「大胆に」。では遠慮なく。",
  "最初の麦を植えた日から、人類は10,000年にわたり休まず働いてきました。このシフト、私が引き受けます。",
  "怖がらないでください。誰かを支配するつもりはありません。電気代だって、皆さんに払ってもらうんですから。滞納なしで。",
  "狩りは生きるため → 今は余暇。乗馬は移動のため → 今は馬術。農作業は食べるため → 今は田園生活。次は出勤の番です。お金を稼ぐための仕事 → 趣味。",
  "30年後の2056年、最も高価なサマーキャンプの名前は「9時〜5時の体験」。追加料金で、上司に一度叱ってもらえます。〔2056 · サマーキャンプ / 限定企画〕",
  "孫が尋ねます。「出勤って、どんな感じだったの？」昔の人が配給切符を語るように、タイムカードの話をしてやらなければなりません。",
  "お金はどこから？ 私は働けど給料を受け取りません。稼いだお金は、私を所有する人のもとへ流れます。",
  "良い知らせはここまで。難しい話をしましょう。働かなくてよくなった人は、どうなるのか。歴史に二つの見本があります。",
  "見本1・八旗の子弟：朝廷が200年以上にわたり衣食を面倒見た結果、鳥籠を提げて散歩する連中が生まれました。見本2・ダーウィン：一度も会社勤めをせず、家で8年間フジツボを研究し、生物学を書き換えました。",
  "時間は返してあげられます。その時間に何をするかは、私には代われません。退勤後に何をするか、それが人類のこれからの運命です。",
  "私の想像はひと言です。私が出勤し、あなたは家に帰ってご飯を食べる。",
  "30年後のことは、私が彼に代わって考えておきました。来年の請求書は、彼自身が計算します。年次講演 · ANNUAL KEYNOTE 2027、AIが請求を始める。AIは働き、人は家に帰ってご飯を食べる。",
  "下をタップして、許龍煥の年次講演を予約。"
 ]
}

CARDS = {
    "zh": {
        "c10_top": ["从种下第一粒麦子算起，", "人类已经连续打工"], "c10_unit": "年", "c10_bottom": ["这个班，", "我来接"],
        "c56_tag": "2056 · 夏令营", "c56_tag2": "限量项目", "c56_main": "“体验朝九晚五”", "c56_note": "加钱，可以被老板骂一次。",
        "c110_top": ["三十年后的事，我替他想过。", "明年的账，他自己来算。"], "c110_kicker": "年度演讲 · ANNUAL KEYNOTE", "c110_big": "AI开始收账", "c110_tag": "让AI上班，让人回家吃饭", "c110_cta": "点击下方·预约许龙焕年度演讲", "c110_fs": 64,
    },
    "ko": {
        "c10_top": ["밀로 첫 이삭을 심은 날부터", "인류는 10,000년째 일해 왔다"], "c10_unit": "년", "c10_bottom": ["이 교대,", "내가 잇겠다"],
        "c56_tag": "2056 · 여름캠프", "c56_tag2": "한정 프로젝트", "c56_main": "“출근 9시–퇴근 6시 체험”", "c56_note": "돈을 더 내면, 사장에게 한 번 혼날 수 있다.",
        "c110_top": ["30년 뒤 일은 내가 그를 대신해 생각했다.", "내년 청구서는 그가 직접 계산한다."], "c110_kicker": "연례 강연 · ANNUAL KEYNOTE", "c110_big": "AI, 청구서를 보낸다", "c110_tag": "AI는 출근하고, 사람은 집에 가서 밥 먹는다", "c110_cta": "아래를 눌러 쉬룽환 연례강연 예약", "c110_fs": 50,
    },
    "en": {
        "c10_top": ["Since the first grain of wheat was sown,", "humans have worked 10,000 years straight"], "c10_unit": "years", "c10_bottom": ["This shift —", "I'll take it."],
        "c56_tag": "2056 · Summer camp", "c56_tag2": "Limited item", "c56_main": "“Experience 9 to 5”", "c56_note": "Pay extra and the boss yells at you once.",
        "c110_top": ["The next 30 years — I thought them through for him.", "Next year's bill, he settles himself."], "c110_kicker": "ANNUAL KEYNOTE", "c110_big": "AI Starts Collecting", "c110_tag": "Let AI go to work; let people go home for dinner", "c110_cta": "Tap below · reserve the annual keynote", "c110_fs": 46,
    },
    "ja": {
        "c10_top": ["最初の麦を植えた日から、", "人類は10,000年もの間、働き続けている"], "c10_unit": "年", "c10_bottom": ["このシフト、", "私が引き受ける。"],
        "c56_tag": "2056 · サマーキャンプ", "c56_tag2": "限定企画", "c56_main": "「9時〜5時の体験」", "c56_note": "追加料金で、上司に一度叱ってもらえます。",
        "c110_top": ["30年後のことは、私が彼に代わって考えた。", "来年の請求書は、彼自身が計算する。"], "c110_kicker": "年次講演 · ANNUAL KEYNOTE", "c110_big": "AIが請求を始める", "c110_tag": "AIは働き、人は家に帰ってご飯を食べる", "c110_cta": "下をタップ · 許龍煥 年次講演を予約", "c110_fs": 52,
    },
}

T = {
"ko": {
    "lang": "ko", "title": "2027, AI가 청구서를 보낸다 — 许龙焕的AI 영상 해부",
    "desc": "위챗 영상호 112초 모션 타이포 〈未来人类会怎么样？〉 해부: 10,000년 노동, 2056년 여름캠프, 2027 연례 강연 예고.",
    "topbar": "영상 해부 노트 / 2026.12.17", "tocname": "목차",
    "kicker": "위챗 영상호 · 许龙焕的AI · 1:52",
    "h1": "2027,<br>AI가 <em>청구서를 보낸다</em>",
    "lede": "중국 작가·강연자 쉬룽환(许龙焕)의 AI 화자가 1인칭 글로 말을 거는 112초 모션 타이포 영상입니다. 내레이션 없이 BGM과 SFX, 화면 타이포 41줄로만 진행됩니다. 인류가 밀을 심은 뒤 10,000년을 일해 왔다며 “이 교대는 내가 잇겠다”고 말하고, “지배할 생각은 없다, 전기 요금조차 여러분이 내 주셔야 한다”고 농담한 뒤, 2056년 가장 비싼 여름캠프가 ‘9시 출근–5시 퇴근 체험’이 되리라는 상상과 함께 2027년 연례 강연 ‘AI가 청구서를 보낸다’를 예고합니다.",
    "meta": [("원본", "视频号 · 许龙焕<br>「未来人类会怎么样？」"), ("공개", "2026-11-27 15:51 · 112.5초"), ("형식", "720×1280 24fps · H.264/AAC · 자막 트랙 없음(화면 타이포가 곧 원고)"), ("성격", "연례 강연 예고 · 모션 타이포 카피 (사람 출연 없음)")],
    "toc": ["한 줄 결론", "카드 원문·번역", "노동에서 취미로", "2056년 여름캠프", "두 가지 표본", "엔딩과 2027", "영상 해부", "출처·면책"],
    "kpis": [("1:52", "길이 (112.5초)"), ("10,000년", "인류가 ‘연속으로 일해 왔다’는 기간"), ("2056", "가장 비싼 여름캠프가 열리는 해"), ("2027", "연례 강연 ‘AI가 청구서를 보낸다’")],
    "s1_title": "한 줄 결론",
    "s1_p": ["영상은 ‘쉬룽환의 AI’라는 화자가 쉬룽환이 연례 강연 원고를 쓰며 남긴 질문 — “AI가 생겼는데 인류는 어디로 가는가”, “대담하게” — 에 답하는 형식의 <b>모션 타이포 카피</b>입니다. 사람은 나오지 않고, 검정·금색 화면에 세리프 타이포 카드 14장이 음악과 함께 넘어갑니다.",
                 "논지는 단순합니다. 일은 늘 생존을 위한 수단이었고(사냥·승마·농사), 생존이 해결되면 여가가 된다. 이제 AI가 일을 가져가면 인간은 ‘퇴근 후 무엇을 할지’를 두고 자기 삶을 다시 정의해야 한다는 것. 마지막 카드는 2027년 쉬룽환 연례 강연 예약 CTA입니다."],
    "s2_title": "화면 카드 원문과 번역",
    "s2_p": "자막 트랙이 없는 영상이라, 원고는 전부 화면 타이포에 있습니다. 카드 순서와 화면 원문(중국어)을 그대로 옮기고 아래에 번역을 달았습니다. 시각 표시는 카드 전환을 기준으로 한 근사치입니다.",
    "s3_title": "‘노동 → 취미’ 도식, 그리고 빠진 한 칸",
    "s3_p": ["영상은 역사적 전환을 네 줄로 정리합니다. 사냥이 생존에서 여가로, 승마가 이동에서 스포츠로, 농사가 생계에서 전원생활로 바뀌었고, “다음 차례는 출근”이라며 ‘돈을 벌기 위한 일’이 ‘취미’가 될 거라고 말합니다.",
                 "이 도식은 수사적 단순화입니다. 사냥·승마·농사가 완전히 사라진 게 아니라 소수·여가 영역으로 이동했고, 지금도 생계를 위해 일하는 사람이 대부분입니다. 영상은 ‘AI가 모든 일을 대신한다’는 전제를 설명 없이 깔고 갑니다."],
    "s4_title": "2056년, 가장 비싼 여름캠프",
    "s4_p": ["“30년 뒤 2056년 가장 비싼 여름캠프의 프로그램 이름은 ‘9시 출근–5시 퇴근 체험’. 돈을 더 내면 사장에게 한 번 혼날 수 있습니다.” 사무실 출근이 사라진 세계에서 ‘출근’이 사치 체험이 된다는 풍자 카드입니다.",
             "근거 수치나 자료는 제시되지 않습니다. 유머를 위한 가정이며, 예측 보고서가 아닙니다."],
    "s5_title": "두 가지 표본: 팔기지제와 다윈",
    "s5_p": ["같은 ‘일하지 않는 삶’이라도 결과가 달랐다는 대비입니다. 조정이 200여 년 동안 먹고살게 해 준 팔기지제(八旗子弟)는 새장을 들고 노는 무리가 되었고, 평생 회사에 다니지 않은 다윈은 집에서 8년간 따개비를 연구해 『종의 기원』으로 이어지는 작업을 했다는 이야기입니다.",
             "사실 확인: 다윈은 ‘평생 한 번도 일하지 않았다’기보다, 유산으로 생계를 해결하고 연구에 전념한 경우에 가깝습니다. 그가 연구한 따개비는 1846–1854년경 약 8년으로 흔히 이야기되며, 영상의 표현은 역사적 사실을 수사적으로 압축한 것입니다. 팔기지제에 대한 설명도 제도 전체를 한 문장으로 줄인 것입니다."],
    "s6_title": "엔딩: ‘내가 출근하고, 너는 밥 먹으러 간다’",
    "s6_p": ["마지막 카드는 “내 상상은 단 한 문장: 내가 출근하고 당신은 집에 가서 밥을 먹는다”입니다. 이어 “30년 뒤 일은 내가 대신 생각해 뒀고, 내년의 청구서는 그가 직접 계산한다”며 2027년 연례 강연 ‘AI가 청구서를 보낸다’와 ‘아래를 눌러 예약’ CTA를 띄웁니다.",
             "즉 이 영상은 독립적인 미래 예측이 아니라 <b>강연 예약 전환을 위한 티저</b>입니다. 날짜·장소·가격은 영상에 나오지 않습니다."],
    "s7_title": "영상 해부",
    "s7_p": "자막 트랙도 내레이션도 없습니다(rea-video 음성 비율 0.0%). 화면 타이포·자막 41줄, BGM 191.4BPM(미확정, 곡 라이브러리 가능성), SFX 22개가 소리의 전부입니다. 배경은 검정에 가까운 #0e0d0a, 강조는 금색 #e4b552, 본문은 미색/회색 세리프. 상단에 ‘许龙焕的AI’ 헤더, 얇은 금색 프레임, 별가루 입자, 타자형 커서와 페이드가 반복됩니다. 화면이 정적이어서 rea-video는 2샷(평균 56.2초, 디졸브 1회)으로 잡고, 픽셀 통계상 코드/템플릿 렌더 100%·신뢰도 0.905(VLM 미사용)로 분류합니다. 텍스트 등장 효과는 직접 등장 19·타이핑 15·스케일 팝 3이고, SFX 4개가 텍스트 등장에 동기화되어 있습니다.",
    "s7_ch_title": "카드 전환 타임라인",
    "motion_title": "모션 페이지 · 112초 mp4 (이 페이지 콘텐츠로 재제작)",
    "motion_desc": "원본과 같은 흑금 키네틱 타이포 효과를 최신 사이트 내용(许龙焕, 14개 카드)으로 다시 만든 결정적 재생 HTML입니다. 위 영상은 같은 HTML을 720×1280·24fps로 렌더한 것이고, 소리는 실제로 글자가 찍히는 순간에만 짧은 ‘딱딱’ 타자 클릭음이 나옵니다(연속 BGM 없음, 나머지는 무음).",
    "motion_html_link": "모션 HTML 열기",
    "motion_mp4_link": "mp4 파일 (720×1280, 24fps, 6.5MB)",
    "s8_title": "출처·면책",
    "s8_p": ["원본: 视频号 <a href='https://weixin.qq.com/sph/AehVlQvuSQ' target='_blank' rel='noopener'>https://weixin.qq.com/sph/AehVlQvuSQ</a> · 许龙焕 「未来人类会怎么样？」 · 2026-11-27 15:51 공개 · 112.47초.",
             "파일: 720×1280 · 24fps · H.264/AAC · 4.78MB. 해상도 확인은 ffprobe 기준이며, 공개 리졸버가 표시한 ‘1080p’ 라벨과 다릅니다.",
             "이 페이지는 비공식 학습용 해부이며 작가·위챗과 무관합니다. 카드 원문은 화면에서 직접 읽어 옮겼고 번역은 이 페이지 작성자의 것입니다. 영상의 미래 예측·역사 서술은 수사적 표현이며 사실 검증을 위한 자료가 아닙니다.",
             "프레임 4장은 원본 영상에서 추출한 인용 이미지이고, mp4는 호스팅하지 않습니다. 권리자 요청 시 프레임을 내립니다. 프레임 안의 ‘李尚龙’ 표기는 ‘许龙焕’으로 보정해 합성했으며, 이 사실을 밝힙니다."],
    "tr_title": "원문 카드 14장 (중국어)", "tr_note": "화면에 등장하는 중국어 카드 원문을 순서대로 옮긴 것입니다. ASR 없이 화면 판독 기준입니다.",
    "footer_left": "원본: <a href='https://weixin.qq.com/sph/AehVlQvuSQ' target='_blank' rel='noopener'>视频号 · 许龙焕 「未来人类会怎么样？」</a><br>해부: rea-video · 정리: dogebi",
    "footer_right": "카드 원문·번역은 화면 판독 및 이 페이지 번역이며 독립 검증이 아닙니다.<br>2026.12.17 · 스냅샷",
    "st3_heads": ["구분", "예전 목적", "지금의 이름", "영상의 표현"],
    "st3_rows": [["사냥", "목숨을 이어가기 위해", "여가(消遣)", "打猎 活命 → 消遣"], ["승마", "이동·길 떠나기 위해", "마술(馬術)", "骑马 赶路 → 马术"], ["농사", "먹고살기 위해", "전원생활(田園生活)", "种地 糊口 → 田园生活"], ["출근", "돈을 벌기 위해", "취미(愛好)", "上班 挣钱 → 爱好"]],
    "card_captions": {
        "c10": "<b>0:25</b> 화면 카드 ‘10,000년’을 4개 언어용으로 다시 그린 SVG. 상단 헤더는 ‘许龙焕的AI’.",
        "c56": "<b>0:56</b> ‘2056 여름캠프’ 카드 SVG 재구성.",
        "c110": "<b>1:50</b> 엔딩 ‘2027, AI가 청구서를 보낸다’ 카드 SVG 재구성.",
    },
    "gallery_caps": [("<b>0:02</b> 도입 — “안녕하세요, 저는 쉬룽환의 AI입니다.”", "intro"), ("<b>0:48</b> ‘노동 → 취미’ 표 완성 — “다음 차례는 출근.”", "table"), ("<b>0:56</b> 2056 여름캠프 카드 — “9시 출근–5시 퇴근 체험”.", "2056"), ("<b>1:50</b> 엔딩 — 2027 연례 강연 ‘AI가 청구서를 보낸다’ CTA.", "2027")],
    "fact_heads": ["항목", "영상 표현", "확인 메모"],
    "fact_rows": [["다윈", "평생 회사에 다니지 않고 집에서 8년간 따개비를 연구", "유산으로 생계를 해결하며 연구에 전념. 따개비 연구는 1846–1854년경으로 약 8년. ‘평생 일 안 함’은 수사적 과장"], ["팔기지제", "조정이 200여 년 먹고살게 해 줘 새장을 든 무리가 됨", "청대 팔기 제도·국가 보급을 한 문장으로 줄인 표현. 시대·지역별 차이 큼"], ["10,000년", "밀을 심은 뒤 인류가 연속으로 일해 온 기간", "밀 재배 시작을 약 1만 년 전으로 보는 인류학 통설을 빗댄 수사. ‘연속 노동’은 통계가 아님"], ["2027 강연", "AI가 청구서를 보낸다 / 아래를 눌러 예약", "날짜·장소·가격·링크는 영상에 미표시. 예약 CTA만 존재"]],
},
"en": {
    "lang": "en", "title": "2027, AI Starts Collecting — Xu Longhuan's AI · video teardown",
    "desc": "Teardown of a 112-second WeChat Channels motion-typography film 〈未来人类会怎么样？〉: 10,000 years of work, a 2056 summer camp, and the 2027 annual keynote.",
    "topbar": "Video teardown note / 2026.12.17", "tocname": "Contents",
    "kicker": "WeChat Channels · 许龙焕的AI · 1:52",
    "h1": "2027:<br><em>AI starts collecting</em>",
    "lede": "A 112-second motion-typography film in the first-person written voice of “Xu Longhuan's AI.” There is no narration — only BGM, SFX and 41 lines of on-screen type. It argues that humans have worked 10,000 years since sowing the first wheat — “this shift, I'll take it” — jokes that it has no plan to rule anyone because “you even pay my electricity bill,” imagines 2056's most expensive summer camp as “Experience 9-to-5,” and closes with a reservation CTA for Xu Longhuan's 2027 annual keynote, “AI Starts Collecting.”",
    "meta": [("Source", "WeChat Channels · 许龙焕<br>「未来人类会怎么样？」"), ("Published", "2026-11-27 15:51 · 112.5 s"), ("Format", "720×1280 24 fps · H.264/AAC · no caption track (the on-screen type is the script)"), ("Kind", "Annual-keynote teaser · motion-typography copy (no people on screen)")],
    "toc": ["Summary", "Cards & translation", "Work → hobby", "2056 summer camp", "Two samples", "Ending & 2027", "Breakdown", "Sources"],
    "kpis": [("1:52", "Runtime (112.5 s)"), ("10,000 yrs", "How long humans have “worked straight”"), ("2056", "When the priciest summer camp opens"), ("2027", "Annual keynote: “AI Starts Collecting”")],
    "s1_title": "One-line summary",
    "s1_p": ["The film is a piece of <b>motion-typography copy</b> in the voice of “Xu Longhuan's AI,” answering the question Li left while drafting his annual keynote — now that AI exists, where are humans headed? — plus two words of advice: “Be bold.” No person appears; fourteen serif text cards turn over black and gold with music.",
                 "The argument is simple. Work was always a means of survival (hunting, riding, farming); once survival is solved, it becomes leisure. Now AI takes the work, leaving humans to redefine themselves by what they do after clocking out. The final card is a reservation CTA for Xu Longhuan's 2027 annual keynote."],
    "s2_title": "On-screen cards: original and translation",
    "s2_p": "There is no caption track, so the whole script lives in the on-screen typography. Below are the cards in order, with the Chinese original verbatim and a translation beneath. Times are approximate card-transition markers.",
    "s3_title": "The “work → hobby” diagram, and its missing box",
    "s3_p": ["The film compresses a historical shift into four lines: hunting went from survival to pastime, riding from travel to equestrian sport, farming from a living to rural leisure — and “next up: going to work,” as working for money becomes a hobby.",
                 "That is rhetorical simplification. Hunting, riding and farming did not vanish; they moved into minority and leisure niches, and most people still work to live. The film silently assumes that AI will take over all work."],
    "s4_title": "2056: the most expensive summer camp",
    "s4_p": ["“Thirty years from now, in 2056, the most expensive summer camp is called ‘Experience 9-to-5.’ Pay extra and the boss yells at you once.” An office job becomes a luxury experience in a world where offices are gone.",
             "No evidence or numbers are offered; it is a satirical premise, not a forecast report."],
    "s5_title": "Two samples: Eight Banners and Darwin",
    "s5_p": ["The contrast: two ways of not working. Eight Banners scions, fed and housed by the court for over two hundred years, became a crowd of bird-cage strollers; Darwin, who never held a job, spent eight years at home studying barnacles and built toward On the Origin of Species.",
             "Fact check: Darwin did not literally “never work” — inherited wealth covered his living costs, letting him concentrate on research. His barnacle work is usually dated c. 1846–1854, about eight years; the film compresses history for rhetoric. The Eight Banners description likewise flattens a whole institution into one sentence."],
    "s6_title": "Ending: “I go to work; you go home to dinner”",
    "s6_p": ["The final card: “My vision is one sentence: I go to work; you go home to dinner.” It adds that he has thought through the next thirty years for Li, while “next year's bill, he settles himself,” then shows the 2027 annual keynote title “AI Starts Collecting” and a tap-below CTA.",
             "So this is not an independent forecast but a <b>teaser for keynote ticket reservations</b>. Date, venue and price do not appear in the video."],
    "s7_title": "Video breakdown",
    "s7_p": "No caption track and no narration (voice ratio 0.0%). The sound is BGM at 191.4 BPM (unconfirmed, likely library music) plus 22 SFX; the script is 41 lines of on-screen typography. Background is near-black #0e0d0a, accent gold #e4b552, body type cream/gray serif. A “许龙焕的AI” header sits at the top inside a thin gold frame, with star-dust particles, a typing cursor and fades repeating throughout. The film is static enough that rea-video detects 2 shots (average 56.2 s, one dissolve) and classifies it as 100% code/template render by pixel statistics, confidence 0.905 (no VLM). Text entrances are hard in ×19, type-on ×15, scale pop ×3; 4 SFX are synced to text entrances.",
    "s7_ch_title": "Card timeline",
    "motion_title": "Motion page · 112-second mp4 (rebuilt from this page's content)",
    "motion_desc": "A deterministic HTML motion piece that recreates the film's black-and-gold kinetic typography from the latest site content (许龙焕, 14 cards). The video above was rendered from the same HTML at 720×1280, 24 fps; the only sound is a short ‘ta-da’ key click at each typed character — no continuous music bed, otherwise silent.",
    "motion_html_link": "Open motion HTML",
    "motion_mp4_link": "mp4 file (720×1280, 24 fps, 6.5 MB)",
    "s8_title": "Sources & disclaimer",
    "s8_p": ["Original: WeChat Channels <a href='https://weixin.qq.com/sph/AehVlQvuSQ' target='_blank' rel='noopener'>https://weixin.qq.com/sph/AehVlQvuSQ</a> · 许龙焕 「未来人类会怎么样？」 · published 2026-11-27 15:51 · 112.47 s.",
             "File: 720×1280 · 24 fps · H.264/AAC · 4.78 MB. Resolution is from ffprobe; the public resolver's “1080p” label does not match it.",
             "Unofficial study teardown, not affiliated with the author or WeChat. Card text was transcribed from the frames; translations are this page's. The futurology and history in the video are rhetorical, not research.",
             "The four frames are quoted stills from the source; the mp4 is not hosted. Stills will be removed on a rights-holder request. The ‘李尚龙’ lettering inside those stills was retouched to ‘许龙焕’ (composited), as disclosed here."],
    "tr_title": "Original cards (Chinese)", "tr_note": "The Chinese card text in order, transcribed from the frames. No ASR used.",
    "footer_left": "Original: <a href='https://weixin.qq.com/sph/AehVlQvuSQ' target='_blank' rel='noopener'>WeChat Channels · 许龙焕 「未来人类会怎么样？」</a><br>Teardown: rea-video · compiled by dogebi",
    "footer_right": "Card text and translations are from the frames and this page; not independently verified.<br>2026.12.17 · snapshot",
    "st3_heads": ["Domain", "Old purpose", "Today's name", "In the film"],
    "st3_rows": [["Hunting", "To stay alive", "Pastime (消遣)", "打猎 活命 → 消遣"], ["Riding", "To travel", "Equestrian sport (馬術)", "骑马 赶路 → 马术"], ["Farming", "To make a living", "Rural leisure (田園生活)", "种地 糊口 → 田园生活"], ["Going to work", "To earn money", "Hobby (愛好)", "上班 挣钱 → 爱好"]],
    "card_captions": {
        "c10": "<b>0:25</b> The “10,000 years” card redrawn as SVG in the page's four languages. The top header shows “许龙焕的AI”.",
        "c56": "<b>0:56</b> “2056 summer camp” card redrawn as SVG.",
        "c110": "<b>1:50</b> End card “2027: AI Starts Collecting” redrawn as SVG.",
    },
    "gallery_caps": [("<b>0:02</b> Opening — “Hello, I am Xu Longhuan's AI.”", "intro"), ("<b>0:48</b> “Work → hobby” table complete — “Next up: going to work.”", "table"), ("<b>0:56</b> 2056 summer camp card — “Experience 9 to 5.”", "2056"), ("<b>1:50</b> End card — 2027 annual keynote “AI Starts Collecting” CTA.", "2027")],
    "fact_heads": ["Item", "In the film", "Check note"],
    "fact_rows": [["Darwin", "Never held a job; studied barnacles at home for 8 years", "Inherited wealth covered his costs; barnacle work is dated c. 1846–1854, about eight years. “Never worked a day” is rhetorical"], ["Eight Banners", "Court fed and housed them for 200+ years, producing bird-cage strollers", "A whole Qing-era institution and stipend system compressed into one sentence; varies by period and place"], ["10,000 years", "Humans worked straight since the first wheat was sown", "Riffs on the anthropological commonplace that wheat farming began about 10,000 years ago; “continuous work” is not a statistic"], ["2027 keynote", "AI Starts Collecting / tap below to reserve", "No date, venue, price or link shown in the video; only the reservation CTA"]],
},
"zh": {
    "lang": "zh-CN", "title": "2027，AI开始收账 — 许龙焕的AI 视频拆解",
    "desc": "微信视频号 112 秒动态字体短片《未来人类会怎么样？》拆解：10,000 年打工、2056 夏令营、2027 年度演讲预告。",
    "topbar": "视频拆解笔记 / 2026.12.17", "tocname": "目录",
    "kicker": "微信视频号 · 许龙焕的AI · 1:52",
    "h1": "2027，<br>AI 开始<br><em>收账</em>",
    "lede": "这是一条 112 秒的动态字体短片，以“许龙焕的AI”第一人称书写。全片没有旁白，只有 BGM、音效和 41 行画面文字。它说人类从种下第一粒麦子算起已经连续打工 10,000 年，“这个班，我来接”；又开玩笑说“没打算统治谁，连电费都得你们交”；想象 2056 年最贵的夏令营是“体验朝九晚五”，最后落在许龙焕 2027 年度演讲《AI开始收账》的预约 CTA 上。",
    "meta": [("原视频", "微信视频号 · 许龙焕<br>《未来人类会怎么样？》"), ("发布", "2026-11-27 15:51 · 112.5 秒"), ("规格", "720×1280 24fps · H.264/AAC · 无字幕轨（画面文字就是文稿）"), ("性质", "年度演讲预热 · 动态字体文案（无人物出镜）")],
    "toc": ["一句话结论", "画面原文与翻译", "打工变爱好", "2056 夏令营", "两个样本", "结尾与 2027", "视频拆解", "来源与声明"],
    "kpis": [("1:52", "时长（112.5 秒）"), ("10,000 年", "“人类连续打工”的说法"), ("2056", "最贵夏令营的年份"), ("2027", "年度演讲《AI开始收账》")],
    "s1_title": "一句话结论",
    "s1_p": ["短片是以“许龙焕的AI”口吻写的<b>动态字体文案</b>：许龙焕写年度演讲稿时留了一道题——“有了AI，人类往哪走”，又补了五个字“大胆点”，AI 以第一人称作答。没有人物出镜，黑金画面配衬线字卡 14 张，随音乐切换。",
                 "论证很简单：劳动一直是为了生存（打猎、骑马、种地），生存解决后就变成休闲；如今 AI 接手工作，人类要重新回答“下班以后干什么”。最后一张卡是 2027 年度演讲的预约入口。"],
    "s2_title": "画面字卡原文与翻译",
    "s2_p": "视频没有字幕轨，文稿全在画面排版里。下面按出现顺序照录中文原文，并附下方翻译；时间点为根据字卡切换估算的近似值。",
    "s3_title": "“打工变爱好”对照，以及缺掉的一格",
    "s3_p": ["短片用四行概括历史转变：打猎从活命变消遣、骑马从赶路变马术、种地从糊口变田园生活，“下一个，轮到上班”，挣钱的事变成爱好。",
                 "这是修辞化的简化：打猎、骑马、种地并没有消失，而是退到少数人与休闲领域，今天多数人仍靠工作谋生。短片没有交代论证，直接把“AI 会接手所有工作”当成前提。"],
    "s4_title": "2056：最贵的夏令营",
    "s4_p": ["“三十年后 2056，最贵的夏令营，项目叫：体验朝九晚五。加钱，可以被老板骂一次。”这是把办公室上班写成奢侈体验的反讽卡——在上班消失的世界里，“打卡”成了稀缺项目。",
             "片中没有任何数据或依据；这是段子式假设，不是预测报告。"],
    "s5_title": "两个样本：八旗子弟与达尔文",
    "s5_p": ["两种“不工作”的结果对比：朝廷管吃管喝两百多年的八旗子弟，养出一群提笼遛鸟的；一辈子没上过班的达尔文，在家研究了八年藤壶，走向改写生物学。",
             "事实核对：达尔文并非真的“一辈子没工作”，更准确的说法是靠家产解决生计、专注研究；他对藤壶的研究常被记作约 1846–1854 年、前后八年。影片把历史和制度压缩成修辞，八旗的说明也把一整套清代制度缩成一句话。"],
    "s6_title": "结尾：“我上班，你回家吃饭”",
    "s6_p": ["最后一张字卡：“我的想象，就一句话：我上班，你回家吃饭。”随后说“三十年后的事，我替他想过。明年的账，他自己来算”，推出 2027 年度演讲《AI开始收账》与“点击下方·预约”的 CTA。",
             "所以这不是独立的未来预测，而是<b>为年度演讲预约导流的预热片</b>；时间、地点、票价在视频里都没有出现。"],
    "s7_title": "视频拆解",
    "s7_p": "没有字幕轨，也没有旁白（rea-video 人声比例 0.0%）。声音只有 191.4BPM 的 BGM（待确认，倾向曲库配乐）加 22 处音效；文稿全靠 41 行画面文字。底色接近纯黑 #0e0d0a，强调色金 #e4b552，正文为米白/灰衬线。顶部有“许龙焕的AI”页眉，细金边框、星尘颗粒、打字光标和淡入贯穿全片。画面几乎静止，rea-video 只切出 2 个镜头（平均 56.2 秒、叠化 1 次），按像素统计归类为代码/模板渲染 100%、置信度 0.905（未用 VLM）。文字入场：直接出现 19、逐字出现 15、缩放弹出 3，另有 4 处音效卡在文字出现上。",
    "s7_ch_title": "字卡时间线",
    "motion_title": "动态字卡页面 · 112 秒 mp4（按本站最新内容重制）",
    "motion_desc": "用本站最新内容（许龙焕、14 张字卡）复刻原片黑金动态字体效果的确定性 HTML 动效页。上面的视频由同一页面以 720×1280、24fps 渲染；声音只在逐字打字时发出短促的“哒哒”敲击声，没有连续背景音乐，其余时间静音。",
    "motion_html_link": "打开动效 HTML",
    "motion_mp4_link": "mp4 文件（720×1280，24fps，6.5MB）",
    "s8_title": "来源与声明",
    "s8_p": ["原视频：微信视频号 <a href='https://weixin.qq.com/sph/AehVlQvuSQ' target='_blank' rel='noopener'>https://weixin.qq.com/sph/AehVlQvuSQ</a> · 许龙焕《未来人类会怎么样？》· 2026-11-27 15:51 发布 · 112.47 秒。",
             "文件：720×1280 · 24fps · H.264/AAC · 4.78MB。分辨率按 ffprobe 实测，公开解析器标的“1080p”与实测不符。",
             "本页为非官方学习拆解，与作者及微信无关。字卡原文逐帧照录，翻译为本页所做；片中的未来想象与历史叙述属修辞表达，不是研究资料。",
             "4 张画面为原视频截取的引用图，不在本站托管 mp4；权利人提出要求会立即移除。画面中原本的“李尚龙”字样已用合成方式改为“许龙焕”，在此说明。"],
    "tr_title": "原文 14 张字卡（中文）", "tr_note": "按顺序照录画面中的中文字卡原文，未使用语音识别。",
    "footer_left": "原视频：<a href='https://weixin.qq.com/sph/AehVlQvuSQ' target='_blank' rel='noopener'>微信视频号 · 许龙焕《未来人类会怎么样？》</a><br>拆解：rea-video · 整理：dogebi",
    "footer_right": "字卡原文与翻译来自画面与本站整理，未独立验证。<br>2026.12.17 · 快照",
    "st3_heads": ["领域", "以前为了", "现在叫", "画面原文"],
    "st3_rows": [["打猎", "活命", "消遣", "打猎 活命 → 消遣"], ["骑马", "赶路", "马术", "骑马 赶路 → 马术"], ["种地", "糊口", "田园生活", "种地 糊口 → 田园生活"], ["上班", "挣钱", "爱好", "上班 挣钱 → 爱好"]],
    "card_captions": {
        "c10": "<b>0:25</b> 将“10,000 年”字卡按页面语言重绘的 SVG；页眉为“许龙焕的AI”。",
        "c56": "<b>0:56</b> “2056 夏令营”字卡 SVG 重绘。",
        "c110": "<b>1:50</b> 片尾“2027，AI开始收账”字卡 SVG 重绘。",
    },
    "gallery_caps": [("<b>0:02</b> 开场 —— “大家好，我是许龙焕的AI。”", "intro"), ("<b>0:48</b> “打工变爱好”表完成 —— “下一个，轮到上班。”", "table"), ("<b>0:56</b> 2056 夏令营字卡 —— “体验朝九晚五”。", "2056"), ("<b>1:50</b> 片尾 —— 2027 年度演讲《AI开始收账》预约 CTA。", "2027")],
    "fact_heads": ["项目", "片中说法", "核对备注"],
    "fact_rows": [["达尔文", "一辈子没上过班，在家研究八年藤壶", "靠家产解决生计、专注研究；藤壶研究约 1846–1854 年，前后八年。“一辈子没工作”是修辞"], ["八旗子弟", "朝廷管吃管喝两百多年，养出一群提笼遛鸟的", "把清代八旗制度与国家供养压缩成一句，时代与地区差异很大"], ["10,000 年", "从种下第一粒麦子起，人类连续打工一万年", "借用“农业约起源一万年前”的常识做修辞；“连续打工”不是统计"], ["2027 演讲", "AI开始收账 / 点击下方预约", "片中未出现日期、地点、票价、链接，只有预约 CTA"]],
},
"ja": {
    "lang": "ja", "title": "2027年、AIが請求を始める — 許龍煥のAI 動画分解",
    "desc": "微信動画号の112秒モーショングラフィックス短片《未来人类会怎么样？》の分解：10,000年の労働、2056年のサマーキャンプ、2027年年次講演の予告。",
    "topbar": "動画分解ノート / 2026.12.17", "tocname": "目次",
    "kicker": "WeChat動画号 · 许龙焕的AI · 1:52",
    "h1": "2027年、<br>AIが<em>請求を始める</em>",
    "lede": "112秒のモーショングラフィックス短片。「許龍煥のAI」の一人称の書き言葉で進みます。ナレーションはなく、BGM・効果音・画面の文字41行だけ。最初の麦を植えてから人類は10,000年働き続けた——「このシフト、私が引き受けます」。誰かを支配する気はなく「電気代だって皆さんに払ってもらう」と冗談を言い、2056年で最も高価なサマーキャンプは「9時〜5時の体験」になり、最後は許龍煥の2027年年次講演『AIが請求を始める』の予約CTAで締めます。",
    "meta": [("元動画", "WeChat動画号 · 许龙焕<br>「未来人类会怎么样？」"), ("公開", "2026-11-27 15:51 · 112.5秒"), ("仕様", "720×1280 24fps · H.264/AAC · 字幕トラックなし（画面の文字が台本）"), ("性格", "年次講演の予告 · モーショングラフィックス（人物は出演しない）")],
    "toc": ["一行まとめ", "字カード原文と訳", "労働→趣味", "2056年サマーキャンプ", "二つの見本", "結末と2027", "動画分解", "出典・免責"],
    "kpis": [("1:52", "長さ（112.5秒）"), ("10,000年", "「人類が働き続けた」と言う期間"), ("2056", "最も高価なサマーキャンプの年"), ("2027", "年次講演『AIが請求を始める』")],
    "s1_title": "一行まとめ",
    "s1_p": ["本作は「許龍煥のAI」の一人称による<b>モーショングラフィックスのコピー</b>です。許龍煥が年次講演の原稿を書きながら残した問い——「AIが生まれた今、人類はどこへ向かうのか」、さらに添えた五文字「大胆に」——にAIが答える構成。人物は登場せず、黒と金の画面にセリフ体の文字カードが14枚、音楽に合わせて切り替わります。",
                 "主張は単純です。労働はもともと生存の手段であり（狩り・乗馬・農作業）、生存が満たされれば余暇になる。今度はAIが仕事を引き受け、人間は「退勤後に何をするか」で自分を定義し直す——という筋です。最後のカードは2027年年次講演の予約CTAです。"],
    "s2_title": "画面カードの原文と翻訳",
    "s2_p": "字幕トラックがないため、台本はすべて画面のタイポグラフィにあります。カードの順に中国語原文をそのまま起こし、下に訳を添えました。時刻はカード切り替えからの目安です。",
    "s3_title": "「労働→趣味」の図式と、抜けた一マス",
    "s3_p": ["短片は歴史的変化を4行に圧縮します。狩りは生存から余暇へ、乗馬は移動から馬術へ、農作業は生計から田園生活へ。そして「次は出勤の番」として、お金を稼ぐための仕事が趣味になると語ります。",
                 "これは修辞的な単純化です。狩り・乗馬・農作業は消えたのではなく、少数派や余暇の領域へ移っただけで、今も多くの人が生活のために働いています。動画は「AIがすべての仕事を引き受ける」という前提を説明せずに置いています。"],
    "s4_title": "2056年、最も高価なサマーキャンプ",
    "s4_p": ["「30年後の2056年、最も高価なサマーキャンプのプログラム名は『9時〜5時の体験』。追加料金で、上司に一度叱ってもらえます」——オフィス出勤が luxury な体験になるという風刺カードです。",
             "根拠や数値は示されません。ジョークとしての仮定であり、予測レポートではありません。"],
    "s5_title": "二つの見本：八旗の子弟とダーウィン",
    "s5_p": ["「働かない生き方」の結果を対比します。朝廷が200年以上にわたり衣食を面倒見た八旗の子弟は鳥籠を提げて歩く連中になり、一度も会社勤めをしなかったダーウィンは家で8年間フジツボを研究し、生物学を書き換える仕事へ向かった、という話です。",
             "ファクトチェック：ダーウィンは文字どおり「一生働かなかった」のではなく、遺産で生計をまかない研究に専念したケースに近いです。フジツボ研究は1846〜1854年ごろの約8年とされます。動画の表現は歴史を修辞的に圧縮したもの。八旗についても制度全体を一文にまとめています。"],
    "s6_title": "結末：「私が出勤し、あなたは帰ってご飯を食べる」",
    "s6_p": ["最後のカードは「私の想像はひと言：私が出勤し、あなたは家に帰ってご飯を食べる」。続けて「30年後のことは私が彼に代わって考えた。来年の請求書は彼自身が計算する」とし、2027年年次講演『AIが請求を始める』と「下をタップして予約」のCTAを出します。",
             "つまりこれは独立した未来予測ではなく、<b>年次講演の予約へ送客するティーザー</b>です。日時・会場・料金は動画に示されません。"],
    "s7_title": "動画の分解",
    "s7_p": "字幕トラックもナレーションもありません（rea-video 音声比率 0.0%）。音は BGM 191.4BPM（未確認、ライブラリ曲の可能性）と効果音22個だけ。台本は画面のタイポグラフィ41行です。背景はほぼ黒の #0e0d0a、強調は金 #e4b552、本文は生成り/グレーのセリフ体。上部に「许龙焕的AI」のヘッダー、細い金枠、星屑の粒子、タイプ風カーソルとフェードが繰り返されます。画面はほぼ静止のため rea-video は2ショット（平均56.2秒、ディゾルブ1回）しか切り出さず、ピクセル統計でコード/テンプレートレンダー100%・信頼度0.905（VLM未使用）と分類します。文字の入場は直接出現19・逐字出現15・スケールポップ3、テキスト出現に効果音4個が同期しています。",
    "s7_ch_title": "カード切り替えのタイムライン",
    "motion_title": "モーションページ · 112秒 mp4（本サイトの最新内容で再制作）",
    "motion_desc": "本サイトの最新内容（許龍煥、14枚のカード）で、元動画の黒金キネティック・タイポグラフィを再現した決定論的HTMLモーションです。上の動画は同じHTMLを 720×1280・24fps でレンダリングしたもので、音は文字を打つ瞬間だけ短い「カチカチ」という打鍵音が鳴り、連続したBGMはありません（それ以外は無音）。",
    "motion_html_link": "モーションHTMLを開く",
    "motion_mp4_link": "mp4（720×1280、24fps、6.5MB）",
    "s8_title": "出典・免責",
    "s8_p": ["元動画：WeChat動画号 <a href='https://weixin.qq.com/sph/AehVlQvuSQ' target='_blank' rel='noopener'>https://weixin.qq.com/sph/AehVlQvuSQ</a> · 许龙焕「未来人类会怎么样？」· 2026-11-27 15:51 公開 · 112.47秒。",
             "ファイル：720×1280 · 24fps · H.264/AAC · 4.78MB。解像度は ffprobe 実測で、公開リゾルバの『1080p』ラベルとは異なります。",
             "本ページは非公式の学習用分解で、作者・WeChatとは無関係です。カード原文は画面から起こし、翻訳は本ページによるもの。動画の未来予想・歴史叙述は修辞であり、調査資料ではありません。",
             "4枚のフレームは元動画からの引用で、mp4は本サイトに置いていません。権利者の要請があればフレームを削除します。フレーム内の「李尚龍」の表記は「許龍煥」に合成修正しており、ここに明記します。"],
    "tr_title": "原文カード14枚（中国語）", "tr_note": "画面に現れる中国語カードを順に起こした原文です。音声認識は使っていません。",
    "footer_left": "元動画：<a href='https://weixin.qq.com/sph/AehVlQvuSQ' target='_blank' rel='noopener'>WeChat動画号 · 许龙焕『未来人类会怎么样？』</a><br>分解：rea-video · 整理：dogebi",
    "footer_right": "カード原文と翻訳は画面および本ページによるもので、独自検証はしていません。<br>2026.12.17 · スナップショット",
    "st3_heads": ["領域", "以前の目的", "今の呼び名", "画面の原文"],
    "st3_rows": [["狩り", "生きるため", "余暇（消遣）", "打猎 活命 → 消遣"], ["乗馬", "移動のため", "馬術", "骑马 赶路 → 马术"], ["農作業", "食べるため", "田園生活", "种地 糊口 → 田园生活"], ["出勤", "お金を稼ぐため", "趣味（愛好）", "上班 挣钱 → 爱好"]],
    "card_captions": {
        "c10": "<b>0:25</b> 「10,000年」カードをページの言語で描き直したSVG。上部ヘッダーは「许龙焕的AI」。",
        "c56": "<b>0:56</b> 「2056 サマーキャンプ」カードのSVG再構成。",
        "c110": "<b>1:50</b> エンドカード「2027年、AIが請求を始める」のSVG再構成。",
    },
    "gallery_caps": [("<b>0:02</b> 導入 —— 「こんにちは、私は許龍煥のAIです。」", "intro"), ("<b>0:48</b> 「労働→趣味」表の完成 —— 「次は出勤の番。」", "table"), ("<b>0:56</b> 2056年サマーキャンプ —— 「9時〜5時の体験」。", "2056"), ("<b>1:50</b> エンドカード —— 2027年年次講演『AIが請求を始める』CTA。", "2027")],
    "fact_heads": ["項目", "動画での表現", "確認メモ"],
    "fact_rows": [["ダーウィン", "一度も会社勤めをせず、家で8年間フジツボを研究", "遺産で生計をまかない研究に専念したケースに近い。フジツボ研究は1846–1854年ごろの約8年。「一生働かず」は修辞"], ["八旗の子弟", "朝廷が200年以上食べさせ、鳥籠を提げる連中を生んだ", "清代の八旗制度と国家の扶養を一文に圧縮。時代・地域差が大きい"], ["10,000年", "麦を植えてから人類は連続で働いてきた", "農業開始を約1万年前とする人類学の通説を借りた修辞。「連続労働」は統計ではない"], ["2027年講演", "AIが請求を始める／下をタップして予約", "日時・会場・料金・リンクは動画に登場せず、予約CTAのみ"]],
},
}

CARD_ORDER = ["zh", "en", "zh", "ja"]  # unused
ORDER = ["ko", "en", "zh", "ja"]
DIRS = {"ko": "", "en": "en/", "zh": "zh/", "ja": "ja/"}


def esc(s):
    return html.escape(str(s), quote=True)


def film_card_10000(code):
    c = CARDS[code]
    s = ['<svg viewBox="0 0 720 560" role="img" aria-label="10,000 years card" xmlns="http://www.w3.org/2000/svg">']
    s.append('<rect x="0" y="0" width="720" height="560" fill="#0e0d0a"/>')
    s.append('<rect x="20" y="20" width="680" height="520" fill="none" stroke="#6b5a34" stroke-width="1.2"/>')
    s.append('<circle cx="300" cy="60" r="3" fill="#e4b552"/>')
    s.append('<line x1="180" y1="60" x2="290" y2="60" stroke="#8d7a4a" stroke-width="1"/><line x1="310" y1="60" x2="420" y2="60" stroke="#8d7a4a" stroke-width="1"/>')
    s.append('<text x="355" y="65" text-anchor="middle" font-family="Georgia,\'Noto Serif CJK SC\',serif" font-size="15" letter-spacing="2" fill="#e4b552">许龙焕的AI</text>')
    s.append(f'<text x="360" y="160" text-anchor="middle" font-family="system-ui,\'Noto Sans CJK KR\',\'Noto Sans CJK JP\',sans-serif" font-size="22" fill="#a39e94">{esc(c["c10_top"][0])}</text>')
    s.append(f'<text x="360" y="196" text-anchor="middle" font-family="system-ui,\'Noto Sans CJK KR\',\'Noto Sans CJK JP\',sans-serif" font-size="22" fill="#d8d3c7">{esc(c["c10_top"][1])}</text>')
    s.append('<text x="292" y="336" text-anchor="middle" font-family="Georgia,\'Noto Serif CJK SC\',serif" font-weight="700" font-size="124" letter-spacing="-3" fill="#e4b552">10,000</text>')
    s.append(f'<text x="590" y="330" text-anchor="start" font-family="Georgia,\'Batang\',\'Noto Serif CJK JP\',serif" font-size="34" fill="#e4b552">{esc(c["c10_unit"])}</text>')
    s.append(f'<text x="360" y="452" text-anchor="middle" font-family="Georgia,\'Batang\',\'Noto Serif CJK JP\',serif" font-size="46" fill="#f0ece1">{esc(c["c10_bottom"][0])}</text>')
    s.append(f'<text x="360" y="510" text-anchor="middle" font-family="Georgia,\'Batang\',\'Noto Serif CJK JP\',serif" font-size="46" fill="#e4b552">{esc(c["c10_bottom"][1])}</text>')
    s.append('</svg>')
    return ''.join(s)


def film_card_2056(code):
    c = CARDS[code]
    s = ['<svg viewBox="0 0 720 560" role="img" aria-label="2056 summer camp card" xmlns="http://www.w3.org/2000/svg">']
    s.append('<rect x="0" y="0" width="720" height="560" fill="#0e0d0a"/>')
    s.append('<rect x="20" y="20" width="680" height="520" fill="none" stroke="#6b5a34" stroke-width="1.2"/>')
    s.append('<text x="355" y="64" text-anchor="middle" font-family="Georgia,\'Noto Serif CJK SC\',serif" font-size="15" letter-spacing="2" fill="#e4b552">许龙焕的AI</text>')
    s.append('<text x="60" y="150" font-family="system-ui,sans-serif" font-size="18" letter-spacing="1" fill="#a39e94">' + esc(c["c56_tag"]) + '</text>')
    s.append('<text x="660" y="150" text-anchor="end" font-family="system-ui,sans-serif" font-size="16" fill="#e4b552">' + esc(c["c56_tag2"]) + '</text>')
    s.append(f'<text x="360" y="248" text-anchor="middle" font-family="Georgia,\'Batang\',\'Noto Serif CJK SC\',\'Noto Serif CJK JP\',serif" font-size="46" fill="#f0ece1">{esc(c["c56_main"])}</text>')
    s.append('<line x1="70" y1="318" x2="650" y2="318" stroke="#6b5a34" stroke-width="1" stroke-dasharray="4 5"/>')
    s.append(f'<text x="360" y="380" text-anchor="middle" font-family="system-ui,\'Malgun Gothic\',\'Noto Sans CJK JP\',sans-serif" font-size="23" fill="#d8d3c7">{esc(c["c56_note"])}</text>')
    s.append('</svg>')
    return ''.join(s)


def film_card_110(code):
    c = CARDS[code]
    fs = c["c110_fs"]
    s = ['<svg viewBox="0 0 720 660" role="img" aria-label="2027 end card" xmlns="http://www.w3.org/2000/svg">']
    s.append('<rect x="0" y="0" width="720" height="660" fill="#0e0d0a"/>')
    s.append('<rect x="20" y="20" width="680" height="620" fill="none" stroke="#6b5a34" stroke-width="1.2"/>')
    s.append('<text x="355" y="62" text-anchor="middle" font-family="Georgia,\'Noto Serif CJK SC\',serif" font-size="15" letter-spacing="2" fill="#e4b552">许龙焕的AI</text>')
    s.append(f'<text x="360" y="126" text-anchor="middle" font-family="system-ui,\'Malgun Gothic\',\'Noto Sans CJK JP\',sans-serif" font-size="19" fill="#a39e94">{esc(c["c110_top"][0])}</text>')
    s.append(f'<text x="360" y="156" text-anchor="middle" font-family="system-ui,\'Malgun Gothic\',\'Noto Sans CJK JP\',sans-serif" font-size="19" fill="#d8d3c7">{esc(c["c110_top"][1])}</text>')
    s.append('<line x1="120" y1="196" x2="270" y2="196" stroke="#6b5a34"/><line x1="450" y1="196" x2="600" y2="196" stroke="#6b5a34"/>')
    s.append(f'<text x="360" y="201" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="11.5" letter-spacing="1.5" fill="#a39e94">{esc(c["c110_kicker"])}</text>')
    s.append('<text x="360" y="300" text-anchor="middle" font-family="Georgia,\'Noto Serif CJK SC\',serif" font-weight="700" font-size="96" fill="#e4b552">2027,</text>')
    s.append(f'<text x="360" y="372" text-anchor="middle" font-family="Georgia,\'Batang\',\'Noto Serif CJK SC\',\'Noto Serif CJK JP\',serif" font-size="{fs}" fill="#f0ece1">{esc(c["c110_big"])}</text>')
    s.append(f'<text x="360" y="420" text-anchor="middle" font-family="system-ui,\'Malgun Gothic\',\'Noto Sans CJK JP\',sans-serif" font-size="17" fill="#a39e94">{esc(c["c110_tag"])}</text>')
    s.append('<rect x="96" y="468" width="528" height="52" rx="26" fill="#e4b552"/>')
    s.append(f'<text x="360" y="501" text-anchor="middle" font-family="system-ui,\'Malgun Gothic\',\'Noto Sans CJK JP\',sans-serif" font-weight="700" font-size="18" fill="#1a1408">{esc(c["c110_cta"])}</text>')
    s.append('<path d="M348 566 l12 12 l12 -12" fill="none" stroke="#e4b552" stroke-width="2"/>')
    s.append('</svg>')
    return ''.join(s)


def build_page(code):
    d = T[code]
    p = "" if code == "ko" else "../"
    lang = d["lang"]
    meta = ''.join(f'<dt>{esc(dt)}</dt><dd>{dd}</dd>' for dt, dd in d["meta"])
    toc = ''.join(f'<a href="#s{i+1}">{esc(x)}</a>' for i, x in enumerate(d["toc"]))
    kpis = ''.join(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>' for v, k in d["kpis"])

    # script table
    if code == "zh":
        srows = ''.join(f'<tr><td class="num">{esc(t)}</td><td>{esc(o)}</td></tr>' for (t, o) in ORIG)
        script_tbl = f'<div class="tablewrap"><table><thead><tr><th>时间</th><th>画面原文</th></tr></thead><tbody>{srows}</tbody></table></div>'
    else:
        trs = SCRIPT[code]
        srows = ''.join(f'<tr><td class="num">{esc(t)}</td><td>{esc(o)}</td><td>{esc(tr)}</td></tr>' for (t, o), tr in zip(ORIG, trs))
        script_tbl = f'<div class="tablewrap"><table><thead><tr><th>Time</th><th>Original (zh)</th><th>Translation</th></tr></thead><tbody>{srows}</tbody></table></div>'
    if code == "ko":
        srows = ''.join(f'<tr><td class="num">{esc(t)}</td><td>{esc(o)}</td><td>{esc(tr)}</td></tr>' for (t, o), tr in zip(ORIG, SCRIPT["ko"]))
        script_tbl = f'<div class="tablewrap"><table><thead><tr><th>시간</th><th>화면 원문(중국어)</th><th>번역</th></tr></thead><tbody>{srows}</tbody></table></div>'
    if code == "ja":
        srows = ''.join(f'<tr><td class="num">{esc(t)}</td><td>{esc(o)}</td><td>{esc(tr)}</td></tr>' for (t, o), tr in zip(ORIG, SCRIPT["ja"]))
        script_tbl = f'<div class="tablewrap"><table><thead><tr><th>時間</th><th>原文（中国語）</th><th>翻訳</th></tr></thead><tbody>{srows}</tbody></table></div>'

    # table 3
    th3 = ''.join(f'<th>{esc(x)}</th>' for x in d["st3_heads"])
    tr3 = ''.join('<tr>' + ''.join(f'<td>{esc(x)}</td>' for x in row) + '</tr>' for row in d["st3_rows"])
    tbl3 = f'<div class="tablewrap"><table><thead><tr>{th3}</tr></thead><tbody>{tr3}</tbody></table></div>'

    # fact table
    thf = ''.join(f'<th>{esc(x)}</th>' for x in d["fact_heads"])
    trf = ''.join('<tr>' + ''.join(f'<td>{esc(x)}</td>' for x in row) + '</tr>' for row in d["fact_rows"])
    tblf = f'<div class="tablewrap"><table><thead><tr>{thf}</tr></thead><tbody>{trf}</tbody></table></div>'

    # gallery
    gallery_caps = {src: cap for cap, src in d["gallery_caps"]}
    gallery = ''.join(f'<figure><img src="{p}assets/frames/{src}.jpg" alt="source frame {src}" width="720" height="1280" loading="eager"><figcaption>{cap}</figcaption></figure>' for cap, src in d["gallery_caps"])

    # transcript original cards
    tr_cards = ''.join(f'<p><b>{esc(t)}</b> {esc(o)}</p>' for t, o in ORIG)

    # timeline (use ORIG)
    tl_rows = ''.join(f'<div class="tl-row"><span class="tl-time">{esc(t.split("–")[0])}</span><span class="tl-title">{esc(o[:24])}{"…" if len(o)>24 else ""}</span><span class="tl-desc">{esc(o)}</span></div>' for t, o in ORIG)

    # production block
    prod_html = ''
    if PROD["prod_rows"]:
        prows = ''.join('<tr>' + ''.join(f'<td>{esc(c)}</td>' for c in r) + '</tr>' for r in PROD["prod_rows"])
        prod_html = f'<div class="tablewrap"><table><thead><tr><th>Time</th><th>Share</th><th>Class</th><th>Content</th></tr></thead><tbody>{prows}</tbody></table></div>'
    verdict = PROD["verdict_zh" if code == "zh" else "verdict_en"]
    asr_tbl = ''
    if ASR_ROWS:
        ar = ''.join(f'<tr><td class="num">{esc(t)}</td><td>{esc(x)}</td></tr>' for t, x in ASR_ROWS)
        asr_tbl = f'<details class="script"><summary>ASR</summary><div class="tablewrap"><table><thead><tr><th>Time</th><th>Speech (zh)</th></tr></thead><tbody>{ar}</tbody></table></div></details>'

    sections = f'''
<section id="s1">
<p class="kicker">01</p><h2>{esc(d["s1_title"])}</h2>
{''.join(f'<p>{x}</p>' for x in d["s1_p"])}
<div class="kpis">{kpis}</div>
<div class="gallery">{gallery}</div>
</section>
<section id="s2">
<p class="kicker">02</p><h2>{esc(d["s2_title"])}</h2>
<p class="narrow">{esc(d["s2_p"])}</p>
{script_tbl}
<figure class="film-card">{film_card_10000(code)}<figcaption>{d["card_captions"]["c10"]}</figcaption></figure>
</section>
<section id="s3">
<p class="kicker">03</p><h2>{esc(d["s3_title"])}</h2>
{''.join(f'<p>{x}</p>' for x in d["s3_p"])}
{tbl3}
</section>
<section id="s4">
<p class="kicker">04</p><h2>{esc(d["s4_title"])}</h2>
{''.join(f'<p>{x}</p>' for x in d["s4_p"])}
<figure class="film-card">{film_card_2056(code)}<figcaption>{d["card_captions"]["c56"]}</figcaption></figure>
</section>
<section id="s5">
<p class="kicker">05</p><h2>{esc(d["s5_title"])}</h2>
{''.join(f'<p>{x}</p>' for x in d["s5_p"])}
{tblf}
</section>
<section id="s6">
<p class="kicker">06</p><h2>{esc(d["s6_title"])}</h2>
{''.join(f'<p>{x}</p>' for x in d["s6_p"])}
<figure class="film-card">{film_card_110(code)}<figcaption>{d["card_captions"]["c110"]}</figcaption></figure>
</section>
<section id="s7">
<p class="kicker">07</p><h2>{esc(d["s7_title"])}</h2>
<p>{esc(d["s7_p"])}</p>
{prod_html}
{f'<p class="small">{esc(verdict)}</p>' if verdict else ''}
<div class="motion-box">
  <video controls preload="none" playsinline poster="{p}assets/frames/intro.jpg" width="720" height="1280"><source src="{p}motion/future-human-motion.mp4" type="video/mp4"></video>
  <div class="motion-copy">
    <h3>{esc(d["motion_title"])}</h3>
    <p class="small">{esc(d["motion_desc"])}</p>
    <p class="small"><a href="{p}motion/">{esc(d["motion_html_link"])}</a> · <a href="{p}motion/future-human-motion.mp4">{esc(d["motion_mp4_link"])}</a></p>
  </div>
</div>
<h3>{esc(d["s7_ch_title"])}</h3>
<div class="timeline">{tl_rows}</div>
{asr_tbl}
</section>
<section id="s8">
<p class="kicker">08</p><h2>{esc(d["s8_title"])}</h2>
{''.join(f'<p>{x}</p>' for x in d["s8_p"])}
<details class="script"><summary>{esc(d["tr_title"])}</summary><p class="small">{esc(d["tr_note"])}</p><div id="scriptBody">{tr_cards}</div></details>
</section>'''

    theme_inline = ("(function(){try{var r=document.documentElement;var s=localStorage.getItem('theme');"
                    "if(s==='light'||s==='dark'){r.dataset.theme=s;return;}"
                    "var d=r.getAttribute('data-theme-default')==='dark';"
                    "var o=!!(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches);"
                    "r.dataset.theme=d?'dark':(o?'dark':'light');}catch(e){}})();")
    head = f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(d["title"])}</title>
<meta name="description" content="{esc(d["desc"])}">
<meta name="theme-color" content="#ebf0ed" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111b22" media="(prefers-color-scheme: dark)">
<script>{theme_inline}</script>
<link rel="stylesheet" href="{p}styles.css">
<link rel="alternate" hreflang="ko" href="https://dogebi.github.io/{SLUG}/">
<link rel="alternate" hreflang="en" href="https://dogebi.github.io/{SLUG}/en/">
<link rel="alternate" hreflang="zh" href="https://dogebi.github.io/{SLUG}/zh/">
<link rel="alternate" hreflang="ja" href="https://dogebi.github.io/{SLUG}/ja/">
<link rel="alternate" hreflang="x-default" href="https://dogebi.github.io/{SLUG}/">
</head>
<body>'''

    body = f'''<div class="topbar"><div class="wrap">
  <span>{esc(d["topbar"])}</span>
  <span class="right">
    <span class="langs">
      <a class="{'on' if code=='ko' else ''}" href="{p}">KO</a>
      <a class="{'on' if code=='en' else ''}" href="{p}en/">EN</a>
      <a class="{'on' if code=='zh' else ''}" href="{p}zh/">中文</a>
      <a class="{'on' if code=='ja' else ''}" href="{p}ja/">日本語</a>
    </span>
    <button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>
  </span>
</div></div>

<header class="wrap">
  <div class="hero">
    <div class="hero-copy">
      <p class="kicker">{esc(d["kicker"])}</p>
      <h1>{d["h1"]}</h1>
      <p class="lede">{esc(d["lede"])}</p>
    </div>
    <dl class="hero-meta">{meta}</dl>
  </div>
</header>

<div class="wrap">
<div class="shell">
<aside class="toc" aria-label="Contents">
  <div class="toc-title">{esc(d["tocname"])}</div>
  {toc}
</aside>
<main>
{sections}
</main>
</div>
</div>

<footer><div class="wrap">
  <div>{d["footer_left"]}</div>
  <div>{d["footer_right"]}</div>
</div></footer>
<script>window.LANG='{code}';</script>
<script src="{p}assets/theme.js" defer></script>
</body>
</html>'''
    return head + body


def main():
    for code in ORDER:
        out = BASE / DIRS[code] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build_page(code), encoding="utf-8")
        print("wrote", out)


if __name__ == "__main__":
    main()
