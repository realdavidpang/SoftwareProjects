# Software and home-server projects

Suggested projects for learning full-stack development, Linux, and home networking. Each first milestone is small enough to test on its own.

| Project | Technologies to practice | First milestone |
|---|---|---|
| Pi-hole home DNS | Linux, Pi-hole, Docker Compose, DNS, DHCP | Point one client at Pi-hole and confirm its queries appear. |
| Home-server dashboard | HTML/CSS, JavaScript, FastAPI, HTTP | List two services and show a status from your API. |
| Private remote access | Tailscale Serve, HTTPS, access rules | Open the dashboard from your phone over cellular. |
| Uptime monitor | Python scheduled jobs, SQLite, Chart.js | Record status and latency for one service and plot them. |
| Backup and restore tracker | SQLite backup, cron, Docker volumes | Restore a backup to a fresh instance and log the result. |
| Household inventory | FastAPI, SQLite, forms, QR labels | Add an item, find it by name, and open it from a QR label. |
| Shared grocery list | FastAPI, SQLite, WebSockets, sessions | Check an item off and see it update on a second device. |
| Receipts and warranties | FastAPI uploads, SQLite, scheduled jobs | Upload one receipt and display its warranty reminder. |
| Subscription tracker | Python CSV parsing, SQL, HTML tables | Import the same file twice and confirm charges count once. |
| Webhook inbox | FastAPI, HTTP, HMAC, SQLite | Send a signed test event and inspect it in the UI. |
| Photo upload portal | FastAPI, file storage, Pillow, access rules | Upload one image and open its generated thumbnail. |
| Workshop sensor dashboard | USB serial, Python, FastAPI, SQLite, Chart.js | Post Pico humidity readings and plot the latest hour. |

## Where to start

1. Run Pi-hole on a Linux host with Docker Compose. Point one device at it and verify queries in Pi-hole before changing your router settings.
2. Build a status dashboard locally with FastAPI and a simple HTML frontend. Add SQLite when you want to chart status history.
3. Deploy the dashboard on your home server and use Tailscale Serve to check it privately from your phone.

[Pi-hole setup](https://docs.pi-hole.net/main/post-install/) · [Docker Compose quickstart](https://docs.docker.com/compose/gettingstarted/) · [Tailscale Serve](https://tailscale.com/docs/features/tailscale-serve)
