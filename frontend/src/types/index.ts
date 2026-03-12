export type User = {
  id: number;
  email: string;
  full_name: string;
  is_active: boolean;
};

export type LoginCredentials = {
  email: string;
  password: string;
};

export type RegisterData = {
  email: string;
  password: string;
  full_name: string;
};

export type TokenResponse = {
  access_token: string;
  token_type: string;
};

export type Todo = {
  id: number;
  title: string;
  description: string | null;
  completed: boolean;
  user_id: number;
  created_at: string;
  updated_at: string;
};

export type TodoCreate = {
  title: string;
  description?: string;
};

export type TodoUpdate = {
  title?: string;
  description?: string;
  completed?: boolean;
};
