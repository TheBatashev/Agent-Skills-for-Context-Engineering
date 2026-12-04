# Навыки Batashev Studio для разработки AI-агентов

Для нового агента начните с архитектуры. Подключайте остальные навыки по конкретной задаче.

| Задача | Навык и версия |
| --- | --- |
| Выбор архитектуры, сценарии, аудит сбоев | [agent-architecture](https://github.com/github/awesome-copilot/tree/43a11657b19afaa96568f4736a14f80583b8f583/skills/agent-architecture) |
| Настройка контекста и правил проекта | [context-engineering](https://github.com/addyosmani/agent-skills/tree/fea75b16472ba87e8c11f13a9e000c3ffdb2d1f5/skills/context-engineering) |
| Контракты инструментов, схемы и ошибки | [tool-design — версия студии](skills/tool-design) |
| Выбор нескольких агентов и передача работы | [multi-agent-patterns](skills/multi-agent-patterns) |
| Проверка фактического результата и регрессий | [evaluation — версия студии](skills/evaluation) |
| Трассировка, наборы примеров и эксперименты | [langfuse](https://github.com/langfuse/skills/tree/efd9779f40348acdf6e38b1631ddfa3c48c9d5d2/skills/langfuse) |
| Разработка на Mastra | [mastra — версия студии](https://github.com/TheBatashev/mastra-agent-skills/tree/batashev/installed-mastra/skills/mastra) · [исходная ревизия](https://github.com/mastra-ai/skills/tree/c3d736d05ed950b679cbd34842a851d867534cf7/skills/mastra) |

**Установка в Codex.** Скопируйте нужные каталоги целиком в `~/.codex/skills/` рядом друг с другом. Для `agent-architecture` возьмите полный пакет по ссылке из таблицы. После установки начните новый сеанс.

Версии `evaluation` и `tool-design` основаны на [Agent Skills for Context Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/tree/9f062cad10b9d2d46c0aa4206b025be6bb5a85b1). Из корня этого форка запустите `python -B -m unittest discover -s skills/evaluation/scripts -p test_evaluator.py` для проверки 10 регрессионных сценариев.

**Для работы самого Codex** доступны [подбор навыков под проект](https://github.com/Dimillian/Skills/tree/05ba982bfeb0d77d3c97d4542b0ee15034d05f84/project-skill-audit), [координация пакетного рефакторинга](https://github.com/Dimillian/Skills/tree/05ba982bfeb0d77d3c97d4542b0ee15034d05f84/orchestrate-batch-refactor), [параллельное ревью](https://github.com/Dimillian/Skills/tree/05ba982bfeb0d77d3c97d4542b0ee15034d05f84/review-swarm) и [поиск дефектов](https://github.com/Dimillian/Skills/tree/05ba982bfeb0d77d3c97d4542b0ee15034d05f84/bug-hunt-swarm).
