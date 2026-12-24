import type { MetadataRoute } from "next";
import { LANGS, LEGAL } from "@/lib/i18n";

const SITE = "https://collectaproduce.com";

export default function sitemap(): MetadataRoute.Sitemap {
  // the home page in both languages (English at the root), plus the legal pages in both
  const languages = { en: `${SITE}/`, es: `${SITE}/es` };
  return [
    { url: `${SITE}/`, changeFrequency: "monthly", priority: 1, alternates: { languages } },
    { url: `${SITE}/es`, changeFrequency: "monthly", priority: 0.9, alternates: { languages } },
    ...LANGS.flatMap((l) => (["privacy", "terms"] as const).map((p) => ({
      url: `${SITE}${LEGAL[l][p]}`,
      changeFrequency: "yearly" as const,
      priority: 0.4,
      alternates: { languages: { en: `${SITE}${LEGAL.en[p]}`, es: `${SITE}${LEGAL.es[p]}` } },
    }))),
  ];
}
