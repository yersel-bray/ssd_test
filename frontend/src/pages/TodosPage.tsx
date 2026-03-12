import { type FormEvent, useState } from "react";

import { Button } from "@/components/ui/Button";
import { useAuth } from "@/contexts/AuthContext";
import {
  useCreateTodo,
  useDeleteTodo,
  useTodos,
  useUpdateTodo,
} from "@/hooks/useTodos";
import type { Todo } from "@/types";

export const TodosPage = (): React.ReactNode => {
  const { user, logout } = useAuth();
  const { data: todos, isLoading, error } = useTodos();
  const createTodo = useCreateTodo();
  const updateTodo = useUpdateTodo();
  const deleteTodo = useDeleteTodo();

  const [newTitle, setNewTitle] = useState("");
  const [newDescription, setNewDescription] = useState("");
  const [editingTodo, setEditingTodo] = useState<Todo | null>(null);
  const [editTitle, setEditTitle] = useState("");
  const [editDescription, setEditDescription] = useState("");

  const handleCreate = (e: FormEvent) => {
    e.preventDefault();
    if (!newTitle.trim()) return;

    createTodo.mutate(
      {
        title: newTitle.trim(),
        description: newDescription.trim() || undefined,
      },
      {
        onSuccess: () => {
          setNewTitle("");
          setNewDescription("");
        },
      },
    );
  };

  const handleToggleComplete = (todo: Todo) => {
    updateTodo.mutate({
      id: todo.id,
      data: { completed: !todo.completed },
    });
  };

  const handleStartEdit = (todo: Todo) => {
    setEditingTodo(todo);
    setEditTitle(todo.title);
    setEditDescription(todo.description ?? "");
  };

  const handleSaveEdit = (e: FormEvent) => {
    e.preventDefault();
    if (!editingTodo || !editTitle.trim()) return;

    updateTodo.mutate(
      {
        id: editingTodo.id,
        data: {
          title: editTitle.trim(),
          description: editDescription.trim() || undefined,
        },
      },
      {
        onSuccess: () => setEditingTodo(null),
      },
    );
  };

  const handleDelete = (id: number) => {
    deleteTodo.mutate(id);
  };

  if (isLoading) {
    return (
      <div className="flex min-h-screen items-center justify-center">
        <p className="text-gray-500">Loading todos...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="flex min-h-screen items-center justify-center">
        <p className="text-red-500">Failed to load todos.</p>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-white shadow-sm">
        <div className="mx-auto flex max-w-3xl items-center justify-between px-4 py-4">
          <h1 className="text-xl font-bold text-gray-900">My Todos</h1>
          <div className="flex items-center gap-4">
            <span className="text-sm text-gray-600" data-testid="user-name">
              {user?.full_name}
            </span>
            <Button
              variant="secondary"
              onClick={logout}
              data-testid="logout-button"
            >
              Logout
            </Button>
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-3xl px-4 py-8">
        <form
          onSubmit={handleCreate}
          className="mb-8 rounded-lg bg-white p-4 shadow-sm"
          data-testid="todo-form"
        >
          <div className="mb-3">
            <input
              type="text"
              placeholder="What needs to be done?"
              value={newTitle}
              onChange={(e) => setNewTitle(e.target.value)}
              className="w-full rounded-md border border-gray-300 px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
              data-testid="todo-title-input"
            />
          </div>
          <div className="mb-3">
            <input
              type="text"
              placeholder="Description (optional)"
              value={newDescription}
              onChange={(e) => setNewDescription(e.target.value)}
              className="w-full rounded-md border border-gray-300 px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
              data-testid="todo-description-input"
            />
          </div>
          <Button
            type="submit"
            disabled={createTodo.isPending || !newTitle.trim()}
            data-testid="add-todo-button"
          >
            Add Todo
          </Button>
        </form>

        <div className="space-y-3" data-testid="todo-list">
          {todos?.length === 0 && (
            <p className="text-center text-gray-500" data-testid="empty-state">
              No todos yet. Add one above!
            </p>
          )}

          {todos?.map((todo) => (
            <div
              key={todo.id}
              className="flex items-center gap-3 rounded-lg bg-white p-4 shadow-sm"
              data-testid={`todo-item-${todo.id}`}
            >
              {editingTodo?.id === todo.id ? (
                <form
                  onSubmit={handleSaveEdit}
                  className="flex flex-1 gap-2"
                  data-testid="edit-form"
                >
                  <input
                    type="text"
                    value={editTitle}
                    onChange={(e) => setEditTitle(e.target.value)}
                    className="flex-1 rounded-md border border-gray-300 px-2 py-1"
                    data-testid="edit-title-input"
                  />
                  <input
                    type="text"
                    value={editDescription}
                    onChange={(e) => setEditDescription(e.target.value)}
                    placeholder="Description"
                    className="flex-1 rounded-md border border-gray-300 px-2 py-1"
                    data-testid="edit-description-input"
                  />
                  <Button type="submit" data-testid="save-edit-button">
                    Save
                  </Button>
                  <Button
                    type="button"
                    variant="secondary"
                    onClick={() => setEditingTodo(null)}
                    data-testid="cancel-edit-button"
                  >
                    Cancel
                  </Button>
                </form>
              ) : (
                <>
                  <input
                    type="checkbox"
                    checked={todo.completed}
                    onChange={() => handleToggleComplete(todo)}
                    className="h-5 w-5 rounded border-gray-300"
                    aria-label={`Mark "${todo.title}" as ${todo.completed ? "incomplete" : "complete"}`}
                    data-testid={`todo-checkbox-${todo.id}`}
                  />
                  <div className="flex-1">
                    <p
                      className={`font-medium ${todo.completed ? "text-gray-400 line-through" : "text-gray-900"}`}
                      data-testid={`todo-title-${todo.id}`}
                    >
                      {todo.title}
                    </p>
                    {todo.description && (
                      <p
                        className="text-sm text-gray-500"
                        data-testid={`todo-description-${todo.id}`}
                      >
                        {todo.description}
                      </p>
                    )}
                  </div>
                  <Button
                    variant="secondary"
                    onClick={() => handleStartEdit(todo)}
                    data-testid={`edit-todo-${todo.id}`}
                  >
                    Edit
                  </Button>
                  <Button
                    variant="danger"
                    onClick={() => handleDelete(todo.id)}
                    data-testid={`delete-todo-${todo.id}`}
                  >
                    Delete
                  </Button>
                </>
              )}
            </div>
          ))}
        </div>
      </main>
    </div>
  );
};
