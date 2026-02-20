import React from "react";
import type { Task } from "../types/api";

interface Props {
  task: Task;
  onStatusChange: (status: Task["status"]) => void;
  onDelete: () => void;
}

export default function TaskCard({ task, onStatusChange, onDelete }: Props) {
  const nextStatus: Record<Task["status"], Task["status"]> = {
    todo: "in_progress",
    in_progress: "done",
    done: "todo",
  };

  return (
    <div className="task-card">
      <h3>{task.title}</h3>
      <p>{task.description}</p>
      <span className={`badge ${task.priority}`}>{task.priority}</span>
      <span className={`badge ${task.status}`}>{task.status}</span>
      <button onClick={() => onStatusChange(nextStatus[task.status])}>
        Advance Status
      </button>
      <button onClick={onDelete}>Delete</button>
    </div>
  );
}
