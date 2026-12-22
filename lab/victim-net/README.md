# Victim network (Chapters 4–7)

A small, deliberately vulnerable network for the host/network chapters, in the same sealed,
Docker-based style as the rest of the lab. Everything is reachable **only** from the Kali
host-only interface (`172.16.130.1`); nothing is published to the real LAN.

```
Kali 172.16.130.149 ──ssh:2222──> edge (172.16.130.1:2222)
                                    │ dual-homed, also on internal-net
                                    ├──> internal-app  (OS command injection, :5000)
                                    └──> internal-db   (Postgres, HR + API-key loot, :5432)
```

## Bring it up / down

```bash
cd lab/victim-net
docker compose up -d --build
docker compose down            # add -v to also wipe the db volume
```

The edge SSH is published at `172.16.130.1:2222`. `internal-app` and `internal-db` publish
nothing and sit on an `internal` Docker network: they are reachable only after you own `edge`.

## The intended path (all verified live)

| Chapter | Technique | On this lab |
|---|---|---|
| 3 Recon | host/port/service discovery | `nmap 172.16.130.1 -p-` → `2222/ssh`; service + version detection |
| 4 Scapy | hand-crafted packets | SYN scan / banner-grab the edge; ARP on the internal segment |
| 5 Network & pivoting | foothold → pivot → loot | `hydra` cracks `devops:Password1` → SSH in → discover `internal-net` → tunnel to `internal-app` (command injection) and `internal-db` (read HR data with the DB password leaked in `/opt/corp/.env`) |
| 6 Host post-ex | enumerate → privesc → loot | `sudo -l` shows NOPASSWD `tar` → GTFOBins → root; loot `/opt/corp/.env` |
| 7 DoS (lab only) | resource exhaustion | SYN-flood / connection-exhaust the edge service, then mitigate |

## Seeded weaknesses (by design)

- **edge**: SSH password auth with weak creds (`devops:Password1`, `deploy:letmein`, both in
  rockyou); passwordless `sudo tar` for `devops` (privesc); internal DB password left in
  `/opt/corp/.env`.
- **internal-app**: `/ping?host=` concatenates input into a shell command → OS command injection
  (runs as root inside the container).
- **internal-db**: weak password (`S3cretCorpPw`, the one leaked on edge); HR table with national
  IDs and an API-keys table as loot.

## Scope

Local lab only, sealed to the host-only network. Do not publish these images or point any tool
outside `172.16.130.1`.
