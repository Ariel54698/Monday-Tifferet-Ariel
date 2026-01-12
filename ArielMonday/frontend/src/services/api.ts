import axios from "axios";

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://localhost:8000",
});

// Add token to requests if available
const token = localStorage.getItem('token')
if (token) {
  api.defaults.headers.common['Authorization'] = `Bearer ${token}`
}

// API endpoints
export const authApi = {
  login: (email: string, password: string) =>
    api.post('/auth/login', { email, password }),
  register: (email: string, username: string, password: string, fullName?: string) =>
    api.post('/auth/register', { email, username, password, full_name: fullName }),
  getMe: () => api.get('/auth/me'),
}

export const workspacesApi = {
  getAll: () => api.get('/workspaces'),
  getById: (id: string) => api.get(`/workspaces/${id}`),
  create: (data: { name: string; description?: string }) =>
    api.post('/workspaces', data),
  update: (id: string, data: { name?: string; description?: string; member_ids?: string[] }) =>
    api.put(`/workspaces/${id}`, data),
  delete: (id: string) => api.delete(`/workspaces/${id}`),
}

export const boardsApi = {
  getAll: (workspaceId?: string) =>
    api.get('/boards', { params: workspaceId ? { workspace_id: workspaceId } : {} }),
  getById: (id: string) => api.get(`/boards/${id}`),
  create: (data: { name: string; description?: string; workspace_id: string }) =>
    api.post('/boards', data),
  update: (id: string, data: { name?: string; description?: string }) =>
    api.put(`/boards/${id}`, data),
  delete: (id: string) => api.delete(`/boards/${id}`),
}

export const groupsApi = {
  getByBoard: (boardId: string) => api.get(`/groups/board/${boardId}`),
  create: (data: { name: string; board_id: string; position?: number; color?: string }) =>
    api.post('/groups', data),
  update: (id: string, data: { name?: string; position?: number; color?: string }) =>
    api.put(`/groups/${id}`, data),
  delete: (id: string) => api.delete(`/groups/${id}`),
}

export const itemsApi = {
  getAll: (params?: { board_id?: string; group_id?: string; status?: string; assigned_to?: string }) =>
    api.get('/items', { params }),
  getById: (id: string) => api.get(`/items/${id}`),
  create: (data: {
    name: string
    board_id: string
    group_id: string
    status?: string
    priority?: string
    due_date?: string
    notes?: string
  }) => api.post('/items', data),
  update: (id: string, data: {
    name?: string
    group_id?: string
    status?: string
    priority?: string
    due_date?: string
    notes?: string
    assigned_user_ids?: string[]
  }) => api.put(`/items/${id}`, data),
  delete: (id: string) => api.delete(`/items/${id}`),
  addComment: (id: string, text: string) =>
    api.post(`/items/${id}/comments`, { text }),
  assignUser: (id: string, userId: string) =>
    api.post(`/items/${id}/assign`, null, { params: { user_id: userId } }),
}

export const subitemsApi = {
  getByItem: (itemId: string) => api.get(`/subitems/item/${itemId}`),
  create: (data: { name: string; item_id: string }) => api.post('/subitems', data),
  update: (id: string, data: { name?: string; is_completed?: boolean }) =>
    api.put(`/subitems/${id}`, data),
  delete: (id: string) => api.delete(`/subitems/${id}`),
}

export const activityApi = {
  getAll: (params?: { entity_type?: string; entity_id?: string; limit?: number }) =>
    api.get('/activity', { params }),
}

