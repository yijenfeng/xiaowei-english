# -*- coding: utf-8 -*-
# Paper A. Options are written correct-answer-first; build script shuffles them.
PAPER_A = {
"id": "A", "title": "模擬卷 A", "theme": "城市養蜂・平溪天燈・章魚的智慧・AI 藝術著作權・短影音",
"vocab": [
 {"q": "The singer's voice was so ____ that even people at the back of the stadium could hear every word clearly.", "o": ["distinct", "fragile", "humble", "vague"], "ex": "distinct 清楚的、明顯的。fragile 脆弱的；humble 謙虛的；vague 模糊的（意思相反）。"},
 {"q": "To ____ the risk of food poisoning, the restaurant requires all staff to wash their hands every thirty minutes.", "o": ["minimize", "maximize", "memorize", "modernize"], "ex": "minimize the risk 把風險降到最低。maximize 最大化（相反）；memorize 背誦；modernize 現代化。"},
 {"q": "The old bridge has been declared unsafe, and traffic will be ____ to a new route until repairs are completed.", "o": ["diverted", "inserted", "reflected", "converted"], "ex": "divert traffic 使車流改道。convert 轉換（形態），insert 插入，reflect 反射。"},
 {"q": "Many students find it hard to stay ____ during online classes, as games and social media are only a click away.", "o": ["focused", "scattered", "exhausted", "frightened"], "ex": "stay focused 保持專注。後半句說遊戲和社群一點就到 → 分心，所以「難以保持專注」。"},
 {"q": "The documentary offers a ____ look at the daily lives of fishermen, showing both the joys and the hardships of their work without hiding anything.", "o": ["candid", "hostile", "fragile", "reluctant"], "ex": "candid 坦率的、真實不修飾的；線索 without hiding anything。hostile 敵意的；reluctant 不情願的。"},
 {"q": "The company had to ____ thousands of phones after reports that their batteries could overheat and catch fire.", "o": ["recall", "remind", "reform", "repeat"], "ex": "recall 在這裡是「召回（瑕疵商品）」，是常見字的延伸用法。"},
 {"q": "Jenny's ____ to detail makes her an excellent editor; she never misses a spelling mistake.", "o": ["attention", "addition", "ambition", "admission"], "ex": "attention to detail 注重細節（固定搭配）。ambition 抱負；admission 入學許可。"},
 {"q": "The two countries signed an agreement to ____ their cooperation in renewable energy research.", "o": ["strengthen", "threaten", "loosen", "shorten"], "ex": "strengthen cooperation 加強合作。threaten 威脅；loosen 鬆開。"},
 {"q": "Visitors are asked not to feed the monkeys, because human food can make the animals ____ on people and lose their ability to find food in the wild.", "o": ["dependent", "independent", "innocent", "indifferent"], "ex": "be dependent on 依賴。independent 獨立（介系詞用 of，意思也相反）；indifferent 漠不關心。"},
 {"q": "The heavy rain did not ____ the fans' enthusiasm; thousands still showed up for the outdoor concert.", "o": ["dampen", "moisten", "soak", "drown"], "ex": "dampen 原義「弄濕」，引申為「使（熱情、興致）減弱」——常見字的冷門用法，學測愛考。"}
],
"cloze": [
 {"text": "In recent years, a growing number of city dwellers have taken up an unusual hobby: keeping bees on rooftops. At first glance, a crowded city may seem like the last place bees would {{11}}. However, urban areas often offer a surprising variety of flowers, from street trees to balcony gardens. {{12}}, cities are usually free of the chemical pesticides widely used on farms, which are a major threat to bee populations.\n\nRooftop beekeeping is not without its challenges. Neighbors may worry about being stung, and beekeepers must make sure their hives are placed {{13}} people do not walk by frequently. Some cities also require beekeepers to {{14}} their hives with local authorities. Still, supporters argue that the benefits far outweigh the risks. Besides producing honey, the bees help pollinate plants throughout the neighborhood, {{15}} community gardens produce more fruit and vegetables.",
  "qs": [
   {"o": ["thrive", "escape", "vanish", "retire"], "ex": "the last place bees would thrive 蜜蜂最不可能「茁壯」的地方；後句 However 轉折說城市其實有很多花。"},
   {"o": ["What's more", "In contrast", "Otherwise", "Nevertheless"], "ex": "前句講城市的好處（花多），本句再補一個好處（沒有農藥）→ 遞進 What's more。"},
   {"o": ["where", "which", "whether", "what"], "ex": "placed where people do not walk by 放在人不常經過的「地方」，where 引導副詞子句表地點。"},
   {"o": ["register", "reject", "replace", "remove"], "ex": "register ... with the authorities 向主管機關登記。"},
   {"o": ["helping", "help", "helped", "to help"], "ex": "逗號後接分詞構句表「結果」：…幫植物授粉，（因而）幫助社區菜園長出更多蔬果。"}
  ]},
 {"text": "Today, zippers can be found on almost everything, from jeans to suitcases. Yet this handy device took decades to {{16}}. In 1893, an American inventor named Whitcomb Judson introduced a \"clasp locker,\" a system of hooks designed to fasten shoes. Unfortunately, it often came open {{17}}, and few people were willing to buy it.\n\nIt was not until 1913 that Gideon Sundback, a Swedish-American engineer working for Judson's company, {{18}} a much more reliable design. His version used rows of small interlocking teeth, the same basic idea behind modern zippers. Even so, the device did not get its catchy name until 1923, when a rubber company used it on a line of boots and named them after the sound they made. Clothing makers were slow to {{19}} the new fastener, but by the 1930s it had begun to replace buttons on children's clothes, where it was promoted as a way to help kids dress {{20}}.",
  "qs": [
   {"o": ["catch on", "give in", "break down", "take after"], "ex": "catch on 流行起來。花了幾十年才流行；give in 讓步；take after 長得像。"},
   {"o": ["unexpectedly", "deliberately", "permanently", "gradually"], "ex": "常常「意外地」鬆開，所以沒人想買。deliberately 故意地。"},
   {"o": ["came up with", "put up with", "caught up with", "kept up with"], "ex": "come up with 想出（設計）。put up with 忍受；catch up with 趕上。"},
   {"o": ["adopt", "adapt", "adore", "adjust"], "ex": "adopt 採用（新做法）。adapt 適應／改編，形近易混。"},
   {"o": ["themselves", "one another", "them", "itself"], "ex": "dress themselves 自己穿衣服，主詞 kids 與受詞同一人 → 反身代名詞。"}
  ]}
],
"fill": {
 "text": "Every year during the Lantern Festival, thousands of visitors {{21}} to Pingxi, a small mountain town in northern Taiwan, to release sky lanterns into the night. Each lantern is made of thin paper stretched over a bamboo frame, with a small fuel source at the bottom. Before letting go, people write their wishes on the paper, hoping for good health, success in school, or a {{22}} marriage. As hundreds of glowing lanterns rise together, the sight is truly {{23}}.\n\nThe custom is said to date back more than a century, when villagers living in the remote hills used lanterns as {{24}} to tell family members that they were safe after bandits had passed. Over time, the practice lost its original purpose and became a {{25}} of hope and blessing.\n\nHowever, the tradition has also drawn {{26}}. What goes up must come down, and after the fire burns out, the lanterns fall into forests, rivers, and farmland. The {{27}} bamboo frames and wires can harm wildlife, and burning lanterns that land on dry grass may even cause fires. Local volunteers spend countless hours {{28}} the debris.\n\nIn response, the town has introduced a program that rewards residents for each lantern they collect, and some designers have developed lanterns made of {{29}} materials. Others suggest that visitors try \"digital lanterns\" projected on screens. Whether these solutions can {{30}} the tradition while protecting the environment remains to be seen.",
 "words": ["symbol", "flock", "leftover", "preserve", "breathtaking", "signals", "criticism", "biodegradable", "happy", "cleaning up"],
 "key": ["B", "I", "E", "F", "A", "G", "C", "J", "H", "D"],
 "ex": [
  "主詞 thousands of visitors 後缺複數動詞；flock to 成群湧向。",
  "a ____ marriage，缺形容詞修飾 marriage → happy。",
  "the sight is truly ____ 景象真是「令人屏息的」；happy 不能形容景象。",
  "used lanterns as ____ to tell...，當作「信號」通知家人平安 → signals（複數）。",
  "a ____ of hope，冠詞 a 後接單數名詞 → symbol 象徵。",
  "has drawn ____ 引來「批評」；後文全在講天燈的環境問題。",
  "The ____ bamboo frames，修飾名詞的形容詞 → leftover 殘留的。",
  "spend time + V-ing → cleaning up the debris 清理殘骸。",
  "lanterns made of ____ materials → biodegradable 可生物分解的，呼應環保。",
  "can ____ the tradition，助動詞後接原形動詞 → preserve 保存。"
 ]
},
"struct": {
 "text": "Almost everyone has put off an important task at some point, choosing to tidy a desk or scroll through videos instead of starting an assignment. Procrastination is often seen as a sign of laziness or poor time management. {{31}}\n\nAccording to psychologist Tim Pychyl and other researchers, procrastination is mainly a problem of managing emotions, not time. When a task makes us feel anxious, bored, or unsure of ourselves, avoiding it brings instant relief. {{32}} Unfortunately, the relief does not last. As the deadline approaches, the task looms even larger, and the stress returns stronger than before.\n\n{{33}} One is to break a large task into small, specific steps, such as \"write the first paragraph\" instead of \"finish the report.\" Small steps feel less threatening, so it becomes easier to begin. Another is to forgive oneself for past procrastination. One study found that students who forgave themselves for delaying their study for one exam procrastinated less before the next one.\n\nPerhaps the most useful lesson is that motivation often follows action, rather than the other way around. {{34}} So the next time you find yourself avoiding a task, try working on it for just five minutes. You may be surprised at how far you go.",
 "opts": [
  "Our brain treats this relief as a reward, so we are likely to repeat the behavior again and again.",
  "Recent research, however, suggests that the real cause lies elsewhere.",
  "Fortunately, there are several strategies that can help break this cycle.",
  "Many people wait to feel ready before starting, but the feeling of readiness usually comes only after they have begun.",
  "Teachers are therefore advised to give students more homework so that they will learn to manage their time."
 ],
 "key": ["B", "A", "C", "D"],
 "ex": [
  "前句說一般人認為拖延是懶惰；下一段開頭說其實是情緒問題 → (B) however 轉折「真正原因在別處」。",
  "前句講逃避帶來立即的解脫（relief），(A) 用 this relief 承接，說大腦把它當獎勵所以一再重複。",
  "後文 One is... Another is... 列舉方法 → (C) several strategies 當段落主題句。",
  "前句說「動機常跟在行動之後」，(D) 具體說明：準備好的感覺通常在開始之後才出現。",
  "(E) 多出的選項：文章沒有談到老師或作業量，與主旨無關。"
 ]
},
"reading": [
 {"html": "<p><b>Riverside Science Museum — Summer Night Program</b></p><p>Every Friday &amp; Saturday, July 5 – August 31, 6:00 p.m.–10:00 p.m.</p><p><b>Tickets:</b> Adult NT$350 / Child (6–17) NT$200 / Children under 6: Free<br>Members get 20% off. Groups of 10 or more: NT$200 per person (book 3 days in advance)</p><p><b>Highlights</b><br>• <i>Stargazing on the Roof</i> — 7:30–9:00 p.m., weather permitting. Limited to 40 people per session; sign up at the information desk upon arrival.<br>• <i>Robot Lab</i> — Build and program a mini robot (ages 10+, extra NT$100 for materials).<br>• <i>Glow Ocean Hall</i> — See light-producing sea creatures in a darkened gallery.</p><p><b>Notes:</b> Last entry at 9:00 p.m. Food and drinks are not allowed in exhibition halls. If a typhoon warning is issued, the program will be canceled and tickets fully refunded.</p>",
  "qs": [
   {"q": "Which of the following is true about Stargazing on the Roof?", "o": ["It may not take place if the weather is bad.", "It must be booked three days in advance.", "It is only open to children over 10.", "It costs an extra NT$100."], "ex": "weather permitting「天氣允許的話」→ 天氣不好可能取消。報名是到場後在服務台登記。"},
   {"q": "Mr. Lin, an adult, visits on a Friday night with his two children, aged 4 and 12. The 12-year-old wants to join the Robot Lab. How much will they pay in total?", "o": ["NT$550", "NT$650", "NT$750", "NT$900"], "a": "B", "ex": "成人 350＋4 歲免費＋12 歲兒童 200＋機器人材料費 100＝650。"},
   {"q": "According to the notice, which of the following is true?", "o": ["Visitors can get their money back if the program is canceled because of a typhoon warning.", "Visitors arriving at 9:30 p.m. can still enter the museum.", "Visitors may have snacks while watching the Glow Ocean Hall.", "Group tickets can be bought at the door on the same day."], "ex": "颱風警報取消會全額退費。最後入場 9:00；展廳禁止飲食；團體票需提前 3 天預訂。"}
  ]},
 {"text": "With three hearts, blue blood, and eight flexible arms, the octopus already seems like a creature from another planet. But what truly amazes scientists is its intelligence. Octopuses have been observed opening jars, escaping from tanks, and even carrying coconut shells around to use as portable shelters—a kind of tool use once thought to be limited to humans and a few other mammals and birds.\n\nWhat makes this intelligence remarkable is how different the octopus brain is from ours. An octopus has around 500 million neurons, a number similar to that of a dog. Yet about two-thirds of these neurons are located not in its head but in its arms. Each arm can taste, touch, and even make simple decisions on its own. In one sense, an octopus thinks with its whole body.\n\nThis unusual design puzzles researchers because octopuses live short, solitary lives. Most species survive only one or two years, and they receive no care from their parents. In animals like apes and dolphins, intelligence is thought to have developed partly to handle complex social lives over long life spans. The octopus suggests that there may be more than one path to a clever mind. For this reason, some scientists say that studying the octopus may be the closest we will come to meeting an intelligent alien.",
  "qs": [
   {"q": "What is the main idea of the passage?", "o": ["The octopus shows that intelligence can develop in very different ways.", "Octopuses are dangerous animals that often escape from aquariums.", "Octopuses learn most of their skills from their parents.", "Scientists are planning to search for aliens by studying octopuses."], "ex": "全文重點在章魚的智慧與人類、靈長類的發展路徑不同：there may be more than one path to a clever mind。"},
   {"q": "Which of the following is true about the octopus's neurons?", "o": ["Most of them are found in its arms.", "It has far more of them than a dog does.", "All of them are located in its head.", "They are used only to control movement."], "ex": "two-thirds ... in its arms 三分之二在腕足裡；數量和狗差不多。"},
   {"q": "Why does the author mention apes and dolphins in the third paragraph?", "o": ["To contrast the conditions under which their intelligence is believed to have developed with the octopus's life.", "To show that they are much smarter than octopuses.", "To prove that octopuses also live in complex social groups.", "To explain why octopuses live longer than other sea animals."], "ex": "猿和海豚的智慧被認為與長壽、複雜社交有關；章魚卻短命又獨居 → 對比。"}
  ]},
 {"text": "Today it is hard to imagine a rainy day in London without umbrellas. Yet in the mid-18th century, a man carrying an umbrella on the streets of the city was likely to be laughed at—or worse. At the time, umbrellas in England were considered accessories for women, used mainly to protect against the sun. A gentleman caught in the rain was expected to take a carriage or simply get wet.\n\nJonas Hanway, a traveler and businessman, refused to accept this. Having seen umbrellas used in Persia during his travels, he began carrying one around London in the 1750s. Passers-by shouted insults at him, and drivers of hackney coaches—the taxis of the day—were particularly hostile. They feared that if umbrellas became popular, fewer people would pay for rides on wet days. Some drivers reportedly even tried to run him over.\n\nHanway kept carrying his umbrella for some thirty years, and gradually others followed his example. By the time of his death in 1786, umbrellas had become a common sight among men in London. For a while, they were even known as \"Hanways.\" His story is a reminder that many things we now take for granted once required someone brave enough to look foolish.",
  "qs": [
   {"q": "Why were the coach drivers against umbrellas?", "o": ["They were afraid of losing income.", "They thought umbrellas frightened their horses.", "They believed only women should use umbrellas.", "Umbrellas caused traffic jams in the streets."], "ex": "fewer people would pay for rides on wet days → 怕雨天生意變少。"},
   {"q": "The word \"hostile\" in the second paragraph is closest in meaning to ____.", "o": ["unfriendly", "curious", "generous", "nervous"], "ex": "前文路人辱罵、後文有人想撞他 → hostile 敵意的＝unfriendly。"},
   {"q": "Which of the following best describes Jonas Hanway?", "o": ["Determined and willing to be laughed at for something he believed in.", "Shy and afraid of what others thought of him.", "Greedy and interested only in selling umbrellas.", "Careless about his own safety and health."], "ex": "被嘲笑仍堅持三十年；末句 brave enough to look foolish。"}
  ]},
 {"text": "In 2022, a picture called Théâtre D'opéra Spatial won first prize in the digital art category at the Colorado State Fair. The prize itself was small, but the news spread around the world, because the artist, Jason Allen, had created the image using an AI program called Midjourney. Some praised his creativity in writing the text instructions, or prompts, that guided the program; others accused him of cheating.\n\nThe controversy highlighted a question that courts and lawmakers are still struggling to answer: who, if anyone, owns a work produced by AI? In the United States, the Copyright Office has stated that copyright protects only works created by humans. When Allen applied to register his picture, his request was rejected because, in the office's view, the image was mainly the product of the machine rather than his own expression. Allen argued that he had revised his prompt more than 600 times, but the office was not persuaded.\n\nSupporters of stronger protection argue that writing prompts and selecting results require skill and judgment, much like photography, which was also once dismissed as a mere mechanical process. Critics respond that AI programs are trained on millions of images made by human artists, often without permission or payment. Giving copyright to AI outputs, they say, would reward the users of these tools while the original artists receive nothing.\n\nAs AI tools become more powerful, the debate is unlikely to end soon. What is clear is that our traditional ideas about creativity and ownership are being tested as never before.",
  "qs": [
   {"q": "Why did Allen's picture attract worldwide attention?", "o": ["It was created with an AI program.", "It won a very large cash prize.", "It was copied from another artist.", "It was sold for a record price."], "ex": "The prize itself was small, but... because ... using an AI program。"},
   {"q": "Why do supporters compare writing prompts to photography?", "o": ["To suggest that a tool that seems mechanical can still involve human creativity.", "To show that photography is no longer considered a form of art.", "To argue that photographers should also use AI programs.", "To prove that AI images are better than photographs."], "ex": "攝影當年也被視為只是機械過程，如今公認是藝術 → 類比提示詞也需要技巧與判斷。"},
   {"q": "Which statement would the critics most likely agree with?", "o": ["Artists whose works are used to train AI deserve recognition or payment.", "Writing prompts is as creative as painting by hand.", "The Copyright Office should register all AI-generated images.", "AI art will soon replace photography completely."], "ex": "批評者指出 AI 用人類作品訓練卻未付費，原創者什麼都拿不到。"}
  ]}
],
"mixed": {
 "text": "When Mia, a 17-year-old from Taichung, arrived at Camp Greenleaf last summer, the first thing she had to do was hand over her phone. For the next five days, she and forty other teenagers would live without screens. \"I felt naked,\" she recalls. \"I kept reaching for my pocket.\"\n\nDigital detox camps like Greenleaf have become increasingly popular as parents grow concerned about how much time their children spend online. Instead of texting and scrolling, campers hike, cook meals together, and write letters by hand. Every evening, they gather around a campfire to share stories—an activity that counselors say helps young people rebuild face-to-face communication skills.\n\nFor many campers, the first two days are the hardest. Some feel anxious about missing messages from friends; others simply do not know what to do with their hands. By the third day, however, most begin to relax. \"I started noticing things I'd never paid attention to, like birds singing in the morning,\" says Mia. Another camper, 16-year-old Leo, found that he slept better than he had in months.\n\nCritics point out that the effects of such camps may not last. Once campers return home, their old habits often return as well. Counselors agree that a five-day camp is no cure. Their goal, they say, is to show teenagers that life offline is possible—and to help them develop a healthier relationship with technology rather than reject it completely.",
 "q47": {"q": "請從文章中找出一個單詞（依文法需要做適當字形變化），填入空格：Instead of using screens, campers at Greenleaf spend their days ________, cooking meals together, and writing letters by hand.", "ans": ["hiking"], "ref": "hiking（原文 hike；spend time + V-ing，且和 cooking、writing 對稱）"},
 "q48": {"q": "請從文章中找出一個單詞（依文法需要做適當字形變化），填入空格：Leo reported that the quality of his ________ improved during the camp.", "ans": ["sleep"], "ref": "sleep（原文 slept；his 後面要名詞）"},
 "q49": {"q": "下列哪些敘述符合文章內容？（多選）", "o": ["Campers write letters by hand.", "Campers may use their phones for one hour a day.", "Most campers begin to relax by the third day.", "Parents visit the camp every evening.", "Counselors claim the camp can cure phone addiction for good.", "Some campers worry about missing their friends' messages."], "a": "ACF", "ex": "(B) 文中整整五天沒有螢幕；(D) 每晚是圍營火說故事；(E) 輔導員明說 a five-day camp is no cure。"},
 "q50": {"q": "Instead of rejecting technology completely, what do counselors hope campers will develop? 請從文章中找出一個名詞片語作答。", "ans": ["a healthier relationship with technology", "healthier relationship with technology", "a healthier relationship"], "ref": "a healthier relationship with technology"}
},
"trans": [
 {"zh": "許多青少年睡前習慣滑手機，卻沒有意識到螢幕的藍光可能會影響睡眠品質。", "ref": ["Many teenagers are in the habit of scrolling through their phones before bed, but they are not aware that the blue light from screens may affect the quality of their sleep.", "Many teens habitually use their phones before going to sleep, without realizing that blue light from the screen might affect their sleep quality."], "tips": "be in the habit of V-ing／be (un)aware that…／affect（動詞）vs. effect（名詞）。"},
 {"zh": "專家建議，與其完全放棄科技，我們不如學習如何更聰明地使用它。", "ref": ["Experts suggest that instead of giving up technology completely, we should learn how to use it more wisely.", "Experts suggest that rather than abandon technology entirely, we might as well learn to use it more wisely."], "tips": "instead of + V-ing／rather than + 原形；suggest that S (should) V；more wisely 是副詞比較級。"}
],
"essay": {
 "prompt": "下表是某高中針對 500 位學生所做的調查，顯示他們平日每天觀看短影音（如 Reels、Shorts、TikTok）的時間。請依據表格內容寫一篇英文作文，文長至少 120 個單詞。文分兩段：第一段描述表格所呈現的現象，並說明你認為造成此現象的可能原因；第二段說明短影音對你或你身邊同學的影響，並提出你認為適當使用短影音的方法。",
 "chart": [["不到 30 分鐘", 18], ["30 分鐘–1 小時", 27], ["1–2 小時", 33], ["2 小時以上", 22]],
 "chartTitle": "每天觀看短影音的時間（%，N＝500）",
 "tips": [
  "第一段先用一句話總結數據（超過一半的學生每天看一小時以上：33%＋22%＝55%），再挑 1–2 個數字佐證，不要逐項流水帳。",
  "原因寫 2 個就好，各給一個具體說明，例如：影片短、演算法推薦 → 一部接一部停不下來；課業壓力大，用來快速放鬆。",
  "第二段要有「個人或同學的實例」＋「具體可執行的方法」（設定 App 使用時間上限、寫作業時手機放別的房間、改用番茄鐘）。",
  "可用句型：According to the survey, more than half of the students…／It is no wonder that…／What is worse, …／Only by … can we …"
 ]
}
}
