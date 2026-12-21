import type { Metadata } from "next";
import Providers from "./providers";
import "./globals.css";

export const metadata: Metadata = {
  title: "SyncBoard | Project & Team Management",
  description:
    "Sync your team. Simplify your work. Manage projects, tasks, teams and progress with SyncBoard.",
  applicationName: "SyncBoard",
  keywords: [
    "SyncBoard",
    "Project Management",
    "Task Management",
    "Team Collaboration",
    "Productivity",
  ],
  authors: [{ name: "Naveen Kumar" }],
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="antialiased">
        <Providers>
          {children}
        </Providers>
      </body>
    </html>
  );
}
