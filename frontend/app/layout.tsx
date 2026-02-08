import type { ReactNode } from "react";
import "./globals.css";
import { ToastProvider } from "@/lib/toast";
import { AuthProvider } from "@/components/AuthProvider";

export const metadata = {
  title: "Todo App",
  description: "A full-featured todo application",
};

export default function RootLayout({
  children,
}: {
  children: ReactNode;
}) {
  return (
    <html lang="en">
      <body className="bg-gray-100 min-h-screen">
        <AuthProvider>
          <ToastProvider>
            <div className="container mx-auto px-4 py-8">
              {children}
            </div>
          </ToastProvider>
        </AuthProvider>
      </body>
    </html>
  );
}