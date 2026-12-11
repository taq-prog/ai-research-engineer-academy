# Anki-колода из квизов week-001

Генерит карточки из `quiz-*.md` для приложения Anki на Xteink X4 Pro (XTOS Licorice).
Лицевая = вопрос + код + варианты A–D; обратная = `Answer: …` + объяснение.

## Как сгенерить

```bash
cd ~/code/github/ai-research-engineer-academy/weeks/week-001/quizzes
python3 -I make_anki_deck.py
```

Всё создаётся здесь же:

- `week001_deck.tsv` — промежуточный список `front TAB back`;
- `out/Week001Quizzes_info.txt`, `out/Week001Quizzes_c000.txt` — готовые
  файлы колоды (формат id TAB front TAB back, шарды по `per` карт).
- Имя колоды задаётся константой `NAME` в `make_anki_deck.py`.

Скрипт самодостаточен (только стандартная библиотека Python) — формат
колоды тот же, что читает приложение Anki на читалке.

## Куда вложить (читалка подключена по USB)

Колода появляется в списке приложения Anki. Путь зависит от того, какая
версия приложения стоит на устройстве:

| Версия | Папка на томе «NO NAME» |
|---|---|
| **из магазина Xteink** (`XTApps/anki/app.xtapp`, папка `AppFiles/anki/` уже есть) | `AppFiles/anki/` |
| установлена вручную (старого пакета) | `XTApps/anki/files/` (папка `files/` появляется после первого запуска) |

```bash
cp out/Week001Quizzes_* "/Volumes/NO NAME/AppFiles/anki/"
sync
```

Потом извлечь том безопасно (Finder → «Извлечь» / `diskutil unmount /Volumes/NO NAME`)
и переоткрыть приложение. Прогресс хранится по позиции карты, поэтому при
перегенерации колоды квизы просто пересобираются и файлы копируются заново.

## Нюансы

- Имя и число карт задаются в `out/Week001Quizzes_info.txt`; в `make_anki_deck.py`
  сейчас имя «Week 001 Quizzes».
- Починить колоду без переустановки нельзя — но и не нужно: файлы копируются
  поверх, карты встают на свои места.
- `.apkg`, если понадобится Anki на десктопе: соберите колоду в Anki вручную
  или конвертните `week001_deck.tsv` через Anki Desktop Import.
