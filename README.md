# Todo Application - Hackathon II

A progressive todo application built using Spec-Driven Development, evolving from a console app to a full-stack web application.

## 📚 Project Phases

### ✅ Phase 1: Console Application (Completed)
A command-line todo application with in-memory storage.

### 🚀 Phase 2: Full-Stack Web Application (Current)
A modern web application with Next.js frontend, FastAPI backend, and Neon PostgreSQL database.

---

## Phase 2: Full-Stack Web Application

### ✨ Features

- 🔐 **User Authentication** - JWT-based authentication
- 📝 **Add Tasks** - Create new todo items with titles and descriptions
- 👀 **View Tasks** - Browse your task list with filtering options
- ✏️ **Update Tasks** - Modify existing task details
- ❌ **Delete Tasks** - Remove tasks you no longer need
- ✅ **Mark Complete/Incomplete** - Track your progress
- 📊 **Filter Tasks** - View all, pending, or completed tasks
- 🎨 **Responsive Design** - Beautiful UI with Tailwind CSS

### 🛠️ Tech Stack

**Frontend:**
- Next.js 16 (App Router)
- TypeScript
- Tailwind CSS
- React Hooks

**Backend:**
- FastAPI
- SQLModel (ORM)
- Neon PostgreSQL
- JWT Authentication

### 📋 Prerequisites

- Node.js 18+ and npm
- Python 3.13+
- Neon PostgreSQL account

### 🔧 Installation

#### Backend Setup

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Create .env file with your database credentials
echo "DATABASE_URL=your-neon-postgresql-url" > .env
echo "SECRET_KEY=your-secret-key" >> .env

# Run the backend
uvicorn main:app --reload --port 8000
```

Backend will be available at `http://localhost:8000`

#### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Create .env.local file
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local

# Run the frontend
npm run dev
```

Frontend will be available at `http://localhost:3000`

### 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/{user_id}/tasks` | List all tasks |
| GET | `/api/{user_id}/tasks/{id}` | Get task by ID |
| POST | `/api/{user_id}/tasks` | Create new task |
| PUT | `/api/{user_id}/tasks/{id}` | Update task |
| DELETE | `/api/{user_id}/tasks/{id}` | Delete task |
| PATCH | `/api/{user_id}/tasks/{id}/complete` | Toggle completion |

All endpoints require JWT authentication.

---

## Phase 1: Console Application

### ▶️ Usage

```bash
cd src
python -m todo_app.main
```

### 🧪 Testing

```bash
python -m pytest tests/ -v
```

---

## 🏗️ Project Structure

```
.
├── backend/              # Phase 2: FastAPI backend
│   ├── api/
│   ├── auth.py
│   ├── config.py
│   ├── database.py
│   ├── exceptions.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
├── frontend/             # Phase 2: Next.js frontend
│   ├── app/
│   ├── components/
│   ├── lib/
│   └── types/
├── src/                  # Phase 1: Console app
│   └── todo_app/
├── tests/                # Phase 1: Tests
├── specs/                # Specifications
│   ├── phase2-spec.md
│   ├── phase2-plan.md
│   └── phase2-tasks.md
└── README.md
```

## 📄 License

MIT

## 👥 Author

Ahmed Zai