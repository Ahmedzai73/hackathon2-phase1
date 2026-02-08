"use client";

import { useState, useEffect } from "react";
import TaskList from "@/components/TaskList";
import TaskForm from "@/components/TaskForm";
import LoadingSkeleton from "@/components/LoadingSkeleton";
import { Task } from "@/types/task";
import { api } from "@/lib/api";
import { useAuth } from "@/lib/auth";
import { useToast } from "@/lib/toast";

export default function HomePage() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [filter, setFilter] = useState<"all" | "pending" | "completed">("all");
  const [loading, setLoading] = useState(true);
  const { user, isAuthenticated } = useAuth();
  const { showToast } = useToast();

  // Load tasks when user or filter changes
  useEffect(() => {
    if (!user) return;

    const fetchTasks = async () => {
      setLoading(true);
      try {
        const data = await api.getTasks(user.id, filter);
        setTasks(data);
      } catch (error) {
        console.error("Failed to fetch tasks:", error);
        showToast("Failed to load tasks", "error");
      } finally {
        setLoading(false);
      }
    };

    fetchTasks();
  }, [user, filter, showToast]);

  const handleTaskCreated = async (taskData: { title: string; description?: string }) => {
    if (!user) return;

    try {
      const newTask = await api.createTask(user.id, taskData);
      setTasks([...tasks, newTask]);
      showToast("Task created successfully!", "success");
    } catch (error) {
      console.error("Failed to create task:", error);
      showToast("Failed to create task", "error");
    }
  };

  const handleTaskUpdated = async (taskId: number, updates: { title?: string; description?: string }) => {
    if (!user) return;

    try {
      const updatedTask = await api.updateTask(user.id, taskId, updates);
      setTasks(tasks.map(task => task.id === updatedTask.id ? updatedTask : task));
      showToast("Task updated successfully!", "success");
    } catch (error) {
      console.error("Failed to update task:", error);
      showToast("Failed to update task", "error");
    }
  };

  const handleTaskDeleted = async (taskId: number) => {
    if (!user) return;

    try {
      await api.deleteTask(user.id, taskId);
      setTasks(tasks.filter(task => task.id !== taskId));
      showToast("Task deleted successfully!", "success");
    } catch (error) {
      console.error("Failed to delete task:", error);
      showToast("Failed to delete task", "error");
    }
  };

  const handleTaskToggled = async (taskId: number) => {
    if (!user) return;

    try {
      const result = await api.toggleTaskCompletion(user.id, taskId);
      setTasks(tasks.map(task =>
        task.id === result.id ? { ...task, completed: result.completed } : task
      ));
      showToast(
        result.completed ? "Task marked as complete!" : "Task marked as pending",
        "success"
      );
    } catch (error) {
      console.error("Failed to toggle task:", error);
      showToast("Failed to update task status", "error");
    }
  };

  if (!isAuthenticated) {
    return (
      <div className="max-w-md mx-auto mt-10 p-6 bg-white rounded-lg shadow-md animate-scale-in">
        <h2 className="text-2xl font-bold mb-4 text-center">Welcome to Todo App</h2>
        <p className="mb-6 text-gray-600 text-center">Please login or create an account to get started.</p>
        <div className="space-y-3">
          <a
            href="/login"
            className="block w-full bg-blue-500 text-white py-2 px-4 rounded-md hover:bg-blue-600 text-center transition-colors"
          >
            Login
          </a>
          <a
            href="/signup"
            className="block w-full bg-gray-200 text-gray-800 py-2 px-4 rounded-md hover:bg-gray-300 text-center transition-colors"
          >
            Sign Up
          </a>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto">
      <h1 className="text-3xl font-bold text-center mb-8 text-gray-800 animate-slide-up">
        📝 Todo App
      </h1>

      <div className="mb-6 flex justify-between items-center animate-slide-up">
        <div className="flex space-x-2">
          <button
            onClick={() => setFilter("all")}
            className={`px-4 py-2 rounded transition-all ${
              filter === "all"
                ? "bg-blue-500 text-white shadow-md transform scale-105"
                : "bg-gray-200 hover:bg-gray-300"
            }`}
          >
            All
          </button>
          <button
            onClick={() => setFilter("pending")}
            className={`px-4 py-2 rounded transition-all ${
              filter === "pending"
                ? "bg-blue-500 text-white shadow-md transform scale-105"
                : "bg-gray-200 hover:bg-gray-300"
            }`}
          >
            Pending
          </button>
          <button
            onClick={() => setFilter("completed")}
            className={`px-4 py-2 rounded transition-all ${
              filter === "completed"
                ? "bg-blue-500 text-white shadow-md transform scale-105"
                : "bg-gray-200 hover:bg-gray-300"
            }`}
          >
            Completed
          </button>
        </div>
        <div className="text-sm text-gray-600">
          {tasks.length} {tasks.length === 1 ? "task" : "tasks"}
        </div>
      </div>

      <div className="animate-slide-up">
        <TaskForm onTaskCreated={handleTaskCreated} />
      </div>

      {loading ? (
        <div className="space-y-4 animate-fade-in">
          <LoadingSkeleton />
          <LoadingSkeleton />
          <LoadingSkeleton />
        </div>
      ) : (
        <div className="animate-fade-in">
          <TaskList
            tasks={tasks}
            onTaskUpdated={handleTaskUpdated}
            onTaskDeleted={handleTaskDeleted}
            onTaskToggled={handleTaskToggled}
          />
        </div>
      )}
    </div>
  );
}