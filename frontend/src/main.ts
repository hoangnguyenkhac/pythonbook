import './styles.css';
import { bookApi, type AuthUser } from './api/client';
import { renderLandingGate } from './book/landingGate';
import { PythonBookApp } from './book/bookApp';
import { AdminDashboardView } from './admin/adminDashboard';

const appEl = document.querySelector<HTMLElement>('#app')!;

async function bootApp(): Promise<void> {
  appEl.innerHTML = `
    <div class="boot-loader">
      <img src="./logo-ai-robotic.png" alt="AI Robotic" class="boot-logo" />
      <div class="boot-text">Đang tải Sách Python — Trung tâm AI Robotic...</div>
    </div>
  `;

  const user = await bookApi.checkMe();
  if (!user) {
    showLanding();
  } else {
    routeByRole(user);
  }
}

function showLanding(): void {
  renderLandingGate(appEl, (user) => routeByRole(user));
}

function routeByRole(user: AuthUser): void {
  const handleLogout = async () => {
    await bookApi.logout();
    showLanding();
  };

  if (user.role === 'admin') {
    const openAdmin = () => {
      new AdminDashboardView(appEl, user, {
        onOpenBookPreview: () => {
          new PythonBookApp(appEl, {
            user,
            onLogout: handleLogout,
            onBackToAdmin: openAdmin
          });
        },
        onLogout: handleLogout
      });
    };
    openAdmin();
    return;
  }

  // Student role -> strictly student book workspace
  new PythonBookApp(appEl, {
    user,
    onLogout: handleLogout
  });
}

void bootApp();
