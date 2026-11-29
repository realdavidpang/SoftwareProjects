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

   ![Try Pi-hole on one client. One test device: Set its DNS to the host IP. Pi-hole on Linux: Resolve or block the query. Pi-hole query log: Confirm the device appears](images/software-route/step-01.png)

2. Build a status dashboard locally with FastAPI and a simple HTML frontend. Add SQLite when you want to chart status history.

   ![Build a local dashboard one layer at a time. HTML frontend: Show one status card. FastAPI GET /status: Return a status value. SQLite: Add response history later](images/software-route/step-02.png)

3. Deploy the dashboard on your home server and use Tailscale Serve to check it privately from your phone.

   ![Reach your dashboard privately. Phone on cellular: Join your tailnet. Tailscale Serve: Forward private HTTPS. Home server: Open the dashboard](images/software-route/step-03.png)

[Pi-hole setup](https://docs.pi-hole.net/main/post-install/) · [Docker Compose quickstart](https://docs.docker.com/compose/gettingstarted/) · [Tailscale Serve](https://tailscale.com/docs/features/tailscale-serve)

## Examples for each idea

### Pi-hole home DNS

![Pi-hole home DNS. Client         Query             Result / Test laptop    example.org       Allowed / Test laptop    blocklist match   Blocked](images/software-ideas/step-01.png)

### Home-server dashboard

![Home-server dashboard. Pi-hole       UP   13 ms / Dashboard     UP    4 ms](images/software-ideas/step-02.png)

### Private remote access

![Private remote access. Phone on cellular: Open the private address. Private HTTPS: Tailscale Serve. At home: Serve the app](images/software-ideas/step-03.png)

### Uptime monitor

![Uptime monitor. One checked service across six polls.](images/software-ideas/step-04.png)

### Backup and restore tracker

![Backup and restore tracker. Create snapshot: Record timestamp. Fresh instance: Restore snapshot. Verify data: Log the restore result](images/software-ideas/step-05.png)

### Household inventory

![Household inventory. Bin label: Scan the QR. Inventory form: Add one tool. Search results: Find it by name](images/software-ideas/step-06.png)

### Shared grocery list

![Shared grocery list. Phone A: Check off an item. WebSocket: Push the change. Phone B: Item updates](images/software-ideas/step-07.png)

### Receipts and warranties

![Receipts and warranties. Upload receipt: Store date and item. Write metadata: Save expiry date. Reminder: Show the upcoming date](images/software-ideas/step-08.png)

### Subscription tracker

![Subscription tracker. First CSV import    20 new rows / Second CSV import    0 new rows / Active subscriptions 6](images/software-ideas/step-09.png)

### Webhook inbox

![Webhook inbox. POST /events    202 Accepted / event_id        evt_001 / signature       verified](images/software-ideas/step-10.png)

### Photo upload portal

![Photo upload portal. Upload photo: Save original. Background job: Generate thumbnail. Open gallery: Thumbnail appears](images/software-ideas/step-11.png)

### Workshop sensor dashboard

![Workshop sensor dashboard. Example readings from the Pico logger.](images/software-ideas/step-12.png)
