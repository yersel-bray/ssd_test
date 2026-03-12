import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import { todoService } from "@/services/todoService";
import type { TodoCreate, TodoUpdate } from "@/types";

export const useTodos = () => {
  return useQuery({
    queryKey: ["todos"],
    queryFn: todoService.getAll,
    staleTime: 30 * 1000,
  });
};

export const useCreateTodo = () => {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (data: TodoCreate) => todoService.create(data),
    onSuccess: () => {
      void queryClient.invalidateQueries({ queryKey: ["todos"] });
    },
  });
};

export const useUpdateTodo = () => {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: ({ id, data }: { id: number; data: TodoUpdate }) =>
      todoService.update(id, data),
    onSuccess: () => {
      void queryClient.invalidateQueries({ queryKey: ["todos"] });
    },
  });
};

export const useDeleteTodo = () => {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (id: number) => todoService.delete(id),
    onSuccess: () => {
      void queryClient.invalidateQueries({ queryKey: ["todos"] });
    },
  });
};
