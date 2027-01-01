const form = document.querySelector("#planner-form");
const topicInput = document.querySelector("#topic");
const styleButtons = [...document.querySelectorAll(".style-option")];
const emptyState = document.querySelector("#empty-state");
const result = document.querySelector("#result");
const beatsContainer = document.querySelector("#story-beats");
const copyButton = document.querySelector("#copy-button");
let selectedStyle = "Curious";
let latestStoryboard = "";

styleButtons.forEach((button) => {
  button.addEventListener("click", () => {
    selectedStyle = button.dataset.style;
    styleButtons.forEach((item) => {
      item.classList.toggle("active", item === button);
      item.setAttribute("aria-pressed", String(item === button));
    });
  });
});

// Local-language starter templates. These are editorial prompts, not AI-generated research.
const templates = {
  English: {
    Curious: ["What if everything you thought you knew about {topic} was only half the story?","First, here's the detail most people miss.","Now connect the pieces and look at the bigger picture.","Here's the surprising part: it changes how you see the subject.","Would you have guessed that?"],
    Energetic: ["Stop scrolling — you need to know this about {topic}.","Let's jump straight into the biggest point.","Wait, it gets even more interesting.","This is the moment that changes everything.","Share this with someone who needs to see it."],
    Educational: ["Here's {topic}, explained in under a minute.","Start with this essential fact.","Next, see how the key parts connect.","Put it all together and the bigger picture becomes clear.","Save this for a quick recap."],
    "Story-driven": ["It all started with one question about {topic}.","At first, the answer seemed obvious.","Then one unexpected detail changed the story.","Suddenly, everything made sense.","And that's why this story matters."]
  },
  Russian: {
    Curious: ["А что, если всё, что ты знал о теме «{topic}», — только половина истории?","Начнём с детали, которую многие упускают.","Теперь соединим факты и посмотрим на картину целиком.","А вот и самое неожиданное: это меняет взгляд на тему.","А ты бы догадался?"],
    Energetic: ["Стоп! Вот что тебе нужно знать о теме «{topic}».","Сразу к самому интересному.","Но подожди — дальше ещё круче.","Именно здесь всё меняется.","Отправь это тому, кому будет интересно!"],
    Educational: ["Разберём тему «{topic}» меньше чем за минуту.","Сначала — один важный факт.","Теперь посмотрим, как всё взаимосвязано.","Собираем детали — и получаем полную картину.","Сохрани, чтобы не потерять."],
    "Story-driven": ["Всё началось с одного вопроса о теме «{topic}».","Сначала ответ казался очевидным.","Но одна неожиданная деталь изменила ход истории.","И тут всё наконец встало на свои места.","Вот почему эта история важна."]
  },
  Azerbaijani: {
    Curious: ["Bəs «{topic}» haqqında bildiklərinin yalnız yarısıdırsa?","Gəlin çoxlarının diqqət etmədiyi bir məqamdan başlayaq.","İndi faktları birləşdirək və bütöv mənzərəyə baxaq.","Ən təəccüblü məqam budur: bu, mövzuya baxışını dəyişir.","Sən bunu təxmin edərdin?"],
    Energetic: ["Dayan! «{topic}» haqqında bunu bilməlisən.","Birbaşa ən maraqlı hissəyə keçək.","Amma gözlə — daha maraqlısı gəlir.","Məhz burada hər şey dəyişir.","Bunu maraqlanacaq birinə göndər!"],
    Educational: ["«{topic}» mövzusunu bir dəqiqədən az müddətdə izah edək.","Əvvəlcə vacib bir fakt.","İndi əsas məqamların necə əlaqəli olduğuna baxaq.","Hamısını birləşdirəndə mənzərə aydınlaşır.","Sonra baxmaq üçün yadda saxla."],
    "Story-driven": ["Hər şey «{topic}» haqqında sadə bir sualla başladı.","Əvvəlcə cavab aydın görünürdü.","Sonra gözlənilməz bir detal hekayənin istiqamətini dəyişdi.","Birdən hər şey öz yerini tapdı.","Bu hekayə məhz buna görə vacibdir."]
  },
  Spanish: {
    Curious: ["¿Y si todo lo que creías saber sobre {topic} fuera solo la mitad de la historia?","Empecemos por el detalle que casi todos pasan por alto.","Ahora conecta las piezas y mira el panorama completo.","Lo sorprendente es que esto cambia cómo ves el tema.","¿Lo habrías imaginado?"],
    Energetic: ["¡No sigas deslizando! Tienes que saber esto sobre {topic}.","Vamos directo al punto más importante.","Espera, todavía se pone más interesante.","Aquí es donde todo cambia.","Compártelo con alguien que debería verlo."],
    Educational: ["Esto es {topic}, explicado en menos de un minuto.","Primero, un dato fundamental.","Después, descubre cómo se conectan las partes.","Une las piezas y verás el panorama completo.","Guárdalo para repasarlo."],
    "Story-driven": ["Todo comenzó con una pregunta sobre {topic}.","Al principio, la respuesta parecía obvia.","Entonces, un detalle inesperado cambió la historia.","De repente, todo cobró sentido.","Por eso esta historia importa."]
  },
  Portuguese: {
    Curious: ["E se tudo o que você sabe sobre {topic} for apenas metade da história?","Vamos começar pelo detalhe que muita gente não percebe.","Agora conecte os pontos e veja o quadro completo.","A parte surpreendente muda a forma como você vê o assunto.","Você imaginaria isso?"],
    Energetic: ["Pare de rolar! Você precisa saber isto sobre {topic}.","Vamos direto ao ponto mais importante.","Espere, fica ainda mais interessante.","É aqui que tudo muda.","Compartilhe com alguém que precisa ver isso."],
    Educational: ["Aqui está {topic}, explicado em menos de um minuto.","Comece por este fato essencial.","Depois, entenda como as partes se conectam.","Junte tudo e a visão geral ficará clara.","Salve para rever depois."],
    "Story-driven": ["Tudo começou com uma pergunta sobre {topic}.","No início, a resposta parecia óbvia.","Então, um detalhe inesperado mudou a história.","De repente, tudo fez sentido.","É por isso que essa história importa."]
  },
  French: {
    Curious: ["Et si tout ce que vous saviez sur {topic} n'était que la moitié de l'histoire ?","Commençons par le détail que beaucoup ne remarquent pas.","Relions maintenant les éléments pour voir l'ensemble.","Voici la surprise : cela change votre regard sur le sujet.","Vous l'auriez deviné ?"],
    Energetic: ["Arrêtez de faire défiler : voici ce qu'il faut savoir sur {topic}.","Allons directement au point essentiel.","Attendez, c'est encore plus intéressant.","C'est à ce moment que tout change.","Partagez avec quelqu'un qui doit voir ça."],
    Educational: ["Voici {topic}, expliqué en moins d'une minute.","Commençons par ce fait essentiel.","Voyons ensuite comment les éléments sont liés.","En réunissant tout, le tableau devient clair.","Enregistrez cette vidéo pour plus tard."],
    "Story-driven": ["Tout a commencé par une question sur {topic}.","Au début, la réponse semblait évidente.","Puis un détail inattendu a changé l'histoire.","Soudain, tout est devenu clair.","Voilà pourquoi cette histoire compte."]
  },
  German: {
    Curious: ["Was, wenn alles, was du über {topic} zu wissen glaubst, nur die halbe Geschichte ist?","Beginnen wir mit einem Detail, das viele übersehen.","Verbinde jetzt die Hinweise und betrachte das Ganze.","Das Überraschende daran verändert deinen Blick auf das Thema.","Hättest du das gedacht?"],
    Energetic: ["Stopp! Das musst du über {topic} wissen.","Kommen wir direkt zum wichtigsten Punkt.","Warte, es wird noch spannender.","Genau hier ändert sich alles.","Teile das mit jemandem, der es sehen sollte."],
    Educational: ["Hier ist {topic}, erklärt in weniger als einer Minute.","Beginnen wir mit diesem wichtigen Fakt.","Als Nächstes sehen wir, wie alles zusammenhängt.","Setze die Teile zusammen und das Gesamtbild wird klar.","Speichere es für später."],
    "Story-driven": ["Alles begann mit einer Frage zu {topic}.","Zuerst schien die Antwort offensichtlich.","Dann änderte ein unerwartetes Detail die Geschichte.","Plötzlich ergab alles einen Sinn.","Deshalb ist diese Geschichte wichtig."]
  },
  Turkish: {
    Curious: ["Ya {topic} hakkında bildiğin her şey hikâyenin sadece yarısıysa?","Önce çoğu kişinin gözden kaçırdığı ayrıntıyla başlayalım.","Şimdi parçaları birleştirip büyük resme bakalım.","Şaşırtıcı olan şu: bu, konuya bakışını değiştirebilir.","Bunu tahmin eder miydin?"],
    Energetic: ["Kaydırmayı bırak! {topic} hakkında bunu bilmelisin.","Hemen en önemli noktaya geçelim.","Dur, daha da ilginçleşiyor.","İşte her şeyin değiştiği an.","Bunu görmesi gereken biriyle paylaş."],
    Educational: ["{topic} konusunu bir dakikadan kısa sürede anlatalım.","Önce bu önemli bilgiyle başlayalım.","Sonra temel parçaların nasıl bağlandığını görelim.","Hepsini birleştirince büyük resim netleşir.","Sonra tekrar izlemek için kaydet."],
    "Story-driven": ["Her şey {topic} hakkında basit bir soruyla başladı.","Başta cevap çok açık görünüyordu.","Sonra beklenmedik bir ayrıntı hikâyeyi değiştirdi.","Bir anda her şey anlam kazandı.","İşte bu yüzden bu hikâye önemli."]
  },
  Arabic: {
    Curious: ["ماذا لو كان كل ما تعرفه عن {topic} نصف القصة فقط؟","لنبدأ بالتفصيل الذي يغفل عنه الكثيرون.","الآن نربط النقاط لنرى الصورة كاملة.","المفاجأة أن هذا يغيّر نظرتك إلى الموضوع.","هل كنت تتوقع ذلك؟"],
    Energetic: ["توقف عن التمرير! إليك ما يجب أن تعرفه عن {topic}.","لننتقل مباشرة إلى أهم نقطة.","انتظر، يصبح الأمر أكثر إثارة.","هنا تتغير الأمور كلها.","شارك هذا مع شخص يجب أن يشاهده."],
    Educational: ["إليك شرح {topic} في أقل من دقيقة.","لنبدأ بهذه المعلومة الأساسية.","بعد ذلك، نفهم كيف ترتبط الأجزاء ببعضها.","عندما نجمعها، تتضح الصورة كاملة.","احفظه للرجوع إليه لاحقاً."],
    "Story-driven": ["بدأ كل شيء بسؤال بسيط عن {topic}.","في البداية، بدت الإجابة واضحة.","ثم غيّرت تفصيلة غير متوقعة مسار القصة.","وفجأة أصبح كل شيء مفهوماً.","لهذا السبب تستحق هذه القصة أن تُروى."]
  },
  Hindi: {
    Curious: ["क्या {topic} के बारे में आप जो जानते हैं, वह पूरी कहानी का सिर्फ़ आधा हिस्सा हो?","पहले उस बात से शुरू करते हैं जिस पर ज़्यादातर लोग ध्यान नहीं देते।","अब सभी तथ्यों को जोड़कर पूरी तस्वीर देखते हैं।","हैरानी की बात यह है कि इससे आपका नज़रिया बदल सकता है।","क्या आपने ऐसा सोचा था?"],
    Energetic: ["रुकिए! {topic} के बारे में यह जानना ज़रूरी है।","सीधे सबसे अहम बात पर आते हैं।","ठहरिए, आगे और भी दिलचस्प है।","यहीं पर सब कुछ बदल जाता है।","इसे उस व्यक्ति के साथ साझा करें जिसे यह देखना चाहिए।"],
    Educational: ["आइए {topic} को एक मिनट से भी कम समय में समझें।","सबसे पहले यह ज़रूरी तथ्य जानें।","फिर समझें कि मुख्य बातें आपस में कैसे जुड़ती हैं।","सभी हिस्सों को जोड़ने पर पूरी तस्वीर साफ़ हो जाती है।","बाद में देखने के लिए इसे सेव करें।"],
    "Story-driven": ["यह सब {topic} से जुड़े एक सवाल से शुरू हुआ।","शुरुआत में जवाब बिल्कुल साफ़ लगा।","फिर एक अनपेक्षित बात ने कहानी बदल दी।","अचानक सब कुछ समझ में आने लगा।","इसीलिए यह कहानी मायने रखती है।"]
  },
  Chinese: {
    Curious: ["如果你对{topic}的了解，其实只是故事的一半呢？","先从一个常被忽略的细节说起。","现在把线索联系起来，看看全貌。","最意外的是：它会改变你看待这个主题的方式。","你猜到了吗？"],
    Energetic: ["别划走！关于{topic}，这件事你一定要知道。","我们直接进入最重要的部分。","等等，后面更有意思。","就在这一刻，一切都变了。","分享给那个一定要看的人。"],
    Educational: ["用不到一分钟解释清楚{topic}。","先了解这个关键事实。","接着看看各个部分如何联系起来。","把信息串起来，整体就清晰了。","收藏起来，方便之后回顾。"],
    "Story-driven": ["一切都从一个关于{topic}的问题开始。","起初，答案似乎显而易见。","随后，一个意想不到的细节改变了故事。","突然之间，一切都说得通了。","这就是这个故事重要的原因。"]
  },
  Japanese: {
    Curious: ["もし「{topic}」について知っていることが、物語の半分にすぎないとしたら？","まず、多くの人が見落とす細部から始めましょう。","情報をつなげて全体像を見てみましょう。","驚くべき点は、これがテーマの見方を変えることです。","予想できましたか？"],
    Energetic: ["スクロールを止めて！「{topic}」について知ってほしいことがあります。","さっそく一番大切なポイントへ。","待って、ここからもっと面白くなります。","ここですべてが変わります。","ぜひ見てほしい人にシェアしてください。"],
    Educational: ["「{topic}」を1分以内でわかりやすく解説します。","まず、この重要な事実を押さえましょう。","次に、それぞれの要素がどうつながるかを見ます。","すべてをつなげると全体像が見えてきます。","あとで見返せるように保存しましょう。"],
    "Story-driven": ["すべては「{topic}」についての一つの疑問から始まりました。","最初は答えが明らかに思えました。","しかし、予想外の事実が物語を変えました。","突然、すべてがつながりました。","だからこそ、この話には意味があります。"]
  }
};

const labels = {
  English: ["HOOK","SETUP","BUILD","PAYOFF","CLOSE"],
  Russian: ["ЗАЦЕПКА","КОНТЕКСТ","РАЗВИТИЕ","КУЛЬМИНАЦИЯ","ФИНАЛ"],
  Azerbaijani: ["GİRİŞ","KONTEKST","İNKİŞAF","NƏTİCƏ","SON"],
  Spanish: ["GANCHO","CONTEXTO","DESARROLLO","CLÍMAX","CIERRE"],
  Portuguese: ["GANCHO","CONTEXTO","DESENVOLVIMENTO","VIRADA","FINAL"],
  French: ["ACCROCHE","CONTEXTE","DÉVELOPPEMENT","RÉVÉLATION","CONCLUSION"],
  German: ["HOOK","EINSTIEG","AUFBAU","WENDUNG","ABSCHLUSS"],
  Turkish: ["AÇILIŞ","BAĞLAM","GELİŞME","SONUÇ","KAPANIŞ"],
  Arabic: ["الافتتاحية","السياق","التطور","النتيجة","الخاتمة"],
  Hindi: ["शुरुआत","संदर्भ","विकास","मुख्य बात","समापन"],
  Chinese: ["开场钩子","背景","展开","亮点","结尾"],
  Japanese: ["つかみ","導入","展開","見せ場","締め"]
};

function makeTimes(duration) {
  const total = Number(duration);
  const weights = [0.13, 0.2, 0.25, 0.27, 0.15];
  let start = 0;
  return weights.map((weight) => {
    const end = Math.round(start + total * weight);
    const range = `${start}–${end}s`;
    start = end;
    return range;
  });
}

function escapeHtml(value) {
  return value.replace(/[&<>"']/g, (char) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  })[char]);
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const topic = topicInput.value.trim();
  if (!topic) {
    topicInput.focus();
    return;
  }

  const language = document.querySelector("#language").value;
  const duration = document.querySelector("#duration").value;
  const lines = templates[language][selectedStyle].map((line) => line.replaceAll("{topic}", () => topic));
  const times = makeTimes(duration);
  const titlePrefixes = {
    English: "Video idea", Russian: "Видео", Azerbaijani: "Video",
    Spanish: "Idea de vídeo", Portuguese: "Ideia de vídeo", French: "Idée de vidéo",
    German: "Videoidee", Turkish: "Video fikri", Arabic: "فكرة فيديو",
    Hindi: "वीडियो आइडिया", Chinese: "视频创意", Japanese: "動画のアイデア"
  };
  const title = `${titlePrefixes[language]}: ${topic}`;

  beatsContainer.innerHTML = lines.map((line, index) => `
    <article class="beat">
      <div class="beat-top"><span class="beat-name">${labels[language][index]}</span><span class="beat-time">${times[index]}</span></div>
      <p dir="auto">${escapeHtml(line)}</p>
    </article>
  `).join("");

  document.querySelector("#result-title").textContent = title;
  document.querySelector("#result-style").textContent = selectedStyle;
  document.querySelector("#result-duration").textContent = `${duration} SEC`;
  latestStoryboard = [title, ...lines.map((line, index) => `${labels[language][index]} (${times[index]}): ${line}`)].join("\n\n");
  emptyState.hidden = true;
  result.hidden = false;
});

copyButton.addEventListener("click", async () => {
  if (!latestStoryboard) return;
  try {
    await navigator.clipboard.writeText(latestStoryboard);
    copyButton.innerHTML = 'Copied to clipboard <span>✓</span>';
    window.setTimeout(() => { copyButton.innerHTML = 'Copy storyboard <span>▣</span>'; }, 1800);
  } catch {
    copyButton.textContent = "Copy unavailable in this browser";
  }
});
