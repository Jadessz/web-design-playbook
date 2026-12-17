# 09 · Legal & Compliance

> ⚠️ **This is not legal advice.** It's a practical checklist, fact-checked in December 2026. Laws differ by country and change often: for anything serious, ask a lawyer where your business and your users are.
>
> **The short version:** if you have users in the **EU**, the GDPR (Europe's data-protection law) applies to you wherever you're based. The **US** has federal rules plus strict state laws, especially California's.

## Must-haves before launch

1. **Privacy policy.** Required as soon as you collect *any* personal data, including emails, analytics and crash logs. It should explain:
   - what you collect and why
   - how long you keep it
   - who you share it with, naming third parties like Stripe, Google Analytics or AI providers
   - whether you use AI on user data
   - how people can see or delete their data

   Generators like [Termly](https://termly.io) or [iubenda](https://www.iubenda.com) help; both have free and paid plans.
2. **Terms of service.** Your rules and your legal protection: limits on your liability, which country's law applies, acceptable use, subscriptions and refunds, account suspension, and dispute resolution.
3. **Data inventory.** A simple list of every piece of data your app *and the tools inside it* collect. Apple and Google make you declare this in their app stores, and your privacy policy must match.
4. **Name check before you brand.** Search Google, the app stores, domain names, social handles and trademark databases (e.g. [EUIPO](https://euipo.europa.eu) in Europe, [USPTO](https://www.uspto.gov) in the US).
5. **Consent and control:** a working cookie banner where required, and an easy **"Delete my data"** option.

## Six common legal traps in apps

| Trap | What can happen | Fix |
|---|---|---|
| **No age check at signup** | In the US, collecting data from children under 13 without parental consent breaks COPPA. The FTC can fine up to about **$53,000 per violation** (2025 figure, adjusted yearly) | Add an age gate |
| **Loading Google Fonts from Google's servers** | In 2022 a Munich court ordered a site owner to pay a visitor **€100 in damages**, because the visitor's IP address was sent to Google without consent. This set off waves of copycat demand letters in Germany | **Host the font files on your own server** (easy, and also faster) |
| **Session replay without consent** (tools that record visitors' clicks and typing) | In California, lawsuits treat this as illegal "wiretapping", with claims of **$5,000 per violation**. Courts are split, but the suits are common | Turn it off, or ask for consent and hide what users type |
| **Marketing emails without an unsubscribe link or postal address** | Breaks the US CAN-SPAM Act (penalties up to about $53,000 per email) and EU rules | Add both to every marketing email |
| **Subscription terms hidden from the buy button** | Many US states (California especially) require clear renewal terms and easy cancellation | Show price, renewal and cancellation terms right next to the subscribe button |
| **Users can upload content, but no copyright agent is registered** | You can lose US legal protection if users post copyrighted material | Register a DMCA agent with the [US Copyright Office](https://www.copyright.gov/dmca-directory/): **$6**, renewed every 3 years |

**Prompt you can paste into your AI tool:**
> Audit my app for these legal risks and fix them: add an age gate to signup, self-host my fonts, turn off session replay (or add consent + input masking), add an unsubscribe link and postal address to every marketing email, show renewal terms right next to the subscribe button, and walk me through registering a DMCA agent.

## More things that get apps in trouble

- A privacy policy that's missing, or doesn't mention data collection, AI use or third parties
- "Deleted" user uploads that are still sitting in storage; storage buckets set to public
- **Fake reviews or testimonials.** Since 2024 the US FTC can fine up to about **$53,000 per fake review** (2025 figure), and the EU bans them too
- **Cancelling is much harder than signing up.** The FTC's federal "click-to-cancel" rule was struck down by a court in July 2025, but **many US states** have their own auto-renewal laws, and EU consumer law also requires easy cancellation. Make cancelling as easy as joining
- **Free trials that start charging without a reminder.** Send a reminder before the first charge
- **AI chatbots** without a safe response when someone mentions self-harm. Always point to help resources

## Accessibility (ADA / WCAG / European Accessibility Act)

- **Why it matters:** in the US, over **3,000 federal lawsuits** about inaccessible websites were filed in 2025, and more than 5,000 including state courts. In the EU, the **European Accessibility Act** has applied to many online shops and services since June 2025.
- **What to do:** follow **WCAG 2.2 level AA**, the international accessibility standard. In practice:
  - labelled buttons and form fields
  - alt text on images
  - full keyboard navigation
  - enough color contrast
  - captions on videos
- **Publish an accessibility statement** page describing your efforts and how to report problems.
- ⚠️ "Accessibility overlay" widgets that promise one-click compliance don't fix the underlying problems. Sites using them still get sued.
