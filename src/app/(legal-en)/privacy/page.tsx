import type { Metadata } from "next";
import { LegalShell } from "../../(legal)/legal-shell";
import { LEGAL_ALTERNATES } from "@/lib/i18n";

export const metadata: Metadata = {
  metadataBase: new URL("https://collectaproduce.com"),
  title: "Privacy Notice | Collecta",
  description:
    "Collecta Produce LLC's privacy notice: what data we collect, what we use it for and how to exercise your ARCO rights.",
  alternates: { canonical: "/privacy", languages: LEGAL_ALTERNATES.privacy },
};

/* Translation of /privacidad, section by section. Change both together. */
export default function Page() {
  return (
    <LegalShell lang="en" page="privacy">
      <h1>Privacy Notice</h1>
      <p><strong>Collecta Produce LLC</strong></p>
      <p><strong>Final version: May 2026</strong></p>
      <h2>1. Data Controller</h2>
      <p>Collecta Produce LLC (EIN: 30-1388667) is responsible for the processing of your personal data on the website collectaproduce.com. Collecta may operate in Mexico through Distribuidor Interactivo Tameme S.A.P.I. de C.V. (RFC: DIT200601QZ7), under its authority.</p>
      <p><strong>Addresses:</strong></p>
      <ul>
        <li>Collecta Produce LLC: 1110 Brickell Ave, Suite 200, Miami, FL 33131, USA</li>
        <li>Distribuidor Interactivo Tameme: [ADDRESS PENDING]</li>
      </ul>
      <h2>2. Age Restriction</h2>
      <p>The Website is exclusively for people over 18 years of age. We do NOT collect information from children under 13. Minors aged 13 to 18 may only access it with parental consent.</p>
      <h2>3. Personal Data We Collect</h2>
      <p>When you complete the contact form on collectaproduce.com, we collect:</p>
      <ul>
        <li>Company name</li>
        <li>Contact&apos;s full name</li>
        <li>Role (Purchasing / Quality / Supply Chain / Other)</li>
        <li>Work email</li>
        <li>Phone number with WhatsApp</li>
        <li>Country</li>
        <li>City/State/Country</li>
        <li>Products of interest (crops)</li>
        <li>Maximum desired volume (shipments/month)</li>
        <li>Message (optional)</li>
      </ul>
      <p><strong>Technical data collected automatically:</strong></p>
      <ul>
        <li>IP address</li>
        <li>Browser and operating system</li>
        <li>Pages visited</li>
        <li>Session cookies (see Cookie Policy)</li>
      </ul>
      <h2>4. Legal Basis</h2>
      <p>Processing is based on: (a) performance of a business relationship, (b) legal compliance with the LFPDPPP (Mexico) and privacy laws (USA), (c) legitimate interest in business relationships.</p>
      <h2>5. Purposes of Processing</h2>
      <ul>
        <li>Evaluating participation in the Collecta Ecosystem</li>
        <li>Establishing business relationships</li>
        <li>Sending information about products and services</li>
        <li>Managing orders and invoicing</li>
        <li>Complying with tax obligations</li>
        <li>Answering inquiries and providing customer service</li>
      </ul>
      <h2>6. Data Transfers</h2>
      <p>Your data may be transferred between Collecta Produce LLC and Distribuidor Interactivo Tameme for business purposes. YOU EXPLICITLY ACCEPT this transfer by submitting the form. Both entities will apply the same level of protection.</p>
      <h2>7. Explicit Consent</h2>
      <p>BY SUBMITTING THE FORM, YOU GIVE EXPLICIT CONSENT through the checkbox: &quot;I consent to the collection and processing of my personal data in accordance with this Privacy Notice and Collecta&apos;s Terms and Conditions.&quot;</p>
      <h2>8. ARCO Rights</h2>
      <p>Under the LFPDPPP, you have ARCO rights:</p>
      <ul>
        <li><strong>Access (A):</strong> Know what data we hold about you</li>
        <li><strong>Rectification (R):</strong> Correct your data</li>
        <li><strong>Cancellation (C):</strong> Request deletion</li>
        <li><strong>Objection (O):</strong> Object to the processing</li>
        <li><strong>Revocation:</strong> Withdraw your consent at any time</li>
      </ul>
      <p>Send your request to: contacto@collectaproduce.com (response within 20 business days at most).</p>
      <h2>9. Complaints to Authorities</h2>
      <p>If your ARCO rights are violated, you may file a complaint with the National Institute for Transparency (INAI) in Mexico: <a href="https://www.gob.mx/inai" target="_blank" rel="noopener noreferrer">www.gob.mx/inai</a></p>
      <h2>10. Sharing Information</h2>
      <p>We do NOT share data with third parties without consent, except: when required by law, between Collecta LLC and Tameme, or in a transfer of assets. We do NOT sell data.</p>
      <h2>11. Data Security</h2>
      <p>We use SSL/TLS encryption, access limited to authorized personnel, and periodic security audits.</p>
      <h2>12. Security Incidents</h2>
      <p>In the event of a security incident, we will notify the authorities and you in accordance with FIPA (Florida) and applicable laws, within 30 days of discovery.</p>
      <h2>13. Data Retention</h2>
      <p>We retain data for 5 years (tax obligations in Mexico and the USA). You may request earlier deletion if the relationship ends: <a href="mailto:contacto@collectaproduce.com">contacto@collectaproduce.com</a></p>
      <h2>14. Changes to this Notice</h2>
      <p>We reserve the right to update this Notice. Changes will be published on this page with the date of the update.</p>
      <h2>15. Contact</h2>
      <ul>
        <li><strong>Email:</strong> <a href="mailto:contacto@collectaproduce.com">contacto@collectaproduce.com</a></li>
        <li><strong>Address:</strong> 1110 Brickell Ave, Suite 200, Miami, FL 33131</li>
      </ul>
      <p><strong>Last updated: May 2026</strong></p>
    </LegalShell>
  );
}
