import { useState } from 'react'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { useNavigate } from 'react-router-dom'
import { useAuth } from '../contexts/AuthContext'
import { workspacesApi, boardsApi } from '../services/api'
import Sidebar from '../components/Sidebar'
import styled from 'styled-components'

const Container = styled.div`
  display: flex;
  min-height: 100vh;
`

const MainContent = styled.div`
  flex: 1;
  padding: 2rem;
  background: #f4f5f8;
`

const Header = styled.div`
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
`

const Title = styled.h1`
  font-size: 2rem;
  color: #333;
`

const Button = styled.button`
  padding: 0.75rem 1.5rem;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 6px;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s;
  &:hover {
    background: #5568d3;
  }
`

const BoardsGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 1.5rem;
`

const BoardCard = styled.div`
  background: white;
  padding: 1.5rem;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  cursor: pointer;
  transition: transform 0.2s, box-shadow 0.2s;
  &:hover {
    transform: translateY(-4px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  }
`

const BoardName = styled.h3`
  font-size: 1.25rem;
  margin-bottom: 0.5rem;
  color: #333;
`

const BoardDescription = styled.p`
  color: #666;
  font-size: 0.875rem;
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

const ModalTitle = styled.h2`
  margin-bottom: 1.5rem;
  color: #333;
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

const ButtonGroup = styled.div`
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
  margin-top: 1rem;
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

function Dashboard() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()
  const queryClient = useQueryClient()
  const [showBoardModal, setShowBoardModal] = useState(false)
  const [boardName, setBoardName] = useState('')
  const [boardDescription, setBoardDescription] = useState('')
  const [selectedWorkspaceId, setSelectedWorkspaceId] = useState<string | null>(null)

  const { data: workspaces } = useQuery({
    queryKey: ['workspaces'],
    queryFn: () => workspacesApi.getAll().then(res => res.data),
  })

  const { data: boards } = useQuery({
    queryKey: ['boards', selectedWorkspaceId],
    queryFn: () => boardsApi.getAll(selectedWorkspaceId || undefined).then(res => res.data),
  })

  const createBoardMutation = useMutation({
    mutationFn: (data: { name: string; description?: string; workspace_id: string }) =>
      boardsApi.create(data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['boards'] })
      setShowBoardModal(false)
      setBoardName('')
      setBoardDescription('')
    },
  })

  const handleCreateBoard = (e: React.FormEvent) => {
    e.preventDefault()
    if (!selectedWorkspaceId) {
      alert('Please select a workspace first')
      return
    }
    createBoardMutation.mutate({
      name: boardName,
      description: boardDescription || undefined,
      workspace_id: selectedWorkspaceId,
    })
  }

  return (
    <Container>
      <Sidebar
        workspaces={workspaces || []}
        selectedWorkspaceId={selectedWorkspaceId}
        onSelectWorkspace={setSelectedWorkspaceId}
        user={user}
        onLogout={logout}
      />
      <MainContent>
        <Header>
          <Title>Boards</Title>
          <Button onClick={() => setShowBoardModal(true)}>+ New Board</Button>
        </Header>

        <BoardsGrid>
          {boards?.map((board: any) => (
            <BoardCard key={board.id} onClick={() => navigate(`/board/${board.id}`)}>
              <BoardName>{board.name}</BoardName>
              {board.description && <BoardDescription>{board.description}</BoardDescription>}
            </BoardCard>
          ))}
        </BoardsGrid>

        {boards?.length === 0 && (
          <div style={{ textAlign: 'center', padding: '3rem', color: '#666' }}>
            No boards yet. Create your first board to get started!
          </div>
        )}

        <Modal show={showBoardModal}>
          <ModalContent>
            <ModalTitle>Create New Board</ModalTitle>
            <Form onSubmit={handleCreateBoard}>
              <Input
                type="text"
                placeholder="Board Name"
                value={boardName}
                onChange={(e) => setBoardName(e.target.value)}
                required
              />
              <TextArea
                placeholder="Description (optional)"
                value={boardDescription}
                onChange={(e) => setBoardDescription(e.target.value)}
              />
              <ButtonGroup>
                <CancelButton type="button" onClick={() => setShowBoardModal(false)}>
                  Cancel
                </CancelButton>
                <Button type="submit">Create Board</Button>
              </ButtonGroup>
            </Form>
          </ModalContent>
        </Modal>
      </MainContent>
    </Container>
  )
}

export default Dashboard

