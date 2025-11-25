import logging
from typing import Tuple
import openai
from config import settings

# Настройка логирования
logger = logging.getLogger(__name__)

async def analyze_resume_match(
    resume_text: str, 
    vacancy_description: str, 
    vacancy_requirements: str
) -> Tuple[float, str]:
    """
    Анализирует соответствие резюме вакансии используя OpenAI API
    """
    
    # ЗАМЕНА PRINT НА LOGGING
    logger.info(f"Анализируем резюме: {len(resume_text)} символов")
    
    try:
        # ИНТЕГРАЦИЯ С OPENAI API (вместо random заглушки)
        client = openai.AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        
        response = await client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system", 
                    "content": "Ты HR-специалист. Проанализируй соответствие резюме и вакансии. Верни только число от 0 до 100 (процент соответствия) и краткое обоснование через '|'"
                },
                {
                    "role": "user",
                    "content": f"Резюме: {resume_text}\n\nВакансия: {vacancy_description}\n\nТребования: {vacancy_requirements}"
                }
            ],
            max_tokens=150,
            temperature=0.3
        )
        
        result = response.choices[0].message.content
        percentage_str, justification = result.split('|', 1)
        
        percentage = float(percentage_str.strip())
        
        logger.info(f"Анализ завершен: {percentage}% соответствия")
        return percentage, justification.strip()
        
    except Exception as e:
        logger.error(f"Ошибка при анализе резюме: {str(e)}")
        return 0.0, "Ошибка анализа"