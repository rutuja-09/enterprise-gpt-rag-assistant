# Enterprise GPT Website

The website for Enterprise GPT. Users sign in, ask questions about company documents and see the sources for each answer.

**Built with:** Next.js, React, TypeScript and Tailwind CSS

## Run it

Start the [backend](../backend/Readme.md) first. Then, in this folder:

```bash
npm install
```

Copy `.env.local.example` to `.env.local`. It holds the backend address:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Start the website and open [http://localhost:3000](http://localhost:3000):

```bash
npm run dev
```

## Pages

| Address | Purpose |
|---|---|
| `/login`, `/auth/Signup` | Sign in or create an account |
| `/chat` | Ask questions and see sources |
| `/upload` | Upload documents |
| `/dashboard` | Overview |
| `/analytics` | Usage figures |
| `/admin` | User management, for admins only |
| `/settings` | Profile and settings |

## Folders

- `app/`: pages
- `component/`: parts of the interface
- `lib/`: calls to the backend and login state

## Not available yet

Password reset, saved chat history and most settings have no backend support yet. [BACKEND_GAPS.md](BACKEND_GAPS.md) has the full list. There are no automated tests for the website.
