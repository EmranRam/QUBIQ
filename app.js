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
    styleButtons.forEach((item) => item.classList.toggle("active", item === button));
  });
});

const templates = {
  English: {
    Curious: ["What if everything you thought you knew about {topic} was only half the story?","First, here's the detail most people miss.","Now look at what happens when you connect the pieces.","And here's the surprising part: the answer changes how you see the whole subject.","So, would you have guessed that?"],
    Energetic: ["Stop scrolling — you need to know this about {topic}.","Let's get straight to the first big point.","But wait, it gets even more interesting.","This is the moment that changes everything.","Send this to someone who needs to see it."],
    Educational: ["Here's {topic}, explained in under a minute.","Start with this essential fact.","Next, understand how the key parts connect.","Put it together and the bigger picture becomes clear.","Save this for a quick recap."],
    "Story-driven": ["It started with one simple question about {topic}.","At first, the answer seemed obvious.","Then one unexpected detail changed the direction.","Suddenly, the whole story made sense.","And that's why this story matters."]
  },
  Russian: {
    Curious: ["А что, если всё, что ты знал о теме «{topic}», — только половина истории?","Начнём с детали, которую многие упускают.","Теперь соединим факты и посмотрим на картину целиком.","А вот и самое неожиданное: это меняет весь взгляд на тему.","А ты бы догадался?"],
    Energetic: ["Стоп! Вот что тебе нужно знать о теме «{topic}».","Сразу к самому интересному.","Но подожди — дальше ещё круче.","Именно здесь всё меняется.","Отправь это тому, кому будет интересно!"],
    Educational: ["Разберём тему «{topic}» меньше чем за минуту.","Сначала — один важный факт.","Теперь посмотрим, как всё взаимосвязано.","Собираем детали — и получаем полную картину.","Сохрани, чтобы не потерять."],
    "Story-driven": ["Всё началось с одного вопроса о теме «{topic}».","Сначала ответ казался очевидным.","Но одна неожиданная деталь изменила ход истории.","И тут всё наконец встало на свои места.","Вот почему эта история важна."]
  },
  Azerbaijani: {
    Curious: ["Bəs «{topic}» haqqında bildiklərinin yalnız yarısıdırsa?","Gəlin çoxlarının diqqət etmədiyi bir məqamdan başlayaq.","İndi faktları birləşdirək və bütöv mənzərəyə baxaq.","Ən təəccüblü məqam isə budur: bu, mövzuya baxışını dəyişir.","Sən bunu təxmin edərdin?"],
    Energetic: ["Dayan! «{topic}» haqqında bunu bilməlisən.","Birbaşa ən maraqlı hissəyə keçək.","Amma gözlə — daha maraqlısı gəlir.","Məhz burada hər şey dəyişir.","Bunu maraqlanacaq birinə göndər!"],
    Educational: ["«{topic}» mövzusunu bir dəqiqədən az müddətdə izah edək.","Əvvəlcə vacib bir fakt.","İndi əsas məqamların necə əlaqəli olduğuna baxaq.","Hamısını birləşdirəndə mənzərə aydınlaşır.","Sonra baxmaq üçün yadda saxla."],
    "Story-driven": ["Hər şey «{topic}» haqqında sadə bir sualla başladı.","Əvvəlcə cavab aydın görünürdü.","Sonra gözlənilməz bir detal hekayənin istiqamətini dəyişdi.","Birdən hər şey öz yerini tapdı.","Bu hekayə məhz buna görə vacibdir."]
  }
};

const labels = {
  English: ["HOOK","SETUP","BUILD","PAYOFF","CLOSE"],
  Russian: ["ЗАЦЕПКА","КОНТЕКСТ","РАЗВИТИЕ","КУЛЬМИНАЦИЯ","ФИНАЛ"],
  Azerbaijani: ["GİRİŞ","KONTEKST","İNKİŞAF","NƏTİCƏ","SON"]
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
  const lines = templates[language][selectedStyle].map((line) => line.replaceAll("{topic}", topic));
  const times = makeTimes(duration);
  const title = language === "Russian" ? `Видео: ${topic}` : language === "Azerbaijani" ? `Video: ${topic}` : `Video idea: ${topic}`;

  beatsContainer.innerHTML = lines.map((line, index) => `
    <article class="beat">
      <div class="beat-top"><span class="beat-name">${labels[language][index]}</span><span class="beat-time">${times[index]}</span></div>
      <p>${escapeHtml(line)}</p>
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
