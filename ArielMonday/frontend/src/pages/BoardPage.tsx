import { useParams } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { useAuth } from '../contexts/AuthContext'
import { workspacesApi, boardsApi } from '../services/api'
import Sidebar from '../components/Sidebar'
import TaskTable from '../components/TaskTable'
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
  margin-bottom: 2rem;
`

const Title = styled.h1`
  font-size: 2rem;
  color: #333;
  margin-bottom: 0.5rem;
`

const Description = styled.p`
  color: #666;
  font-size: 1rem;
`

function BoardPage() {
  const { boardId } = useParams<{ boardId: string }>()
  const { user, logout } = useAuth()
  const queryClient = useQueryClient()

  const { data: board } = useQuery({
    queryKey: ['board', boardId],
    queryFn: () => boardsApi.getById(boardId!).then(res => res.data),
    enabled: !!boardId,
  })

  const { data: workspaces } = useQuery({
    queryKey: ['workspaces'],
    queryFn: () => workspacesApi.getAll().then(res => res.data),
  })

  return (
    <Container>
      <Sidebar
        workspaces={workspaces || []}
        selectedWorkspaceId={board?.workspace_id || null}
        onSelectWorkspace={() => {}}
        user={user}
        onLogout={logout}
      />
      <MainContent>
        <Header>
          <Title>{board?.name || 'Loading...'}</Title>
          {board?.description && <Description>{board.description}</Description>}
        </Header>
        {boardId && <TaskTable boardId={boardId} />}
      </MainContent>
    </Container>
  )
}

export default BoardPage

