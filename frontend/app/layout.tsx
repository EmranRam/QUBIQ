import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "QUBIQ",
  description: "A creative AI workspace across web and mobile.",
};

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
