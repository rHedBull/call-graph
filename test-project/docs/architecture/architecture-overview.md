# Architecture Overview - TaskFlow

## Diagram

```mermaid
graph TD
    subgraph Frontend ["Frontend (React + TypeScript)"]
        App[App.tsx<br/>Router + Auth Guard]
        Components[Components<br/>TaskList, TaskCard,<br/>CreateTaskForm, LoginForm]
        Hooks[Hooks<br/>useAuth, useTasks]
        FEServices[Services<br/>api, auth, tasks]
        Types[Types<br/>api.ts]
    end

    subgraph API ["API Layer (FastAPI)"]
        Routes[routes.py<br/>Router aggregation]
        AuthRoutes[auth_routes.py<br/>POST /login, /register]
        TaskRoutes[task_routes.py<br/>CRUD /tasks]
        Deps[deps.py<br/>get_current_user]
    end

    subgraph Services ["Service Layer"]
        AuthService[auth_service.py<br/>JWT, password hashing,<br/>authenticate, register]
        TaskService[task_service.py<br/>create, list, update, delete]
        NotifService[notification_service.py<br/>Redis pub/sub]
    end

    subgraph Data ["Data Layer (SQLAlchemy)"]
        UserModel[User model]
        TaskModel[Task model]
        Database[database.py<br/>AsyncSession factory]
    end

    subgraph Config ["Configuration"]
        Settings[settings.py<br/>Pydantic BaseSettings]
    end

    subgraph External ["External Services"]
        PostgreSQL[(PostgreSQL)]
        Redis[(Redis)]
    end

    App --> Components
    Components --> Hooks
    Hooks --> FEServices
    FEServices -->|HTTP /api/v1| Routes

    Routes --> AuthRoutes
    Routes --> TaskRoutes
    AuthRoutes --> AuthService
    TaskRoutes --> Deps
    TaskRoutes --> TaskService
    Deps --> AuthService

    AuthService --> UserModel
    AuthService --> Settings
    TaskService --> TaskModel
    TaskService --> NotifService
    NotifService --> Settings

    UserModel --> Database
    TaskModel --> Database
    Database --> PostgreSQL
    NotifService --> Redis
    Settings -.->|env vars| Database
```

## Layer Descriptions

### Frontend (React + TypeScript)
- **App.tsx**: Entry point with React Router. Implements `ProtectedRoute` wrapper redirecting unauthenticated users to `/login`.
- **Components**: `TaskList` (main view), `TaskCard` (individual task display with status cycling), `CreateTaskForm` (new task input), `LoginForm` (auth form).
- **Hooks**: `useAuth` (login/register/logout state management), `useTasks` (CRUD operations with local state updates).
- **Services**: `api.ts` (Axios instance with JWT interceptor and 401 redirect), `auth.ts` (token storage + auth API calls), `tasks.ts` (task CRUD API calls).

### API Layer (FastAPI)
- **routes.py**: Aggregates auth and task routers under `/api/v1`.
- **auth_routes.py**: `POST /auth/login` and `POST /auth/register` returning JWT tokens.
- **task_routes.py**: Full CRUD for tasks, all endpoints require authentication via `get_current_user` dependency.
- **deps.py**: `get_current_user` dependency that decodes JWT and fetches user from DB.

### Service Layer
- **auth_service.py**: Password hashing (bcrypt), JWT creation/decoding, user authentication and registration.
- **task_service.py**: Task CRUD operations with ownership enforcement. Triggers notifications on task creation.
- **notification_service.py**: Redis pub/sub notifications for task events.

### Data Layer (SQLAlchemy)
- **User model**: id, email (unique, indexed), hashed_password, name, created_at. Has relationship to tasks.
- **Task model**: id, title, description, status (enum: todo/in_progress/done), priority (enum: low/medium/high), owner_id (FK to users), timestamps.
- **database.py**: Async engine and session factory initialization.

### External Dependencies
- **PostgreSQL**: Primary data store for users and tasks.
- **Redis**: Pub/sub for real-time task notifications.
