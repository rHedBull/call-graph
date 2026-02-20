import api from "./api";
import type { Task, CreateTaskRequest } from "../types/api";

export async function fetchTasks(status?: Task["status"]): Promise<Task[]> {
  const params = status ? { status_filter: status } : {};
  const { data } = await api.get<Task[]>("/tasks/", { params });
  return data;
}

export async function createTask(payload: CreateTaskRequest): Promise<Task> {
  const { data } = await api.post<Task>("/tasks/", payload);
  return data;
}

export async function updateTaskStatus(taskId: number, status: Task["status"]): Promise<Task> {
  const { data } = await api.patch<Task>(`/tasks/${taskId}/status`, { status });
  return data;
}

export async function deleteTask(taskId: number): Promise<void> {
  await api.delete(`/tasks/${taskId}`);
}
