# 🧩 AI & Vibe Coding Security

[All bookmarks](README.md)

**The app works on your laptop. What happens when somebody else signs in?**

Imagine a shared expenses app. Your friend should see the dinner you split. They shouldn’t see your rent. Hiding the rent tab doesn’t settle who can read the data.

**Scott’s picks** · The three labeled entries are where I’d start.

| Resource | Why bookmark it |
| --- | --- |
| **[GitHub Copilot suggestions](https://docs.github.com/en/copilot/responsible-use/inline-suggestions)** · `Free guide` | Review the code your assistant suggested. Can you explain how it decides whose data to show? |
| **[GitHub push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection)** | See which secrets GitHub can catch before you push. Check availability for your repo. |
| **[OWASP authentication guide](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)** | Check how the app verifies who signed in and how people recover their accounts. |
| **[OWASP authorization guide](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)** · `Developer reference` | Check where the server decides whether this person can read or change this particular record. |
| **[Supabase row level security](https://supabase.com/docs/guides/database/postgres/row-level-security)** | See how a database policy can limit each user to their own rows. |
| **[Supabase API keys](https://supabase.com/docs/guides/api/api-keys)** · `Key reference` | Identify which keys can appear in a browser and which belong on the server. |
| **[Next.js environment variables](https://nextjs.org/docs/app/guides/environment-variables)** | Learn why a value prefixed with NEXT_PUBLIC_ can end up in the JavaScript people download. |
| **[OpenAI safety best practices](https://platform.openai.com/docs/guides/safety-best-practices)** | If the app itself uses AI, decide which outputs need a person to review them. |

Before sharing, use two test accounts and made-up data in your own private app. If you can’t explain and maintain the rule keeping those records separate, keep it private.
