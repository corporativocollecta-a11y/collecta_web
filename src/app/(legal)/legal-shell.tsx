import Image from "next/image";
import type { ReactNode } from "react";
import { HOME, LEGAL, type Copy, type Lang } from "@/lib/i18n";

const T: Copy<{ home: string; back: string; other: string }> = {
  en: { home: "Collecta, home", back: "Back to home", other: "Español" },
  es: { home: "Collecta, inicio", back: "Volver al inicio", other: "English" },
};

/* Shared frame for the legal pages in both languages: the brand bar and a readable column.
   Plain links, since each language has its own root layout. */
export function LegalShell({ lang, page, children }: { lang: Lang; page: "privacy" | "terms"; children: ReactNode }) {
  const t = T[lang];
  const other: Lang = lang === "en" ? "es" : "en";
  const link = "press inline-flex min-h-11 items-center text-sm text-foreground/75 hover:text-foreground";
  return (
    <>
      <header className="border-b border-(--line)">
        <div className="page-col flex h-16 items-center justify-between gap-6">
          <a href={HOME[lang]} className="press flex items-center" aria-label={t.home}>
            <Image
              src="/images/logo.png"
              alt="Collecta"
              width={140}
              height={33}
              loading="eager"
              style={{ width: "auto" }}
              className="h-7 w-auto brightness-0 invert"
            />
          </a>
          <div className="flex items-center gap-5 sm:gap-7">
            <a href={LEGAL[other][page]} hrefLang={other} lang={other} className={link}>
              {t.other}
            </a>
            <a href={HOME[lang]} className={link}>
              {t.back}
            </a>
          </div>
        </div>
      </header>
      <main className="page-col py-16 sm:py-24">
        <article className="legal mx-auto max-w-3xl">{children}</article>
      </main>
    </>
  );
}
