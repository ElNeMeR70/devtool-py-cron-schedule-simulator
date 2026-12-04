# devtool-py-cron-schedule-simulator — Cron Expression Parser, Humanizer & Next-Run Simulator

> Parses standard 5-field cron expressions, validates ranges/steps, explains schedules in plain text, and computes exact upcoming execution timestamps.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Parses standard 5-field cron expressions, validates ranges/steps, explains schedules in plain text, and computes exact upcoming execution timestamps.

**AR (مفسر ومحاكي تعبيرات الجدولة الزمنية Cron):** يفسر تعبيرات Cron القياسية، ويتحقق من صحتها، ويحسب مواعيد التشغيل القادمة بدقة كاملة.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-cron-schedule-simulator.git
cd devtool-py-cron-schedule-simulator
python core.py "0 */6 * * *" -n 5
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-cron-schedule-simulator)
