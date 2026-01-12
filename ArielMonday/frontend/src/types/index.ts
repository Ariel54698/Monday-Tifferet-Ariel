export interface User {
  id: string
  email: string
  username: string
  full_name?: string
  is_active: boolean
  is_admin: boolean
  created_at: string
}

export interface Workspace {
  id: string
  name: string
  description?: string
  owner_id: string
  member_ids: string[]
  created_at: string
  updated_at: string
}

export interface Board {
  id: string
  name: string
  description?: string
  workspace_id: string
  owner_id: string
  created_at: string
  updated_at: string
}

export interface Group {
  id: string
  name: string
  board_id: string
  position: number
  color?: string
  created_at: string
  updated_at: string
}

export interface Item {
  id: string
  name: string
  board_id: string
  group_id: string
  owner_id?: string
  assigned_user_ids: string[]
  status: string
  priority: string
  due_date?: string
  notes?: string
  comments: Comment[]
  file_attachments: string[]
  created_at: string
  updated_at: string
}

export interface Comment {
  text: string
  user_id: string
  created_at: string
}

export interface SubItem {
  id: string
  name: string
  item_id: string
  is_completed: boolean
  created_at: string
  updated_at: string
}

export interface ActivityLog {
  id: string
  user_id: string
  action: string
  entity_type: string
  entity_id: string
  details?: Record<string, any>
  created_at: string
}

