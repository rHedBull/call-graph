import { useState, useEffect, useCallback } from "react";
import { fetchTasks, createTask, updateTaskStatus, deleteTask } from "../services/tasks";
import type { Task, CreateTaskRequest } from "../types/api";

export function useTasks() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);

  const load = useCallback(async (status?: Task["status"]) => {
    setLoading(true);
    const data = await fetchTasks(status);
    setTasks(data);
    setLoading(false);
  }, []);

  useEffect(() => {
    load();
  }, [load]);

  const add = useCallback(async (payload: CreateTaskRequest) => {
    const task = await createTask(payload);
    setTasks((prev) => [task, ...prev]);
  }, []);

  const changeStatus = useCallback(async (id: number, status: Task["status"]) => {
    const updated = await updateTaskStatus(id, status);
    setTasks((prev) => prev.map((t) => (t.id === id ? updated : t)));
  }, []);

  const remove = useCallback(async (id: number) => {
    await deleteTask(id);
    setTasks((prev) => prev.filter((t) => t.id !== id));
  }, []);

  return { tasks, loading, reload: load, add, changeStatus, remove };
}
