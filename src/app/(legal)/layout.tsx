import type { Viewport } from "next";
import "../globals.css";
import { fontVars } from "../fonts";

/* Root layout for the Spanish legal pages (/privacidad, /terminos). The English versions
   are in (legal-en), at /privacy and /terms. */

export const viewport: Viewport = { themeColor: "#0b120d" };

export default function LegalLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="es" className={`${fontVars} antialiased`}>
      <body className="min-h-dvh text-foreground">{children}</body>
    </html>
  );
}
