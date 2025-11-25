from typing import Tuple
import random

# TODO: КРИТИЧНО! Это заглушка с random.randint() - не для production!
# Для реального проекта нужна интеграция с OpenAI API
# См. REVIEW.md секция "Критические проблемы" пункт 6
def analyze_resume_match(resume_text: str, vacancy_description: str, vacancy_requirements: str) -> Tuple[float, str]:
    """
    Заглушка для анализа резюме - возвращает реалистичный процент
    """
    # TODO: Заменить print() на logging
    print(f" Анализируем резюме: {len(resume_text)} символов")
    
   
    keywords = ["python", "fastapi", "sql", "docker", "postgresql", "git", "rest", "api"]
    resume_lower = resume_text.lower()
    
    
    matches = [kw for kw in keywords if kw in resume_lower]
    base_percentage = min(95, len(matches) * 15)
    
    
    match_percentage = base_percentage + random.randint(-10, 15)
    match_percentage = max(5, min(95, match_percentage))
    
    analysis = f"Найдены ключевые навыки: {', '.join(matches)}. " if matches else "Ключевые навыки не найдены. "
    analysis += f"Общее соответствие: {match_percentage}%"
    
    print(f" Результат анализа: {match_percentage}%")
    
    return match_percentage, analysis

#
ai_service = type('obj', (object,), {
    'analyze_resume_match': analyze_resume_match
})()