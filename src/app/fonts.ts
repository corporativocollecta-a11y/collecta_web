import { Geist, Geist_Mono } from "next/font/google";

/* Brand fonts, shared by the site and the legal pages (each has its own root layout). */
export const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
  display: "swap",
});

export const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
  display: "swap",
});

export const fontVars = `${geistSans.variable} ${geistMono.variable}`;
