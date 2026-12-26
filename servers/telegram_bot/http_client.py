import httpx

def getClient(token):
    return httpx.AsyncClient(headers={
        "Authorization": f'Bearer {token}',
        "Content-Type": "application/json"
    })

async def getJoke(client: httpx.AsyncClient, model, language, message):
    try:
        resp = await client.post("https://openrouter.ai/api/v1/chat/completions",
        json={
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": f'Ти використовуєшся у проєкті створеному для покращення безпеки дому поєднанням камер, що крутяться і слідкують за злодієм (якщо він попадає в кадр) та телеграм бота для надсилання власнику житла та камер повідомлень про проникнення і відео цього моменту. Ця твоя відповідь надішлеться власнику лише тоді, коли все добре, камери працюють а власник щось написав боту. Твоя задача відповісти на його повідомлення (якщо воно має сенс) легким, заспокоюючим жартом на 1-3 речення, якщо його повідомлення сенсу немає, просто придумай якийсь жарт. Жарт має стосуватись контексту проєкту, не бути злим, не використовуй жодного форматування окрім "*слово*" для головних слів (мають бути в кожному реченні мінімум по 1), використовуй смайлики. ПИШИ ЙОГО МОВОЮ {language}'
                },
                {
                    "role": "user",
                    "content": message
                }
            ]
        })
    except:
        return False

    return resp.json()["choices"][0]["message"]["content"]