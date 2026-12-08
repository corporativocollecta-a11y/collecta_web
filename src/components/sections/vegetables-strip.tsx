import type { Lang, Copy } from "@/lib/i18n";

/* Vegetables we grow and sell, as a moving strip under the traceability showcase.
   Same look as the hero ticker. The words are what buyers type into search engines
   (Google suggestions, Dec 2026), so they are real, visible text: the first copy is a
   list that crawlers and screen readers read, the second copy only loops the animation. */
const T: Copy<{ label: string; items: string[] }> = {
  en: {
    label: "Our vegetables",
    items: [
      "Broccoli crowns",
      "Iceberg lettuce",
      "Green cabbage",
      "Carrots",
      "Spinach",
      "Cilantro",
      "Tomatillo",
      "Poblano peppers",
      "Serrano peppers",
      "Jalapeño",
      "Celery",
      "Beets",
      "Wholesale produce from Mexico",
      "Direct from growers",
    ],
  },
  es: {
    label: "Nuestras hortalizas",
    items: [
      "Brócoli",
      "Lechuga iceberg",
      "Repollo",
      "Zanahoria",
      "Espinaca",
      "Cilantro",
      "Tomate verde",
      "Chile poblano",
      "Chile serrano",
      "Chile jalapeño",
      "Apio",
      "Betabel",
      "Hortalizas al mayoreo",
      "Directo del productor",
    ],
  },
};

export function VegetablesStrip({ lang }: { lang: Lang }) {
  const t = T[lang];
  const item = "eyebrow flex shrink-0 items-center gap-10 whitespace-nowrap";
  return (
    <section
      aria-labelledby="hortalizas"
      className="border-y border-(--line) bg-background/70 backdrop-blur-sm"
    >
      <h2 id="hortalizas" className="sr-only">{t.label}</h2>
      <div className="flex overflow-hidden py-4">
        <div className="marquee-track flex shrink-0 gap-10 pr-10">
          <ul className="flex shrink-0 gap-10">
            {t.items.map((v) => (
              <li key={v} className={item}>
                {v} <span className="text-primary" aria-hidden>✳</span>
              </li>
            ))}
          </ul>
          <ul className="flex shrink-0 gap-10" aria-hidden>
            {t.items.map((v) => (
              <li key={v} className={item}>
                {v} <span className="text-primary">✳</span>
              </li>
            ))}
          </ul>
        </div>
      </div>
    </section>
  );
}
