import api from "./api";
import type { LoginRequest, RegisterRequest, TokenResponse } from "../types/api";

const TOKEN_KEY = "taskflow_token";

export function getToken(): string | null {
  return localStorage.getItem(TOKEN_KEY);
}

export function setToken(token: string): void {
  localStorage.setItem(TOKEN_KEY, token);
}

export function clearToken(): void {
  localStorage.removeItem(TOKEN_KEY);
}

export function isAuthenticated(): boolean {
  return getToken() !== null;
}

export async function login(credentials: LoginRequest): Promise<void> {
  const { data } = await api.post<TokenResponse>("/auth/login", credentials);
  setToken(data.access_token);
}

export async function register(payload: RegisterRequest): Promise<void> {
  const { data } = await api.post<TokenResponse>("/auth/register", payload);
  setToken(data.access_token);
}

export function logout(): void {
  clearToken();
  window.location.href = "/login";
}
