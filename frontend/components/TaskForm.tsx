import React, { useState } from 'react';
import { useToast } from '@/lib/toast';

interface TaskFormProps {
  onTaskCreated: (taskData: { title: string; description?: string }) => Promise<void>;
}

const TaskForm: React.FC<TaskFormProps> = ({ onTaskCreated }) => {
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [isSubmitting, setIsSubmitting] = useState(false);
  const { showToast } = useToast();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!title.trim()) {
      showToast('Title is required', 'warning');
      return;
    }

    if (title.length > 200) {
      showToast('Title must be 200 characters or less', 'warning');
      return;
    }

    if (description.length > 1000) {
      showToast('Description must be 1000 characters or less', 'warning');
      return;
    }

    setIsSubmitting(true);

    try {
      await onTaskCreated({
        title: title.trim(),
        description: description.trim() || undefined,
      });

      // Reset form
      setTitle('');
      setDescription('');
    } catch (error) {
      console.error('Failed to create task:', error);
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="bg-white p-6 rounded-lg shadow-md mb-6 transition-all hover:shadow-lg">
      <h2 className="text-xl font-semibold mb-4 text-gray-700">✨ Add New Task</h2>
      <form onSubmit={handleSubmit}>
        <div className="mb-4">
          <label htmlFor="title" className="block text-sm font-medium text-gray-700 mb-1">
            Title *
          </label>
          <input
            type="text"
            id="title"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            className="w-full p-2 border rounded focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all"
            placeholder="Enter task title"
            maxLength={200}
            required
            disabled={isSubmitting}
          />
          <div className="flex justify-between items-center mt-1">
            <p className="text-xs text-gray-500">1-200 characters</p>
            <p className={`text-xs ${title.length > 180 ? 'text-orange-500' : 'text-gray-400'}`}>
              {title.length}/200
            </p>
          </div>
        </div>
        <div className="mb-4">
          <label htmlFor="description" className="block text-sm font-medium text-gray-700 mb-1">
            Description
          </label>
          <textarea
            id="description"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            className="w-full p-2 border rounded focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all"
            placeholder="Enter task description (optional)"
            rows={3}
            maxLength={1000}
            disabled={isSubmitting}
          />
          <div className="flex justify-between items-center mt-1">
            <p className="text-xs text-gray-500">Up to 1000 characters</p>
            <p className={`text-xs ${description.length > 900 ? 'text-orange-500' : 'text-gray-400'}`}>
              {description.length}/1000
            </p>
          </div>
        </div>
        <button
          type="submit"
          disabled={isSubmitting || !title.trim()}
          className={`px-6 py-2 rounded text-white font-medium transition-all transform ${
            isSubmitting || !title.trim()
              ? 'bg-gray-400 cursor-not-allowed'
              : 'bg-blue-500 hover:bg-blue-600 hover:shadow-md hover:scale-105 active:scale-95'
          }`}
        >
          {isSubmitting ? (
            <span className="flex items-center">
              <svg className="animate-spin -ml-1 mr-2 h-4 w-4 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
              </svg>
              Adding...
            </span>
          ) : (
            '+ Add Task'
          )}
        </button>
      </form>
    </div>
  );
};

export default TaskForm;