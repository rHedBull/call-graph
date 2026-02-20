import React from "react";
import { useTasks } from "../hooks/useTasks";
import TaskCard from "./TaskCard";
import CreateTaskForm from "./CreateTaskForm";

export default function TaskList() {
  const { tasks, loading, add, changeStatus, remove } = useTasks();

  if (loading) return <div>Loading tasks...</div>;

  return (
    <div>
      <h2>My Tasks</h2>
      <CreateTaskForm onSubmit={add} />
      <div>
        {tasks.map((task) => (
          <TaskCard
            key={task.id}
            task={task}
            onStatusChange={(status) => changeStatus(task.id, status)}
            onDelete={() => remove(task.id)}
          />
        ))}
      </div>
    </div>
  );
}
