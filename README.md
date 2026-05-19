# Smart-Task-Manager 🚀

[![Fullstack](https://img.shields.io/badge/Fullstack-Project-4f46e5)](https://github.com/)
[![React](https://img.shields.io/badge/React-18.2-blue)](https://reactjs.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0-green)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow)](https://opensource.org/licenses/MIT)

**Smart-Task-Manager** is a high-performance, real-time task management ecosystem designed to bridge the gap between simple to-do lists and enterprise-grade project management suites. It combines a robust Python/Flask backend with a cutting-edge React/TypeScript frontend.

---

## 🎯 The Challenge
Most task apps provide a basic UI but fail when it comes to **data-driven insights** and **real-time collaboration**. Developers often struggle to integrate heavy data processing (like Python's Pandas) with reactive frontends without sacrificing user experience.

## ✨ The Solution
Smart-Task-Manager solves this by:
1.  **Server-Side Intelligence**: Using Pandas and NumPy for complex productivity analytics that don't bog down the browser.
2.  **State-of-the-Art UX**: Leveraging `@dnd-kit` for intuitive drag-and-drop and `motion/react` for buttery-smooth transitions.
3.  **Instant Synchronization**: Integrating WebSockets for real-time feedback loops across the entire workspace.
4.  **Immersive Interface**: A polished UI with advanced hover effects, scale transitions, and a dynamic profile management section.

---

## 🚀 Key Features

-   **🔐 Biometric-Grade Auth**: Secure session-based authentication with Bcrypt password hashing.
-   **📊 performance Analytics**: A dedicated analytics engine providing completion ratios, throughput metrics, and efficiency ranks with interactive D3/Recharts visualizations.
-   **🖱️ Intuitive Interactivity**: Full Kanban-style drag-and-drop system plus rapid-action task filters.
-   **⚡ Real-Time Pulse**: Live notifications via SocketIO for every workspace event.
-   **👤 Profile Management**: Integrated user profile section in the sidebar with dynamic avatar generation (DiceBear) and status indicators.
-   **✨ Refined UX**: Smooth hover transitions, scale effects on buttons, and active menu highlighting for superior navigation.
-   **📱 Edge-to-Edge Responsive**: Designed with a "Desktop-First Precision, Mobile-First Code" philosophy, including a responsive mobile sidebar.

---

## 🛠️ Tech Stack & Tooling

| Layer | Technologies |
| :--- | :--- |
| **Frontend** | React 18, TypeScript, Tailwind CSS, Recharts, dnd-kit, Motion |
| **Backend** | Flask, SQLAlchemy, Pandas, NumPy, Flask-SocketIO |
| **Storage** | SQLite (optimized with relational mapping) |
| **Integrations** | Socket.io, Lucide Icons, DiceBear API |

---

## 📂 Project Architecture

```text
├── flask_app/           # Hybrid Monolith Backend
│   ├── models.py        # Relational Data Schema
│   ├── routes/          # RESTful Micro-services (Auth, Tasks, Analytics)
│   └── templates/       # Legacy Jinja2 Fallback UI
├── src/                 # Modern React Ecosystem
│   ├── components/      # Atomic UI Components (Layout, TaskBoard, Analytics)
│   └── App.tsx          # Orchestration & State Logic
├── server.ts            # Node-Vite Hybrid Middleware (Proxies Python Backend)
└── metadata.json        # Project Manifest
```

---

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js 18+

### 1. Backend Setup
```bash
cd flask_app
pip install -r requirements.txt
python app.py
```

### 2. Frontend Setup
```bash
npm install
npm run dev
```

---

## 📈 Database Schema
The system uses a highly optimized SQLite schema with the following core entities:
- **User**: Secured profiles with uniquely salted password hashes.
- **Task**: Relational items featuring dynamic status tracking, multi-tier priorities, and due-date thresholds.

---

## ⚖️ License
Distributed under the MIT License. See `LICENSE` for more information.

---

**Developed by Jagadeesh** (Portfolio Project)
