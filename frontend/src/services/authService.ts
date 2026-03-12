import { apiClient } from "@/config/api";
import type { LoginCredentials, RegisterData, TokenResponse, User } from "@/types";

export const authService = {
  register: async (data: RegisterData): Promise<User> => {
    const response = await apiClient.post<User>("/api/v1/auth/register", data);
    return response.data;
  },

  login: async (credentials: LoginCredentials): Promise<TokenResponse> => {
    const response = await apiClient.post<TokenResponse>(
      "/api/v1/auth/login",
      credentials,
    );
    return response.data;
  },

  getMe: async (): Promise<User> => {
    const response = await apiClient.get<User>("/api/v1/auth/me");
    return response.data;
  },
};
