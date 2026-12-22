# DAT250 SecureApp — UiS Student Project Portal

## 1. Purpose
This repository contains a local-only lab web application for DAT250 Information and Software Security. It is designed for safe classroom use on your own machine.

## 2. Required tools
- Docker Desktop
- Git
- A web browser
- VS Code (optional)

## 3. Quick start
```bash
git clone <repo>
cd UiS-Vulnerable-Student-App      # or dat250-secureapp, whatever the clone folder is called
cp .env.example .env               # optional: only needed to change LAB_IP (see below)
docker compose down -v
docker compose up --build
```

> **Container names are fixed.** The Compose project is pinned to
> `name: dat250-secureapp`, so the containers are always
> `dat250-secureapp-db-1`, `dat250-secureapp-backend-1`,
> `dat250-secureapp-nginx-1`, and so on — regardless of what you called the
> clone folder. Commands such as
> `docker exec -it dat250-secureapp-db-1 psql ...` work the same for everyone.

> **Binding the ports (`LAB_IP`).** By default the published ports bind to
> `127.0.0.1`, so the app is reachable only from the host. To attack it from a
> Kali VM (Mode B below), copy `.env.example` to `.env` and set `LAB_IP` to a
> host-only interface address, e.g. `LAB_IP=172.16.130.1`, then bring the stack
> back up. `.env` is gitignored.

## 4. URLs
- App: [http://localhost:18181](http://localhost:18181)
- MailHog inbox: [http://localhost:8025](http://localhost:8025)
- Optional database admin UI: [http://localhost:8081](http://localhost:8081), if enabled
- API docs (if available in this lab build): [http://localhost:18181/docs](http://localhost:18181/docs)

## Running the app

```bash
docker compose down -v
docker compose up --build
```

Main URLs:
- Main app: `http://localhost:18181`
- MailHog: `http://localhost:8025`
- Optional database admin UI: `http://localhost:8081`, if enabled

If phpPgAdmin is enabled, use:
- Server/Host: `db`
- Port: `5432`
- Database: `dat250`
- Username: `dat250`
- Password: `dat250`

## 5. Test users
Use these accounts in the local lab environment:

- admin@dat250.local / Admin123
- teacher@dat250.local / Teacher123
- ta@dat250.local / TA123
- alice@student.dat250.local / Alice123
- bob@student.dat250.local / Bob123
- charlie@student.dat250.local / Charlie123

## 6. Resetting the lab
```bash
docker compose down -v
docker compose up --build
```

Or use helper scripts (run from this project folder):
- macOS/Linux: `./dat250.sh reset` — wipes DB volumes and starts again (foreground).
- macOS/Linux: `./dat250.sh rebuild` — pulls images, rebuilds the backend image without cache, recreates containers in the background (keeps DB volume).
- Windows PowerShell: `.\dat250.ps1 reset` or `.\dat250.ps1 rebuild` — same meanings as above.

## 7. Companion labs (`lab/`)
The `lab/` directory holds the self-contained, Dockerised networks used by the
book *Break It, Fix It, Prove It: Hands-On Web and AI Security*. Each is
independent of the web app above and comes up with its own Compose file:

- `lab/victim-net/` — a small vulnerable network (an SSH edge host and internal
  pivot targets) for the network-attack and pivoting chapters.
- `lab/modbus-lab/` — a simulated Modbus/ICS target for the OT/ICS chapter.
- `lab/ai-lab/` — a local LLM/RAG sandbox (corpus, injection fixtures, and an
  exfil target) for the AI-security chapters.

Bring one up from its own folder, for example:
```bash
cd lab/victim-net
docker compose up -d --build
```
See the `README.md` inside each lab folder for its targets, credentials, and
teardown. The same ethical rules below apply to every lab: local machine only.

## 8. Ethical rules
- Use this lab only on your own local machine.
- Only test your own DAT250 lab instance.
- Do not test, scan, or attack UiS systems or any public system.
- Do not scan public IP addresses or other students' machines.
- Do not deploy this application publicly.

Students may use external course-approved tools (for example browser DevTools and interception proxies) as required by the course assignments.

## Running with Kali Linux

### Mode A: App and tools on the same machine

Use:
`http://localhost:18181`

### Mode B: App on physical laptop, Kali in VM

- Keep the app running on the host laptop with Docker.
- Find the host IP address reachable from Kali (the host-only adapter IP,
  bridged adapter IP, or default gateway, depending on virtualization mode).
- Set that address as `LAB_IP` in `.env` so the ports bind to it, then
  `docker compose up -d --build` again. For example, with a host-only adapter
  on `172.16.130.1`:
  ```bash
  echo "LAB_IP=172.16.130.1" >> .env
  docker compose up -d --build
  ```
- Open from Kali:
  `http://<HOST-IP>:18181`  (e.g. `http://172.16.130.1:18181`)

### Mode C: App in one VM, Kali in another VM

- Put both VMs on the same virtual network.
- Bridged or host-only networking is usually easiest.
- Start Docker inside the target VM.
- Find the target VM IP:
  `ip -4 addr`
- From Kali, open:
  `http://<TARGET-VM-IP>:18181`

## 9. Troubleshooting
- Docker not running: start Docker Desktop first.
- Port already in use: stop other services on 18181/8025/5432.
- App not updated: run `docker compose down -v` and rebuild.
- Database issues: use the reset command to recreate data.

## 10. What students submit
- Security test plan
- Findings with evidence
- Root cause explanation
- Code/config fix for selected issues
- Retest evidence
