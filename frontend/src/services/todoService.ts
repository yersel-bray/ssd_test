import { apiClient } from "@/config/api";
import type { Todo, TodoCreate, TodoUpdate } from "@/types";

export const todoService = {
  getAll: async (): Promise<Todo[]> => {
    const response = await apiClient.get<Todo[]>("/api/v1/todos/");
    return response.data;
  },

  getById: async (id: number): Promise<Todo> => {
    const response = await apiClient.get<Todo>(`/api/v1/todos/${id}`);
    return response.data;
  },

  create: async (data: TodoCreate): Promise<Todo> => {
    const response = await apiClient.post<Todo>("/api/v1/todos/", data);
    return response.data;
  },

  update: async (id: number, data: TodoUpdate): Promise<Todo> => {
    const response = await apiClient.put<Todo>(`/api/v1/todos/${id}`, data);
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/api/v1/todos/${id}`);
  },
};
