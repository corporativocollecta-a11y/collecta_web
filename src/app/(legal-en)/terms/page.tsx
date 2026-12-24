import type { Metadata } from "next";
import { LegalShell } from "../../(legal)/legal-shell";
import { LEGAL_ALTERNATES } from "@/lib/i18n";

export const metadata: Metadata = {
  metadataBase: new URL("https://collectaproduce.com"),
  title: "Terms and Conditions | Collecta",
  description:
    "Terms and conditions for using collectaproduce.com, operated by Collecta Produce LLC.",
  alternates: { canonical: "/terms", languages: LEGAL_ALTERNATES.terms },
};

/* Translation of /terminos, section by section. Change both together. */
export default function Page() {
  return (
    <LegalShell lang="en" page="terms">
      <h1>Terms and Conditions</h1>
      <p><strong>Collecta Produce LLC</strong></p>
      <p><strong>Final version: May 2026</strong></p>
      <h2>1. Corporate Identity</h2>
      <p>Site operated by Collecta Produce LLC (EIN: 30-1388667). Collecta may operate in Mexico through Distribuidor Interactivo Tameme S.A.P.I. de C.V. (RFC: DIT200601QZ7), under its authority and control.</p>
      <h2>2. Acceptance of Terms</h2>
      <p>By using collectaproduce.com, you accept these Terms. If you do not accept them, do not continue.</p>
      <h2>3. Age Restriction</h2>
      <p>Exclusively for people over 18 years of age. You declare under oath that you are of legal age to enter into contracts.</p>
      <h2>4. Nature of the Website</h2>
      <p>B2B platform for business contact. It is not an automated store. Every transaction requires direct negotiation and a separate contract.</p>
      <h2>5. Informational Nature of the Content</h2>
      <p>All information (prices, specifications, availability) is for information only and may change without prior notice. It does not constitute a binding offer.</p>
      <h2>6. No Automatic Admission</h2>
      <p><strong>For Growers:</strong> Completing the form does not mean admission. Collecta chooses its growers. Written approval and a contract are required.</p>
      <p><strong>For Buyers:</strong> Collecta chooses its buyers by evaluating capacity, references and compliance. Acceptance is not guaranteed.</p>
      <h2>7. Regulatory Compliance</h2>
      <p>Buyers undertake to comply with ALL laws in their jurisdiction: import/export, customs, sanitary, labor, tax and environmental.</p>
      <h2>8. Confidentiality</h2>
      <p>Information about growers, capacities and volumes is CONFIDENTIAL. Redistribution is prohibited. A violation results in termination and legal action.</p>
      <h2>9. Account Security</h2>
      <p>Users are responsible for their credentials. Report any unauthorized access immediately. Collecta is NOT responsible for user negligence.</p>
      <h2>10. Acceptable Use</h2>
      <p>Use the site for lawful commercial purposes. Prohibited: malware, scraping, botting. Collecta may terminate access for violations.</p>
      <h2>11. Intellectual Property</h2>
      <p>All content is the exclusive property of Collecta. Reproduction without written consent is prohibited.</p>
      <h2>12. DMCA Notice</h2>
      <p>To report copyright infringement, notify: <a href="mailto:legal@collectaproduce.com">legal@collectaproduce.com</a></p>
      <p>Include: electronic signature, identification of the original work, location of the content, statement of good faith, statement under penalty of perjury.</p>
      <h2>13. Agribusiness Warranties and Risks</h2>
      <p><strong>COLLECTA&apos;S WARRANTIES:</strong></p>
      <ul>
        <li>Application of safe, certified inputs</li>
        <li>Technical supervision based on documented weekly inspections</li>
        <li>Detailed AND DOCUMENTED tracking of every application</li>
        <li>Diligent performance in line with recognized agricultural standards</li>
        <li>Complete traceability from origin to delivery</li>
      </ul>
      <p><strong>WHAT IS NOT WARRANTED:</strong> Specific yields, final visual quality, commercial results.</p>
      <p><strong>DEFINITION - ACTS OF GOD AND FORCE MAJEURE:</strong> Unforeseeable, unavoidable events beyond Collecta&apos;s reasonable control, including: extreme weather variability, pests, plant diseases, soil changes, market fluctuations, organoleptic variability, catastrophic natural events, acts of public authority, or any factor inherent to the agribusiness sector.</p>
      <p><strong>DISCLAIMER:</strong> Collecta Produce LLC (EIN: 30-1388667) and Distribuidor Interactivo Tameme (RFC: DIT200601QZ7) are COMPLETELY RELEASED AND EXEMPT from ALL liability arising from acts of God, force majeure, weather events, pests, biological variability, market changes, or any complication of agribusiness activity. BUYERS AND GROWERS EXPLICITLY ACCEPT THESE LIMITATIONS by signing a contract or using the services.</p>
      <p><strong>COLD CHAIN:</strong> 0-7°C, 90-95% humidity. The BUYER is responsible AFTER DELIVERY. Quality claims within 48 hours with photographic documentation.</p>
      <h2>14. Non-Binding Information</h2>
      <p>Prices and specifications are for information only. Every purchase requires confirmation from Collecta and a separate contract with negotiated terms.</p>
      <h2>15. Accuracy Claims</h2>
      <p>We strive for precision but do not guarantee accuracy. Report any error to: <a href="mailto:contacto@collectaproduce.com">contacto@collectaproduce.com</a></p>
      <h2>16. Indemnification</h2>
      <p>You indemnify Collecta Produce LLC, Distribuidor Interactivo Tameme, and their directors/employees against any claim arising from: breach of these terms, violation of laws, litigation with other users, breach of contract, violation of third-party rights, or use of the Site.</p>
      <h2>17. Limitation of Liability</h2>
      <p>The Site is provided &quot;as is&quot;. Collecta is NOT liable for: service interruptions, loss of data, indirect damages, lost profits, technical errors, loss of reputation, punitive damages. You use the Site at your own risk.</p>
      <h2>18. Security Incidents (FIPA)</h2>
      <p>In the event of a security incident, Collecta will give notice in accordance with FIPA (Florida) and state privacy laws, within 30 days of discovery.</p>
      <h2>19. External Links</h2>
      <p>The Site may include links to third parties. Collecta does not endorse or control these sites.</p>
      <h2>20. Jurisdiction and Governing Law</h2>
      <p><strong>Mexico:</strong> Mexican law, Courts of Puebla, Puebla.</p>
      <p><strong>USA:</strong> Florida law, Federal District Courts of Miami, Florida.</p>
      <h2>21. Dispute Resolution</h2>
      <p>Before litigation, the parties will attempt to resolve the matter through direct negotiation. If that fails, litigation is permitted under applicable law.</p>
      <h2>22. Changes to the Terms</h2>
      <p>Collecta may modify these terms. Changes take effect 30 days after publication. Continued use constitutes acceptance.</p>
      <h2>23. Contact</h2>
      <ul>
        <li><strong>General email:</strong> <a href="mailto:contacto@collectaproduce.com">contacto@collectaproduce.com</a></li>
        <li><strong>Legal email (DMCA):</strong> <a href="mailto:legal@collectaproduce.com">legal@collectaproduce.com</a></li>
        <li><strong>Address:</strong> 1110 Brickell Ave, Suite 200, Miami, FL 33131</li>
      </ul>
      <p><strong>Last updated: May 2026</strong></p>
    </LegalShell>
  );
}
