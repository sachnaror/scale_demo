# 📊 Scale Readiness & Performance Simulation Dashboard

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![Django](https://img.shields.io/badge/Django-4.x-green)
![Status](https://img.shields.io/badge/Status-Local%20Simulation-orange)
![Observability](https://img.shields.io/badge/Observability-CloudWatch%20Ready-purple)

A practical, hands-on demo to **identify, reproduce, and explain scale-related risks**
in data-heavy SaaS applications (Mongo / Django / React-style architectures),
*before* they hit production.

---

## 🧩 Problem Statement

As platforms scale from hundreds to **thousands or lakhs of records**, issues start appearing that are not visible at small scale:

- Slow table loads and searches
- Pagination hiding real performance problems
- Cost spikes due to emails, SMS, or exports
- Permission resolution getting expensive (lead vs cosponsor)
- Reports and bulk actions breaking under volume

Most teams discover these **only in production**, when it is already risky and costly.

---

## 🎯 What This Project Does

This project provides a **local, reproducible scale simulation dashboard** that:

- Seeds datasets of **300, 3,000, and 3,00,000 rows**
- Demonstrates **No Pagination vs Pagination**
- Shows **search cost, bulk action impact, and query timing**
- Logs **real server-side performance metrics**
- Makes scale problems **visible to PMs, QA, and Engineers**
- Creates a shared language for **GPR (General Partner Redesign) readiness**

This is intentionally built as a **teaching + decision-making tool**, not just a benchmark.

---

## 🧠 Core Principles

> Do not wait for production to discover scale issues.
> Simulate scale early, measure honestly, and design intentionally.

Key ideas:
- Pagination hides scale unless totals are surfaced
- Permission resolution is a performance problem, not just a security problem
- Cost is also a scale risk (emails, OTPs, reports)
- Observability is as important as optimization

---

## 📥 Video Explainer (Placeholder)

<a href="https://youtu.be/LonMaPdc2R4" target="_blank">
  <img
    src="https://img.youtube.com/vi/LonMaPdc2R4/maxresdefault.jpg"
    alt="Scale Readiness Demo – Video Explainer"
    width="600"
  />
</a>

---

## 🗂 Project Directory Structure

```text
scale_demo/
├── .gitignore
├── README.md
├── requirements.txt
├── manage.py
├── db.sqlite3
├── demo/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   ├── utils.py
│   ├── services/
│   │   └── seed_service.py
│   ├── management/
│   │   └── commands/
│   │       └── seed_investors.py
│   ├── static/
│   │   └── demo/
│   │       ├── style.css
│   │       └── app.js
│   ├── templates/
│   │   └── demo/
│   │       └── dashboard.html
├── scale_demo/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
```

---

## 📥 Input Data

The system works with **synthetic dummy data** generated via management commands:

- Investor records (name-based for simplicity)
- Dataset sizes:
  - 300 rows
  - 3,000 rows
  - 3,00,000 rows

This mirrors real-world growth patterns without exposing real customer data.

---

## 📤 Output

- Interactive dashboard showing:
  - Data table (left)
  - Live performance logs (right)
- Metrics captured:
  - Server execution time
  - Rows affected
  - Action type (pagination, search, bulk)
- Clear comparison between:
  - Before (no pagination, unbounded search)
  - After (pagination, constrained queries)

---

## ☁️ AWS CloudWatch & Observability Extension

This project is designed to be **CloudWatch-ready**.

Future production extensions can include:

- **Custom CloudWatch Metrics**
  - Query execution time
  - Rows scanned vs rows returned
  - Pagination efficiency
- **CloudWatch Logs**
  - API request logs
  - Error rates
- **AWS X-Ray**
  - End-to-end request tracing
  - Permission resolution hotspots
- **Cost Alerts**
  - Email/SMS fan-out costs
  - Report export costs

This allows teams to connect **local scale simulations** directly to **production observability patterns**.

---

## ⚙️ Requirements

- Python 3.11+
- Django 4.x
- SQLite (local)
- Browser (Chrome recommended)

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_investors --count 3000
python manage.py runserver
```

Open:
```
http://127.0.0.1:8000/
```

---

## 🔍 Example Management Commands

```bash
python manage.py seed_investors --count 3000
python manage.py seed_investors --count 300000
```

---

## 🚀 Future Extensions

- MongoDB explain-plan visualisation
- Role-based data visibility simulations
- Cost modelling dashboards (email / SMS)
- Async bulk operations
- Production metrics export

---

## 📩 Contact

| Name | Details |
|-----|--------|
| **👨‍💻 Developer** | Sachin Arora |
| **📧 Email** | sachnaror@gmail.com |
| **📍 Location** | Noida, India |
| **📂 GitHub** | https://github.com/sachinaror |
| **🌐 Website** | https://about.me/sachin-arora |
| **📱 Phone** | +91 9560330483 |

Happy coding! 🎯🔥

---

## End Result

<img width="600" height="400" alt="image" src="https://github.com/user-attachments/assets/65b05734-faaa-4ee4-a10a-b5de17822fe1" />
