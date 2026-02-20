import { useState, useCallback } from "react";
import { login, register, logout, isAuthenticated } from "../services/auth";
import type { LoginRequest, RegisterRequest } from "../types/api";

export function useAuth() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleLogin = useCallback(async (credentials: LoginRequest) => {
    setLoading(true);
    setError(null);
    try {
      await login(credentials);
    } catch (e: any) {
      setError(e.response?.data?.detail || "Login failed");
    } finally {
      setLoading(false);
    }
  }, []);

  const handleRegister = useCallback(async (payload: RegisterRequest) => {
    setLoading(true);
    setError(null);
    try {
      await register(payload);
    } catch (e: any) {
      setError(e.response?.data?.detail || "Registration failed");
    } finally {
      setLoading(false);
    }
  }, []);

  return {
    isAuthenticated: isAuthenticated(),
    loading,
    error,
    login: handleLogin,
    register: handleRegister,
    logout,
  };
}
