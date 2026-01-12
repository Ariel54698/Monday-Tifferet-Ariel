import React, { useState } from 'react'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { groupsApi, itemsApi } from '../services/api'
import { Group, Item } from '../types'
import styled from 'styled-components'

const TableContainer = styled.div`
  background: white;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
`

const Table = styled.table`
  width: 100%;
  border-collapse: collapse;
`

const TableHeader = styled.thead`
  background: #f8f9fa;
`

const TableRow = styled.tr`
  border-bottom: 1px solid #e0e0e0;
  &:hover {
    background: #f8f9fa;
  }
`

const TableHeaderCell = styled.th`
  padding: 1rem;
  text-align: left;
  font-weight: 600;
  color: #333;
  font-size: 0.875rem;
  text-transform: uppercase;
`

const TableCell = styled.td`
  padding: 1rem;
  color: #333;
`

const StatusSelect = styled.select`
  padding: 0.5rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.875rem;
  cursor: pointer;
`

const PriorityBadge = styled.span<{ priority: string }>`
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.75rem;
  font-weight: 600;
  background: ${props => {
    if (props.priority === 'High') return '#fee';
    if (props.priority === 'Medium') return '#ffeaa7';
    return '#d5f4e6';
  }};
  color: ${props => {
    if (props.priority === 'High') return '#c0392b';
    if (props.priority === 'Medium') return '#f39c12';
    return '#27ae60';
  }};
`

const AddButton = styled.button`
  margin: 1rem;
  padding: 0.75rem 1.5rem;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 6px;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  &:hover {
    background: #5568d3;
  }
`

const Modal = styled.div<{ show: boolean }>`
  display: ${props => props.show ? 'flex' : 'none'};
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  align-items: center;
  justify-content: center;
  z-index: 1000;
`

const ModalContent = styled.div`
  background: white;
  padding: 2rem;
  border-radius: 12px;
  width: 90%;
  max-width: 500px;
`

const Form = styled.form`
  display: flex;
  flex-direction: column;
  gap: 1rem;
`

const Input = styled.input`
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 1rem;
  &:focus {
    outline: none;
    border-color: #667eea;
  }
`

const TextArea = styled.textarea`
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 1rem;
  min-height: 100px;
  resize: vertical;
  &:focus {
    outline: none;
    border-color: #667eea;
  }
`

const Select = styled.select`
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 1rem;
  &:focus {
    outline: none;
    border-color: #667eea;
  }
`

const ButtonGroup = styled.div`
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
  margin-top: 1rem;
`

const Button = styled.button`
  padding: 0.75rem 1.5rem;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 6px;
  font-size: 1rem;
  cursor: pointer;
  &:hover {
    background: #5568d3;
  }
`

const CancelButton = styled.button`
  padding: 0.75rem 1.5rem;
  background: #e0e0e0;
  color: #333;
  border: none;
  border-radius: 6px;
  font-size: 1rem;
  cursor: pointer;
  &:hover {
    background: #d0d0d0;
  }
`

interface TaskTableProps {
  boardId: string
}

function TaskTable({ boardId }: TaskTableProps) {
  const [showModal, setShowModal] = useState(false)
  const [formData, setFormData] = useState({
    name: '',
    group_id: '',
    status: 'Not Started',
    priority: 'Medium',
    notes: '',
  })
  const queryClient = useQueryClient()

  const { data: groups } = useQuery({
    queryKey: ['groups', boardId],
    queryFn: () => groupsApi.getByBoard(boardId).then(res => res.data),
  })

  const { data: items } = useQuery({
    queryKey: ['items', boardId],
    queryFn: () => itemsApi.getAll({ board_id: boardId }).then(res => res.data),
  })

  const createItemMutation = useMutation({
    mutationFn: (data: any) => itemsApi.create({ ...data, board_id: boardId }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['items', boardId] })
      setShowModal(false)
      setFormData({ name: '', group_id: '', status: 'Not Started', priority: 'Medium', notes: '' })
    },
  })

  const updateItemMutation = useMutation({
    mutationFn: ({ id, data }: { id: string; data: any }) => itemsApi.update(id, data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['items', boardId] })
    },
  })

  const handleCreateItem = (e: React.FormEvent) => {
    e.preventDefault()
    if (!formData.group_id) {
      alert('Please select a group')
      return
    }
    createItemMutation.mutate(formData)
  }

  const handleStatusChange = (itemId: string, newStatus: string) => {
    updateItemMutation.mutate({ id: itemId, data: { status: newStatus } })
  }

  // Group items by group_id
  const itemsByGroup = items?.reduce((acc: Record<string, Item[]>, item: Item) => {
    if (!acc[item.group_id]) {
      acc[item.group_id] = []
    }
    acc[item.group_id].push(item)
    return acc
  }, {}) || {}

  return (
    <>
      <AddButton onClick={() => setShowModal(true)}>+ Add Task</AddButton>
      <TableContainer>
        <Table>
          <TableHeader>
            <TableRow>
              <TableHeaderCell>Task Name</TableHeaderCell>
              <TableHeaderCell>Owner</TableHeaderCell>
              <TableHeaderCell>Status</TableHeaderCell>
              <TableHeaderCell>Priority</TableHeaderCell>
              <TableHeaderCell>Due Date</TableHeaderCell>
              <TableHeaderCell>Notes</TableHeaderCell>
            </TableRow>
          </TableHeader>
          <tbody>
            {groups?.map((group: Group) => (
              <React.Fragment key={group.id}>
                {itemsByGroup[group.id]?.map((item: Item) => (
                  <TableRow key={item.id}>
                    <TableCell>{item.name}</TableCell>
                    <TableCell>{item.owner_id ? 'Owner' : '-'}</TableCell>
                    <TableCell>
                      <StatusSelect
                        value={item.status}
                        onChange={(e) => handleStatusChange(item.id, e.target.value)}
                      >
                        <option value="Not Started">Not Started</option>
                        <option value="In Progress">In Progress</option>
                        <option value="Done">Done</option>
                      </StatusSelect>
                    </TableCell>
                    <TableCell>
                      <PriorityBadge priority={item.priority}>{item.priority}</PriorityBadge>
                    </TableCell>
                    <TableCell>
                      {item.due_date ? new Date(item.due_date).toLocaleDateString() : '-'}
                    </TableCell>
                    <TableCell>{item.notes || '-'}</TableCell>
                  </TableRow>
                ))}
              </React.Fragment>
            ))}
          </tbody>
        </Table>
      </TableContainer>

      <Modal show={showModal}>
        <ModalContent>
          <h2>Create New Task</h2>
          <Form onSubmit={handleCreateItem}>
            <Input
              type="text"
              placeholder="Task Name"
              value={formData.name}
              onChange={(e) => setFormData({ ...formData, name: e.target.value })}
              required
            />
            <Select
              value={formData.group_id}
              onChange={(e) => setFormData({ ...formData, group_id: e.target.value })}
              required
            >
              <option value="">Select Group</option>
              {groups?.map((group: Group) => (
                <option key={group.id} value={group.id}>
                  {group.name}
                </option>
              ))}
            </Select>
            <Select
              value={formData.status}
              onChange={(e) => setFormData({ ...formData, status: e.target.value })}
            >
              <option value="Not Started">Not Started</option>
              <option value="In Progress">In Progress</option>
              <option value="Done">Done</option>
            </Select>
            <Select
              value={formData.priority}
              onChange={(e) => setFormData({ ...formData, priority: e.target.value })}
            >
              <option value="Low">Low</option>
              <option value="Medium">Medium</option>
              <option value="High">High</option>
            </Select>
            <TextArea
              placeholder="Notes (optional)"
              value={formData.notes}
              onChange={(e) => setFormData({ ...formData, notes: e.target.value })}
            />
            <ButtonGroup>
              <CancelButton type="button" onClick={() => setShowModal(false)}>
                Cancel
              </CancelButton>
              <Button type="submit">Create Task</Button>
            </ButtonGroup>
          </Form>
        </ModalContent>
      </Modal>
    </>
  )
}

export default TaskTable

