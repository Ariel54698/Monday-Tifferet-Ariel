import { useNavigate } from 'react-router-dom'
import styled from 'styled-components'
import { Workspace, User } from '../types'

const SidebarContainer = styled.div`
  width: 250px;
  background: #1e1e2e;
  color: white;
  padding: 1.5rem;
  display: flex;
  flex-direction: column;
  height: 100vh;
  position: sticky;
  top: 0;
`

const Logo = styled.div`
  font-size: 1.5rem;
  font-weight: bold;
  margin-bottom: 2rem;
  color: #667eea;
`

const Section = styled.div`
  margin-bottom: 2rem;
`

const SectionTitle = styled.div`
  font-size: 0.75rem;
  text-transform: uppercase;
  color: #888;
  margin-bottom: 0.75rem;
  font-weight: 600;
`

const WorkspaceItem = styled.div<{ active: boolean }>`
  padding: 0.75rem;
  border-radius: 6px;
  cursor: pointer;
  margin-bottom: 0.5rem;
  background: ${props => props.active ? '#667eea' : 'transparent'};
  transition: background 0.2s;
  &:hover {
    background: ${props => props.active ? '#5568d3' : '#2a2a3e'};
  }
`

const UserSection = styled.div`
  margin-top: auto;
  padding-top: 1.5rem;
  border-top: 1px solid #333;
`

const UserInfo = styled.div`
  display: flex;
  align-items: center;
  gap: 0.75rem;
  margin-bottom: 1rem;
`

const UserAvatar = styled.div`
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: #667eea;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
`

const UserName = styled.div`
  font-weight: 600;
`

const LogoutButton = styled.button`
  width: 100%;
  padding: 0.75rem;
  background: transparent;
  color: white;
  border: 1px solid #444;
  border-radius: 6px;
  cursor: pointer;
  transition: background 0.2s;
  &:hover {
    background: #2a2a3e;
  }
`

interface SidebarProps {
  workspaces: Workspace[]
  selectedWorkspaceId: string | null
  onSelectWorkspace: (workspaceId: string | null) => void
  user: User | null
  onLogout: () => void
}

function Sidebar({ workspaces, selectedWorkspaceId, onSelectWorkspace, user, onLogout }: SidebarProps) {
  const navigate = useNavigate()

  return (
    <SidebarContainer>
      <Logo onClick={() => navigate('/dashboard')} style={{ cursor: 'pointer' }}>
        Monday Clone
      </Logo>

      <Section>
        <SectionTitle>Workspaces</SectionTitle>
        {workspaces.map((workspace) => (
          <WorkspaceItem
            key={workspace.id}
            active={selectedWorkspaceId === workspace.id}
            onClick={() => onSelectWorkspace(workspace.id)}
          >
            {workspace.name}
          </WorkspaceItem>
        ))}
      </Section>

      <UserSection>
        <UserInfo>
          <UserAvatar>
            {user?.username?.charAt(0).toUpperCase() || 'U'}
          </UserAvatar>
          <div>
            <UserName>{user?.username || 'User'}</UserName>
            <div style={{ fontSize: '0.75rem', color: '#888' }}>{user?.email}</div>
          </div>
        </UserInfo>
        <LogoutButton onClick={onLogout}>Logout</LogoutButton>
      </UserSection>
    </SidebarContainer>
  )
}

export default Sidebar

