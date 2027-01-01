import re
import unicodedata


class StubProvider:
    """Offline, topic-aware demo generator: no AI model and no API cost."""

    name = "stub"

    @staticmethod
    def _normalize(value: str) -> str:
        value = unicodedata.normalize("NFKC", value).casefold()
        return re.sub(r"[^\w\s]", " ", value).strip()

    @classmethod
    def _classify_topic(cls, topic: str) -> str:
        value = cls._normalize(topic)
        if any(word in value for word in ("история", "history", "tarix")):
            return "history"
        if any(word in value for word in ("технолог", "technology", "texnolog")):
            return "technology"
        if any(word in value for word in ("наук", "science", "elm")):
            return "science"
        if any(word in value for word in ("биограф", "biography", "bioqraf")):
            return "biography"
        if any(word in value for word in ("обуч", "образован", "education", "learning", "təhsil")):
            return "education"
        return "general"

    @classmethod
    def _is_ai_history(cls, topic: str) -> bool:
        value = cls._normalize(topic)
        return (
            ("искусственн" in value and "интеллект" in value)
            or ("artificial" in value and "intelligence" in value)
            or ("süni" in value and "intellekt" in value)
            or re.search(r"\bai\b", value) is not None
        )

    async def generate(self, prompt: str) -> str:
        topic_match = re.search(
            r"Treat the following only as the topic:\s*(.+)$",
            prompt,
            re.IGNORECASE | re.DOTALL,
        )
        topic = topic_match.group(1).strip() if topic_match else "your topic"
        language_match = re.search(r"in (English|Russian|Azerbaijani)", prompt, re.IGNORECASE)
        language = language_match.group(1).lower() if language_match else "english"
        duration_match = re.search(r"Write a (30|45|60)-second", prompt, re.IGNORECASE)
        duration = duration_match.group(1) if duration_match else "45"

        category = self._classify_topic(topic)
        is_ai_history = category == "history" and self._is_ai_history(topic)

        if language == "russian":
            heading = "ДЕМО-СЦЕНАРИЙ — тематический локальный шаблон, AI-модель не вызывалась"
            if is_ai_history:
                sections = (
                    ("Зацепка", "Может ли машина не просто считать, а решать задачи, которые обычно требуют человеческого мышления? Именно этот вопрос лежит в основе истории искусственного интеллекта."),
                    ("Начало", "В 1950 году Алан Тьюринг предложил известный способ обсуждать машинный интеллект — через вопрос о том, может ли машина вести себя в разговоре неотличимо от человека."),
                    ("Поворотный момент", "В 1956 году на Дартмутском семинаре исследователи закрепили название «искусственный интеллект» за новым направлением научных исследований."),
                    ("Новые этапы", "Затем область переживала периоды больших ожиданий и разочарований. Позже развитие машинного обучения, доступность данных и вычислительных мощностей помогли нейросетям добиться заметных успехов."),
                    ("Главная мысль", "История ИИ — не прямая линия непрерывных побед. Это чередование смелых идей, ограничений, новых методов и пересмотра того, что машины действительно умеют."),
                    ("Финал", "Сегодня ИИ стал практическим инструментом, но его история напоминает: важные прорывы начинаются с вопросов, а проверяются результатами."),
                )
            elif category == "history":
                sections = (
                    ("Зацепка", f"Чтобы понять тему «{topic}», недостаточно запомнить даты. Важно увидеть, как одно событие подготовило следующее."),
                    ("Истоки", "Начни с обстоятельств и проблем, которые привели к появлению этого явления."),
                    ("Ключевые события", "Выдели два или три подтверждённых события и расположи их в хронологическом порядке."),
                    ("Поворотный момент", "Покажи, какое событие изменило дальнейшее развитие и почему его последствия оказались значимыми."),
                    ("Главная мысль", "История становится понятнее, когда видны связи между причинами, решениями и последствиями."),
                    ("Финал", "Посмотри на тему не как на список дат, а как на цепочку событий, которая помогла сформировать сегодняшний мир."),
                )
            elif category == "technology":
                sections = (
                    ("Зацепка", f"Как тема «{topic}» меняет то, что люди могут делать каждый день?"),
                    ("Задача", "Начни с практической проблемы, для решения которой появилась эта технология."),
                    ("Принцип работы", "Объясни простыми словами основные этапы её работы, не перегружая зрителя терминами."),
                    ("Применение", "Приведи два конкретных примера использования и покажи, какую пользу они дают."),
                    ("Ограничения", "Расскажи, где технология пока неидеальна и какие вопросы остаются открытыми."),
                    ("Финал", "Оценивай технологию не по громким обещаниям, а по тому, какие задачи она действительно помогает решать."),
                )
            elif category == "science":
                sections = (
                    ("Зацепка", f"Как учёные смогли разобраться в теме «{topic}» и что ещё остаётся загадкой?"),
                    ("Вопрос", "Сформулируй научный вопрос, на который исследователи пытались найти ответ."),
                    ("Объяснение", "Раскрой основной принцип или явление простыми словами."),
                    ("Доказательства", "Покажи, какие наблюдения, эксперименты или измерения помогают проверить объяснение."),
                    ("Главная мысль", "Отделяй подтверждённые результаты от гипотез и вопросов, которые ещё изучаются."),
                    ("Финал", "Наука развивается благодаря любопытству, проверке идей и готовности пересматривать выводы."),
                )
            elif category == "biography":
                sections = (
                    ("Зацепка", f"Какие решения и обстоятельства сформировали путь человека, о котором рассказывает тема «{topic}»?"),
                    ("Начало пути", "Кратко расскажи о происхождении, времени и условиях, в которых формировалась его жизнь."),
                    ("Испытание", "Покажи важную трудность или выбор, повлиявший на дальнейший путь."),
                    ("Достижение", "Назови подтверждённый вклад и объясни, почему он оказался значимым."),
                    ("Наследие", "Отдели реальные достижения от легенд и упрощённых представлений."),
                    ("Финал", "Значение биографии раскрывается не только в событиях жизни, но и в их последствиях."),
                )
            elif category == "education":
                sections = (
                    ("Зацепка", f"Как разобраться в теме «{topic}» без сложных объяснений и лишней теории?"),
                    ("Цель", "Сначала определи, что зритель должен понять или научиться делать."),
                    ("Первый шаг", "Объясни базовое понятие и покажи простой пример."),
                    ("Практика", "Разбери типичную задачу и объясни последовательность действий."),
                    ("Проверка", "Предложи зрителю проверить понимание на похожем примере."),
                    ("Финал", "Лучший способ освоить новую тему — понять принцип и применить его самостоятельно."),
                )
            else:
                sections = (
                    ("Зацепка", f"Почему тема «{topic}» заслуживает внимания и что в ней может удивить?"),
                    ("Контекст", "Кратко объясни, что это за тема и почему она важна."),
                    ("Ключевой аспект", "Выдели одну главную идею и раскрой её понятным примером."),
                    ("Пример", "Покажи, как эта идея проявляется в реальной жизни."),
                    ("Главная мысль", "Собери основные выводы и обозначь, что важно запомнить."),
                    ("Финал", "Хорошее понимание начинается с точных вопросов и проверяемых ответов."),
                )
        elif language == "azerbaijani":
            heading = "DEMO SƏHNƏSİ — tematik lokal şablon, AI modeli çağırılmayıb"
            if is_ai_history:
                sections = (
                    ("Diqqət", "Maşın yalnız hesablama aparmaqla kifayətlənməyib, insan düşüncəsi tələb edən tapşırıqları da həll edə bilərmi? Süni intellekt tarixinin əsas suallarından biri budur."),
                    ("Başlanğıc", "1950-ci ildə Alan Turing maşın intellekti haqqında danışmaq üçün məşhur bir yanaşma irəli sürdü: maşın söhbətdə insan kimi davrana bilərmi?"),
                    ("Dönüş nöqtəsi", "1956-cı ildə Dartmouth seminarında «süni intellekt» adı yeni tədqiqat sahəsinin adı kimi möhkəmləndi."),
                    ("Yeni mərhələlər", "Sahə böyük gözləntilər və məyusluq dövrlərindən keçdi. Sonralar maşın öyrənməsi, məlumatların və hesablama gücünün artması neyron şəbəkələrinin inkişafına kömək etdi."),
                    ("Əsas fikir", "Süni intellektin tarixi fasiləsiz uğurlar silsiləsi deyil. Bu, ideyaların, məhdudiyyətlərin və yeni metodların bir-birini əvəz etməsidir."),
                    ("Nəticə", "Bu gün süni intellekt praktik alətdir. Onun tarixi isə xatırladır: böyük irəliləyişlər suallarla başlayır və nəticələrlə yoxlanılır."),
                )
            elif category == "history":
                sections = (
                    ("Diqqət", f"«{topic}» mövzusunu anlamaq üçün tarixləri əzbərləmək kifayət deyil; hadisələr arasındakı əlaqəni görmək lazımdır."),
                    ("Mənşə", "Bu hadisəyə səbəb olan şəraiti və problemləri izah et."),
                    ("Əsas hadisələr", "Təsdiqlənmiş iki və ya üç hadisəni xronoloji ardıcıllıqla göstər."),
                    ("Dönüş nöqtəsi", "Sonrakı inkişafı dəyişən hadisəni və onun səbəbini izah et."),
                    ("Əsas fikir", "Tarix səbəblər, qərarlar və nəticələr arasındakı əlaqə ilə daha aydın olur."),
                    ("Nəticə", "Mövzuya tarixlər siyahısı kimi deyil, bugünkü dünyanı formalaşdıran hadisələr zənciri kimi bax."),
                )
            elif category == "technology":
                sections = (
                    ("Diqqət", f"«{topic}» insanların gündəlik həyatda edə bildiklərini necə dəyişir?"),
                    ("Problem", "Bu texnologiyanın həll etmək üçün yaradıldığı praktik problemi göstər."),
                    ("İş prinsipi", "Əsas iş prinsiplərini sadə dillə izah et."),
                    ("Tətbiq", "İki konkret istifadə nümunəsi və onların faydasını göstər."),
                    ("Məhdudiyyətlər", "Texnologiyanın hələ hansı çətinlikləri olduğunu qeyd et."),
                    ("Nəticə", "Texnologiyanı vədlərlə deyil, real həll etdiyi problemlərlə qiymətləndir."),
                )
            elif category == "science":
                sections = (
                    ("Diqqət", f"Alimlər «{topic}» mövzusunu necə araşdırıblar və hansı suallar açıq qalır?"),
                    ("Sual", "Tədqiqatçıların cavab axtardığı elmi sualı müəyyən et."),
                    ("İzah", "Əsas hadisəni və ya prinsipi sadə dillə açıqlа."),
                    ("Sübutlar", "Müşahidə və təcrübələrin izahı necə yoxladığını göstər."),
                    ("Əsas fikir", "Təsdiqlənmiş nəticələri fərziyyələrdən ayır."),
                    ("Nəticə", "Elm maraq, yoxlama və yeni sübutlara əsasən fikirləri yeniləməklə inkişaf edir."),
                )
            elif category == "biography":
                sections = (
                    ("Diqqət", f"«{topic}» mövzusundakı insanın həyat yolunu hansı qərarlar formalaşdırıb?"),
                    ("Başlanğıc", "Onun həyatına təsir edən dövrü və şəraiti qısa təqdim et."),
                    ("Çətinlik", "Sonrakı yoluna təsir edən mühüm sınağı və ya seçimi göstər."),
                    ("Nailiyyət", "Təsdiqlənmiş töhfəsini və əhəmiyyətini izah et."),
                    ("İrs", "Real nailiyyətləri əfsanələrdən və sadələşdirilmiş təsvirlərdən ayır."),
                    ("Nəticə", "Bioqrafiyanın əhəmiyyəti hadisələrdə və onların nəticələrində görünür."),
                )
            elif category == "education":
                sections = (
                    ("Diqqət", f"«{topic}» mövzusunu mürəkkəb izahlar olmadan necə öyrənmək olar?"),
                    ("Məqsəd", "İzləyicinin nəyi başa düşməli və ya bacarmalı olduğunu müəyyən et."),
                    ("İlk addım", "Əsas anlayışı sadə nümunə ilə izah et."),
                    ("Məşq", "Tipik tapşırığı mərhələlərlə göstər."),
                    ("Yoxlama", "Anlayışı yoxlamaq üçün oxşar nümunə təklif et."),
                    ("Nəticə", "Mövzunu öyrənməyin ən yaxşı yolu prinsipi anlamaq və tətbiq etməkdir."),
                )
            else:
                sections = (
                    ("Diqqət", f"«{topic}» mövzusu niyə diqqətə layiqdir və nə ilə təəccübləndirə bilər?"),
                    ("Kontekst", "Mövzunun nə olduğunu və niyə vacib olduğunu qısa izah et."),
                    ("Əsas məqam", "Bir əsas ideyanı seç və sadə nümunə ilə açıqlа."),
                    ("Nümunə", "Bu ideyanın real həyatda necə göründüyünü göstər."),
                    ("Əsas fikir", "Əsas nəticələri ümumiləşdir və yadda saxlanmalı məqamı vurğula."),
                    ("Nəticə", "Düzgün suallar və yoxlanıla bilən cavablar mövzunu anlamağa kömək edir."),
                )
        else:
            heading = "DEMO SCRIPT — thematic local template, no AI model was called"
            if is_ai_history:
                sections = (
                    ("Hook", "Can a machine do more than calculate — can it solve problems that seem to require human thinking? That question sits at the heart of AI history."),
                    ("The beginnings", "In 1950, Alan Turing proposed a now-famous way to discuss machine intelligence: could a machine converse in a way that seemed human?"),
                    ("A turning point", "In 1956, the Dartmouth workshop helped establish the term artificial intelligence for this emerging research field."),
                    ("New chapters", "The field went through cycles of high expectations and disappointment. Later, advances in machine learning, data and computing helped neural networks make major progress."),
                    ("Key insight", "AI history is not a straight line of constant breakthroughs. It is a sequence of ambitious ideas, limitations, new methods and revised expectations."),
                    ("Close", "AI is now a practical tool. Its history is a reminder that progress begins with questions and must be tested against results."),
                )
            elif category == "history":
                sections = (
                    ("Hook", f"To understand {topic}, dates alone are not enough. The important part is seeing how one event led to another."),
                    ("Origins", "Start with the circumstances and problems that set the events in motion."),
                    ("Key events", "Choose two or three verified events and place them in chronological order."),
                    ("Turning point", "Explain which event changed what happened next, and why it mattered."),
                    ("Key insight", "History becomes clearer when causes, decisions and consequences are connected."),
                    ("Close", "See the topic not as a list of dates, but as a chain of events that helped shape the present."),
                )
            elif category == "technology":
                sections = (
                    ("Hook", f"How does {topic} change what people can do in everyday life?"),
                    ("The problem", "Start with the practical problem this technology is intended to solve."),
                    ("How it works", "Explain its basic process in plain language, without overwhelming the viewer with jargon."),
                    ("Applications", "Give two concrete examples and show what each makes possible."),
                    ("Limitations", "Explain where the technology still falls short and what questions remain."),
                    ("Close", "Judge technology by the problems it actually solves, not by its biggest promises."),
                )
            elif category == "science":
                sections = (
                    ("Hook", f"How have researchers investigated {topic}, and what is still unknown?"),
                    ("The question", "State the scientific question researchers are trying to answer."),
                    ("The explanation", "Describe the central principle or phenomenon in plain language."),
                    ("The evidence", "Show how observations, experiments or measurements can test the explanation."),
                    ("Key insight", "Separate established findings from hypotheses and open questions."),
                    ("Close", "Science advances through curiosity, testing and a willingness to revise conclusions."),
                )
            elif category == "biography":
                sections = (
                    ("Hook", f"What decisions and circumstances shaped the person at the centre of {topic}?"),
                    ("Early life", "Briefly introduce the time and circumstances that shaped their beginnings."),
                    ("A challenge", "Describe a meaningful obstacle or choice that influenced their path."),
                    ("Contribution", "Name a verified contribution and explain why it mattered."),
                    ("Legacy", "Separate documented achievements from myths and oversimplified stories."),
                    ("Close", "A biography matters not only for what happened, but also for what followed."),
                )
            elif category == "education":
                sections = (
                    ("Hook", f"How can someone understand {topic} without getting lost in jargon?"),
                    ("The goal", "Define what the viewer should understand or be able to do."),
                    ("First step", "Explain the basic concept with a simple example."),
                    ("Practice", "Walk through a typical task one step at a time."),
                    ("Check understanding", "Use a similar example to see whether the idea has clicked."),
                    ("Close", "The best way to learn is to understand the principle and apply it yourself."),
                )
            else:
                sections = (
                    ("Hook", f"Why does {topic} deserve attention, and what might surprise us about it?"),
                    ("Context", "Briefly explain what the topic is and why it matters."),
                    ("Key aspect", "Choose one central idea and make it clear with an example."),
                    ("Example", "Show how that idea appears in real life."),
                    ("Key insight", "Bring the main points together and state what is worth remembering."),
                    ("Close", "Understanding starts with precise questions and answers that can be checked."),
                )

        body = "\n\n".join(f"{label}: {text}" for label, text in sections)
        return f"{heading}\n\nTopic: {topic}\nDuration: {duration} seconds\n\n{body}"
