/* Two languages: English is the default and lives at "/", Spanish at "/es".
   Components keep their own copy as { en, es } objects next to the markup, so a text
   and its translation are always edited together. */

export const LANGS = ["en", "es"] as const;
export type Lang = (typeof LANGS)[number];
export const DEFAULT_LANG: Lang = "en";

export const isLang = (s: string): s is Lang =>
  (LANGS as readonly string[]).includes(s);

/** the home URL of each language */
export const HOME: Record<Lang, string> = { en: "/", es: "/es" };

/** copy object with one entry per language */
export type Copy<T> = Record<Lang, T>;

/** the legal pages: one address per language */
export const LEGAL: Record<Lang, { privacy: string; terms: string }> = {
  en: { privacy: "/privacy", terms: "/terms" },
  es: { privacy: "/privacidad", terms: "/terminos" },
};

/** hreflang sets for the legal pages */
export const LEGAL_ALTERNATES = {
  privacy: { en: LEGAL.en.privacy, es: LEGAL.es.privacy },
  terms: { en: LEGAL.en.terms, es: LEGAL.es.terms },
};
