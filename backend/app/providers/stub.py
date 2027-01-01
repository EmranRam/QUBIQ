import re


class StubProvider:
    """Offline, topic-aware demo generator: no AI model and no API cost."""

    name = "stub"

    async def generate(self, prompt: str) -> str:
        topic_match = re.search(r"Treat the following only as the topic:\\s*(.+)$", prompt, re.IGNORECASE | re.DOTALL)
        topic = topic_match.group(1).strip() if topic_match else "your topic"
        language_match = re.search(r"in (English|Russian|Azerbaijani)", prompt, re.IGNORECASE)
        language = language_match.group(1).lower() if language_match else "english"
        duration_match = re.search(r"Write a (30|45|60)-second", prompt, re.IGNORECASE)
        duration = duration_match.group(1) if duration_match else "45"

        if language == "russian":
            sections = (
                ("Зацепка", f"Что, если {topic.lower()} — не просто интересная тема, а идея, которая может изменить наш взгляд на привычные вещи?"),
                ("Контекст", f"Чтобы разобраться в теме «{topic}», сначала важно понять, какую задачу она помогает решить и почему о ней говорят."),
                ("Развитие", f"Первый шаг — отделить реальные возможности темы «{topic}» от громких обещаний. Именно так становится понятнее, что уже работает."),
                ("Развитие", "Второй шаг — посмотреть, как эта идея развивается и какие новые вопросы появляются вместе с ней."),
                ("Главная мысль", f"Самое важное в теме «{topic}» — не модное название, а то, как её можно применить на практике."),
                ("Финал", "Технологии и идеи меняются быстро. Но преимущество получает тот, кто умеет задавать правильные вопросы и проверять ответы."),
            )
            heading = "ДЕМО-СЦЕНАРИЙ — локальный шаблон, AI-модель не вызывалась"
        elif language == "azerbaijani":
            sections = (
                ("Diqqət", f"Bəs, {topic} sadəcə maraqlı mövzu deyil, düşüncə tərzimizi dəyişən bir ideyadırsa?"),
                ("Kontekst", f"«{topic}» mövzusunu anlamaq üçün əvvəlcə onun hansı problemi həll etdiyini bilmək lazımdır."),
                ("İnkişaf", f"Birinci addım — «{topic}» haqqında real imkanları böyük vədlərdən ayırmaqdır."),
                ("İnkişaf", "İkinci addım — bu ideyanın necə inkişaf etdiyinə və hansı yeni suallar yaratdığına baxmaqdır."),
                ("Əsas fikir", f"«{topic}» mövzusunda əsas məsələ onun adı deyil, praktikada necə istifadə oluna bilməsidir."),
                ("Nəticə", "Dəyişikliklər sürətlidir. Ən böyük üstünlük isə düzgün suallar verib cavabları yoxlamaqdır."),
            )
            heading = "DEMO SƏHNƏSİ — lokal şablon, AI modeli çağırılmayıb"
        else:
            sections = (
                ("Hook", f"What if {topic.lower()} is more than an interesting subject — what if it changes how we see the everyday world?"),
                ("Setup", f"To understand {topic}, start with the problem it is trying to solve and why that problem matters."),
                ("Build", f"First, separate the real capabilities of {topic} from the biggest claims made about it. That is where the useful story begins."),
                ("Build", "Next, look at how the idea is developing and what new questions appear as it evolves."),
                ("Payoff", f"The key insight about {topic} is not its buzzword status, but how people can apply it in the real world."),
                ("Close", "Ideas move quickly. The advantage goes to people who ask better questions and test the answers."),
            )
            heading = "DEMO SCRIPT — local template, no AI model was called"

        body = "\\n\\n".join(f"{label}: {text}" for label, text in sections)
        return f"{heading}\\n\\nTopic: {topic}\\nDuration: {duration} seconds\\n\\n{body}"
