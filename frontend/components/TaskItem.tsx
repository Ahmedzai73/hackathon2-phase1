import React, { useState } from 'react';
import { Task } from '@/types/task';
import { useConfirmDialog } from './ConfirmDialog';
import { useToast } from '@/lib/toast';

interface TaskItemProps {
  task: Task;
  onTaskUpdated: (taskId: number, updates: { title?: string; description?: string }) => Promise<void>;
  onTaskDeleted: (id: number) => Promise<void>;
  onTaskToggled: (id: number) => Promise<void>;
}

const TaskItem: React.FC<TaskItemProps> = ({ task, onTaskUpdated, onTaskDeleted, onTaskToggled }) => {
  const [isEditing, setIsEditing] = useState(false);
  const [editTitle, setEditTitle] = useState(task.title);
  const [editDescription, setEditDescription] = useState(task.description || '');
  const [isDeleting, setIsDeleting] = useState(false);
  const { showConfirm, ConfirmDialog } = useConfirmDialog();
  const { showToast } = useToast();

  const handleToggle = async () => {
    await onTaskToggled(task.id);
  };

  const handleDelete = async () => {
    showConfirm(
      'Delete Task',
      'Are you sure you want to delete this task? This action cannot be undone.',
      async () => {
        setIsDeleting(true);
        try {
          await onTaskDeleted(task.id);
        } catch (error) {
          setIsDeleting(false);
        }
      },
      'danger'
    );
  };

  const handleEdit = () => {
    setIsEditing(true);
  };

  const handleSave = async () => {
    if (!editTitle.trim()) {
      showToast('Title cannot be empty', 'warning');
      return;
    }

    if (editTitle.length > 200) {
      showToast('Title must be 200 characters or less', 'warning');
      return;
    }

    if (editDescription.length > 1000) {
      showToast('Description must be 1000 characters or less', 'warning');
      return;
    }

    try {
      await onTaskUpdated(task.id, {
        title: editTitle.trim(),
        description: editDescription.trim() || undefined,
      });
      setIsEditing(false);
    } catch (error) {
      console.error('Failed to update task:', error);
    }
  };

  const handleCancel = () => {
    setEditTitle(task.title);
    setEditDescription(task.description || '');
    setIsEditing(false);
  };

  if (isDeleting) {
    return (
      <div className="p-4 rounded-lg border bg-gray-50 border-gray-200 shadow-sm animate-fade-in">
        <div className="flex items-center justify-center text-gray-500">
          <svg className="animate-spin h-5 w-5 mr-2" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
          </svg>
          Deleting...
        </div>
      </div>
    );
  }

  return (
    <>
      <ConfirmDialog />
      <div className={`p-4 rounded-lg border transition-all hover:shadow-md ${
        task.completed
          ? 'bg-green-50 border-green-200'
          : 'bg-white border-gray-200'
      } shadow-sm animate-slide-up`}>
        {isEditing ? (
          <div className="space-y-3">
            <div>
              <input
                type="text"
                value={editTitle}
                onChange={(e) => setEditTitle(e.target.value)}
                className="w-full p-2 border rounded focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all"
                maxLength={200}
                placeholder="Task title"
              />
              <p className={`text-xs mt-1 text-right ${editTitle.length > 180 ? 'text-orange-500' : 'text-gray-400'}`}>
                {editTitle.length}/200
              </p>
            </div>
            <div>
              <textarea
                value={editDescription}
                onChange={(e) => setEditDescription(e.target.value)}
                className="w-full p-2 border rounded focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all"
                rows={3}
                maxLength={1000}
                placeholder="Task description (optional)"
              />
              <p className={`text-xs mt-1 text-right ${editDescription.length > 900 ? 'text-orange-500' : 'text-gray-400'}`}>
                {editDescription.length}/1000
              </p>
            </div>
            <div className="flex space-x-2">
              <button
                onClick={handleSave}
                className="px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600 transition-all transform hover:scale-105 active:scale-95"
              >
                💾 Save
              </button>
              <button
                onClick={handleCancel}
                className="px-4 py-2 bg-gray-300 rounded hover:bg-gray-400 transition-all transform hover:scale-105 active:scale-95"
              >
                ✕ Cancel
              </button>
            </div>
          </div>
        ) : (
          <div>
            <div className="flex items-start">
              <input
                type="checkbox"
                checked={task.completed}
                onChange={handleToggle}
                className="mt-1 mr-3 w-5 h-5 cursor-pointer transition-transform hover:scale-110"
              />
              <div className="flex-1">
                <h3 className={`text-lg font-medium transition-all ${
                  task.completed
                    ? 'line-through text-gray-500'
                    : 'text-gray-800'
                }`}>
                  {task.completed && '✓ '}
                  {task.title}
                </h3>
                {task.description && (
                  <p className={`mt-1 transition-all ${
                    task.completed
                      ? 'line-through text-gray-500'
                      : 'text-gray-600'
                  }`}>
                    {task.description}
                  </p>
                )}
                <p className="text-xs text-gray-400 mt-2">
                  📅 Created: {new Date(task.created_at).toLocaleDateString()}
                  {task.updated_at && task.updated_at !== task.created_at && (
                    <span className="ml-2">
                      • Updated: {new Date(task.updated_at).toLocaleDateString()}
                    </span>
                  )}
                </p>
              </div>
            </div>
            <div className="flex justify-end space-x-2 mt-3">
              <button
                onClick={handleEdit}
                className="px-3 py-1 bg-yellow-500 text-white rounded hover:bg-yellow-600 text-sm transition-all transform hover:scale-105 active:scale-95"
              >
                ✏️ Edit
              </button>
              <button
                onClick={handleDelete}
                className="px-3 py-1 bg-red-500 text-white rounded hover:bg-red-600 text-sm transition-all transform hover:scale-105 active:scale-95"
              >
                🗑️ Delete
              </button>
            </div>
          </div>
        )}
      </div>
    </>
  );
};

export default TaskItem;