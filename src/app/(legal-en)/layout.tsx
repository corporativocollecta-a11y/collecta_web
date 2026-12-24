import type { Viewport } from "next";
import "../globals.css";
import { fontVars } from "../fonts";

/* Root layout for the English legal pages (/privacy, /terms). Their Spanish originals live
   in (legal); each language has its own root layout so <html lang> is right. */

export const viewport: Viewport = { themeColor: "#0b120d" };

export default function LegalLayoutEn({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={`${fontVars} antialiased`}>
      <body className="min-h-dvh text-foreground">{children}</body>
    </html>
  );
}
