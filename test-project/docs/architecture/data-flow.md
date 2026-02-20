# Data Flow - TaskFlow

## 1. User Login

```mermaid
sequenceDiagram
    participant Browser
    participant LoginForm
    participant AuthHook as useAuth
    participant AuthSvc as auth.ts
    participant API as api.ts (Axios)
    participant FastAPI as auth_routes.py
    participant AuthService as auth_service.py
    participant DB as PostgreSQL

    Browser->>LoginForm: Submit email + password
    LoginForm->>AuthHook: login(credentials)
    AuthHook->>AuthSvc: login(credentials)
    AuthSvc->>API: POST /api/v1/auth/login
    API->>FastAPI: LoginRequest
    FastAPI->>AuthService: authenticate_user(db, email, password)
    AuthService->>DB: SELECT * FROM users WHERE email = ?
    DB-->>AuthService: User record
    AuthService->>AuthService: verify_password(plain, hashed)
    AuthService-->>FastAPI: User | None

    alt Valid credentials
        FastAPI->>AuthService: create_access_token(user.id)
        AuthService-->>FastAPI: JWT token
        FastAPI-->>API: 200 {access_token, token_type}
        API-->>AuthSvc: TokenResponse
        AuthSvc->>AuthSvc: setToken(localStorage)
        AuthSvc-->>AuthHook: success
        AuthHook-->>LoginForm: isAuthenticated = true
        LoginForm-->>Browser: Redirect to /
    else Invalid credentials
        FastAPI-->>API: 401 "Invalid credentials"
        API-->>AuthSvc: Error
        AuthSvc-->>AuthHook: error
        AuthHook-->>LoginForm: error = "Invalid credentials"
        LoginForm-->>Browser: Show error message
    end
```

## 2. Create Task

```mermaid
sequenceDiagram
    participant Browser
    participant Form as CreateTaskForm
    participant Hook as useTasks
    participant TaskSvc as tasks.ts
    participant API as api.ts (Axios)
    participant FastAPI as task_routes.py
    participant Deps as deps.py
    participant AuthService as auth_service.py
    participant TaskService as task_service.py
    participant NotifSvc as notification_service.py
    participant DB as PostgreSQL
    participant Redis

    Browser->>Form: Submit title + description
    Form->>Hook: add({title, description})
    Hook->>TaskSvc: createTask(payload)
    TaskSvc->>API: POST /api/v1/tasks/
    API->>API: Attach JWT from localStorage

    API->>FastAPI: CreateTaskRequest + Bearer token
    FastAPI->>Deps: get_current_user(token)
    Deps->>AuthService: decode_token(jwt)
    AuthService-->>Deps: user_id
    Deps->>DB: SELECT * FROM users WHERE id = ?
    DB-->>Deps: User
    Deps-->>FastAPI: User

    FastAPI->>TaskService: create_task(db, title, user.id, ...)
    TaskService->>DB: INSERT INTO tasks (...)
    DB-->>TaskService: Task record
    TaskService->>NotifSvc: notify_task_assigned(task)
    NotifSvc->>Redis: PUBLISH user:{id}:notifications
    Redis-->>NotifSvc: ok
    TaskService-->>FastAPI: Task

    FastAPI-->>API: 201 {id, title, status}
    API-->>TaskSvc: Task
    TaskSvc-->>Hook: Task
    Hook->>Hook: prepend to local tasks state
    Hook-->>Form: success
    Form->>Form: clear inputs
    Form-->>Browser: Show new task in list
```

## 3. Update Task Status

```mermaid
sequenceDiagram
    participant Browser
    participant Card as TaskCard
    participant Hook as useTasks
    participant TaskSvc as tasks.ts
    participant API as api.ts (Axios)
    participant FastAPI as task_routes.py
    participant Deps as deps.py
    participant TaskService as task_service.py
    participant DB as PostgreSQL

    Browser->>Card: Click "Advance Status"
    Card->>Card: Compute next status (todo→in_progress→done→todo)
    Card->>Hook: changeStatus(task.id, nextStatus)
    Hook->>TaskSvc: updateTaskStatus(id, status)
    TaskSvc->>API: PATCH /api/v1/tasks/{id}/status
    API->>FastAPI: UpdateStatusRequest + Bearer token
    FastAPI->>Deps: get_current_user(token)
    Deps-->>FastAPI: User

    FastAPI->>TaskService: update_task_status(db, task_id, user.id, status)
    TaskService->>DB: SELECT * FROM tasks WHERE id = ? AND owner_id = ?

    alt Task found
        DB-->>TaskService: Task
        TaskService->>DB: UPDATE tasks SET status = ?
        DB-->>TaskService: ok
        TaskService-->>FastAPI: Task
        FastAPI-->>API: 200 {id, title, status}
        API-->>TaskSvc: Task
        TaskSvc-->>Hook: updated Task
        Hook->>Hook: replace in local state
        Hook-->>Card: re-render with new status
    else Task not found (wrong owner or doesn't exist)
        DB-->>TaskService: None
        TaskService-->>FastAPI: None
        FastAPI-->>API: 404 "Task not found"
        API-->>TaskSvc: Error
    end
```

## 4. API Authentication Flow (Middleware)

```mermaid
sequenceDiagram
    participant Browser
    participant Axios as api.ts interceptor
    participant FastAPI
    participant Deps as deps.py
    participant AuthService as auth_service.py
    participant DB as PostgreSQL

    Browser->>Axios: Any API request
    Axios->>Axios: getToken() from localStorage

    alt Has token
        Axios->>Axios: Set Authorization: Bearer {token}
        Axios->>FastAPI: Request + token
        FastAPI->>Deps: get_current_user
        Deps->>AuthService: decode_token(jwt)

        alt Valid token
            AuthService-->>Deps: user_id
            Deps->>DB: Fetch user
            DB-->>Deps: User
            Deps-->>FastAPI: User (proceed)
        else Expired/invalid token
            AuthService-->>Deps: None
            Deps-->>FastAPI: 401 Unauthorized
            FastAPI-->>Axios: 401
            Axios->>Axios: response interceptor
            Axios->>Browser: Redirect to /login
        end
    else No token
        Axios->>FastAPI: Request (no auth header)
        FastAPI-->>Axios: 401 (if protected route)
        Axios->>Browser: Redirect to /login
    end
```
