import React from 'react';
import TaskItem from './TaskItem';
import { Task } from '@/types/task';

interface TaskListProps {
  tasks: Task[];
  onTaskUpdated: (taskId: number, updates: { title?: string; description?: string }) => Promise<void>;
  onTaskDeleted: (id: number) => Promise<void>;
  onTaskToggled: (id: number) => Promise<void>;
}

const TaskList: React.FC<TaskListProps> = ({ tasks, onTaskUpdated, onTaskDeleted, onTaskToggled }) => {
  return (
    <div className="space-y-4">
      {tasks.length === 0 ? (
        <div className="text-center py-12 text-gray-500 bg-white rounded-lg shadow-sm animate-fade-in">
          <div className="text-6xl mb-4">📝</div>
          <p className="text-lg font-medium">No tasks found</p>
          <p className="text-sm mt-2">Create a new task to get started!</p>
        </div>
      ) : (
        tasks.map((task, index) => (
          <div
            key={task.id}
            style={{ animationDelay: `${index * 0.05}s` }}
            className="animate-slide-up"
          >
            <TaskItem
              task={task}
              onTaskUpdated={onTaskUpdated}
              onTaskDeleted={onTaskDeleted}
              onTaskToggled={onTaskToggled}
            />
          </div>
        ))
      )}
    </div>
  );
};

export default TaskList;