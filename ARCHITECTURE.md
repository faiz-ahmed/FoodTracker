# FoodTracker Architecture

## MVP System & Deployment Diagram

```mermaid
flowchart LR
    subgraph Devices["Your Devices (Anywhere)"]
        Laptop["Laptop Browser"]
        Phone["Phone Browser"]
    end

    subgraph Cloud["Vercel Cloud"]
        Edge["Vercel Edge / HTTPS & Native FastAPI Routing"]
        Auth["Vercel Auth + Optional Basic Auth Gate"]
        App["Python 3.12 FastAPI Serverless Function (api/index.py)"]
    end

    subgraph Workflow["Source Control & CI/CD"]
        LocalGit["Local Git Repo"]
        GitHub["GitHub Repository"]
    end

    subgraph Future["Planned Future Layers"]
        DB[("Cloud Database - Postgres / Supabase")]
    end

    Laptop -->|HTTPS| Edge
    Phone -->|HTTPS| Edge
    Edge -->|All App Routes| Auth
    Auth -->|Authorized| App
    App -.->|Future Meal Persistence| DB

    LocalGit -->|git push| GitHub
    GitHub -->|Auto Deploy on Push| Edge
```

## Component Summary

1. **Client Layer (Laptop & Phone)**
   - Accessed via any web browser over HTTPS using your Vercel URL.
   - Uses responsive HTML/CSS (`viewport` meta tag) so pages adapt cleanly to both desktop and mobile screens.

2. **Routing & Serverless Runtime (Vercel)**
   - Vercel natively detects FastAPI at `api/index.py` (pinned to Python 3.12 via `.python-version`) and routes all paths directly without custom `vercel.json` rewrites.
   - `GET /` serves the `"Hello World"` HTML page.
   - `GET /api/health` returns `{"status": "ok"}` for quick status checks.

3. **Single-User Access Control**
   - Controlled by environment variables (`APP_USERNAME`, `APP_PASSWORD`) configured on Vercel.
   - When `APP_PASSWORD` is set, requests to `/` require HTTP Basic Auth verified with constant-time comparison (`secrets.compare_digest`).

4. **Version Control & Deployment Pipeline**
   - All changes are tracked locally with Git and pushed to GitHub.
   - Linking the GitHub repository to Vercel enables automatic deployments on every push to `main`.

5. **Future Expansion (Post-MVP)**
   - Because Vercel serverless functions are stateless, adding meal persistence next will plug in an external managed database (such as Postgres/Supabase) via new API routes in `api/index.py`.
