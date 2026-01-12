# Monday.com Clone - Task and Project Management System

A full-stack web application similar to Monday.com for task and project management, built with FastAPI (backend), React + TypeScript (frontend), and MongoDB (database).

## 🚀 Features

### Backend (FastAPI)
- **User Management**: Register, login, JWT authentication
- **Workspaces**: Create and manage workspaces
- **Boards**: Project boards within workspaces
- **Groups**: Columns in boards (e.g., Not Started, In Progress, Done)
- **Items**: Tasks with status, priority, due dates, notes
- **Sub-items**: Subtasks for items
- **Activity Logs**: Track all user actions
- **Comments**: Add comments to items
- **File Attachments**: Support for file attachments (paths stored)
- **Filtering**: Filter tasks by user, status, date

### Frontend (React + TypeScript)
- **Modern UI**: Clean, responsive design similar to Monday.com
- **Authentication**: Login and registration pages
- **Dashboard**: View all boards
- **Board View**: Interactive task table with columns
- **Sidebar**: Workspace navigation
- **Task Management**: Create, update, and manage tasks
- **Status Updates**: Change task status with dropdown
- **Priority Indicators**: Visual priority badges

## 📁 Project Structure

```
project/
├── backend/
│   ├── main.py                 # FastAPI application entry point
│   ├── routers/                # API route handlers
│   │   ├── auth.py
│   │   ├── workspaces.py
│   │   ├── boards.py
│   │   ├── groups.py
│   │   ├── items.py
│   │   ├── subitems.py
│   │   └── activity.py
│   ├── models/                 # MongoDB document models
│   │   ├── user.py
│   │   ├── workspace.py
│   │   ├── board.py
│   │   ├── group.py
│   │   ├── item.py
│   │   ├── subitem.py
│   │   └── activity.py
│   ├── schemas/                # Pydantic schemas
│   │   ├── user.py
│   │   ├── workspace.py
│   │   ├── board.py
│   │   ├── group.py
│   │   ├── item.py
│   │   ├── subitem.py
│   │   └── activity.py
│   ├── core/                   # Core configuration
│   │   ├── config.py
│   │   ├── database.py
│   │   └── security.py
│   ├── utils/                  # Utility functions
│   │   └── activity.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── seed_data.py            # Seed script for initial data
├── frontend/
│   ├── src/
│   │   ├── pages/              # Page components
│   │   │   ├── Login.tsx
│   │   │   ├── Register.tsx
│   │   │   ├── Dashboard.tsx
│   │   │   └── BoardPage.tsx
│   │   ├── components/         # Reusable components
│   │   │   ├── Sidebar.tsx
│   │   │   └── TaskTable.tsx
│   │   ├── contexts/           # React contexts
│   │   │   └── AuthContext.tsx
│   │   ├── services/           # API services
│   │   │   └── api.ts
│   │   ├── types/              # TypeScript types
│   │   │   └── index.ts
│   │   ├── App.tsx
│   │   └── main.tsx
│   ├── package.json
│   ├── Dockerfile
│   └── vite.config.ts
├── docker-compose.yml
└── README.md
```

## 🛠️ Technology Stack

### Backend
- **FastAPI**: Modern Python web framework
- **MongoDB**: NoSQL database
- **Beanie**: MongoDB ODM for Python
- **JWT**: Authentication tokens
- **bcrypt**: Password hashing
- **Pydantic**: Data validation

### Frontend
- **React 18**: UI library
- **TypeScript**: Type safety
- **React Router**: Navigation
- **React Query**: Data fetching and caching
- **Axios**: HTTP client
- **Styled Components**: CSS-in-JS styling
- **Vite**: Build tool

### DevOps
- **Docker**: Containerization
- **Docker Compose**: Multi-container orchestration

## 🚀 Getting Started

### Prerequisites
- Docker and Docker Compose installed
- (Optional) Node.js 18+ and Python 3.11+ for local development

### Quick Start with Docker

1. **Clone the repository** (or navigate to the project directory)

2. **Start all services**:
   ```bash
   docker-compose up --build
   ```

3. **Seed initial data** (in a new terminal):
   ```bash
   docker-compose exec backend python seed_data.py
   ```

4. **Access the application**:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

### Default Credentials

After seeding, you can login with:
- **Admin**: `admin@example.com` / `admin123`
- **Test User**: `test@example.com` / `test123`

### Local Development

#### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

#### Frontend
```bash
cd frontend
npm install
npm run dev
```

## 📝 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login and get token
- `GET /api/auth/me` - Get current user

### Workspaces
- `GET /api/workspaces` - Get all workspaces
- `POST /api/workspaces` - Create workspace
- `GET /api/workspaces/{id}` - Get workspace
- `PUT /api/workspaces/{id}` - Update workspace
- `DELETE /api/workspaces/{id}` - Delete workspace

### Boards
- `GET /api/boards` - Get all boards
- `POST /api/boards` - Create board
- `GET /api/boards/{id}` - Get board
- `PUT /api/boards/{id}` - Update board
- `DELETE /api/boards/{id}` - Delete board

### Groups
- `GET /api/groups/board/{board_id}` - Get groups for board
- `POST /api/groups` - Create group
- `PUT /api/groups/{id}` - Update group
- `DELETE /api/groups/{id}` - Delete group

### Items
- `GET /api/items` - Get items (with filters)
- `POST /api/items` - Create item
- `GET /api/items/{id}` - Get item
- `PUT /api/items/{id}` - Update item
- `DELETE /api/items/{id}` - Delete item
- `POST /api/items/{id}/comments` - Add comment
- `POST /api/items/{id}/assign` - Assign user

### Sub-items
- `GET /api/subitems/item/{item_id}` - Get sub-items
- `POST /api/subitems` - Create sub-item
- `PUT /api/subitems/{id}` - Update sub-item
- `DELETE /api/subitems/{id}` - Delete sub-item

### Activity
- `GET /api/activity` - Get activity logs

## 🔒 Security

- JWT token-based authentication
- Password hashing with bcrypt
- Protected routes (except login/register)
- CORS configuration
- Input validation with Pydantic

## 🎨 UI Features

- **Responsive Design**: Works on desktop and mobile
- **Modern Styling**: Clean, professional interface
- **Interactive Tables**: Sortable and filterable task tables
- **Modal Forms**: Create boards and tasks with modals
- **Status Indicators**: Visual status and priority badges
- **Sidebar Navigation**: Easy workspace and board navigation

## 📊 Database Schema

### Collections
- `users` - User accounts
- `workspaces` - Workspaces
- `boards` - Project boards
- `groups` - Board columns
- `items` - Tasks
- `subitems` - Subtasks
- `activityLogs` - Activity history

## 🧪 Testing

To test the API, you can use:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🐛 Troubleshooting

1. **MongoDB connection issues**: Ensure MongoDB container is running
2. **CORS errors**: Check CORS_ORIGINS in backend/.env
3. **Port conflicts**: Change ports in docker-compose.yml if needed
4. **Build errors**: Ensure Docker has enough resources allocated

## 📄 License

This project is for educational purposes.

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

## 📧 Support

For questions or issues, please open an issue on the repository.

---

Built with ❤️ using FastAPI, React, and MongoDB

