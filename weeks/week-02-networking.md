# Week 2 (Days 8-14): Networking, DNS, HTTP & TLS

**Phase 1: Foundations** | Time: ~1.5-2 h/day

## Why this week matters
Most "it's broken" tickets are DNS, ports, firewalls or certificates. People who can reason about the network debug 10x faster.

## Outcomes
- Subnet a CIDR block by hand
- Explain what happens between typing a URL and seeing a page (DNS, TCP, TLS, HTTP)
- Inspect traffic with `curl -v`, `dig`, `ss`, `tcpdump`
- Run a reverse proxy / load balancer and explain NAT, firewalls and tunnels

## Resources
- [Cloudflare Learning Center](https://www.cloudflare.com/learning/) (DNS, TLS, load balancing)
- [How DNS works (comic)](https://howdns.works/)
- [MDN: HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP)
- [Beej's Guide to Network Concepts](https://beej.us/guide/bgnet0/)
- [Nginx beginner's guide](https://nginx.org/en/docs/beginners_guide.html)
- [Wireshark](https://www.wireshark.org/docs/) for viewing the captures you make with `tcpdump`

## Daily plan

| Day | Focus | Hands-on task | Proof of work |
|----:|-------|---------------|---------------|
| 8 | **IP & subnetting** | OSI vs TCP/IP, private ranges, CIDR. Split `10.0.0.0/16` into four equal subnets by hand, then verify with `ipcalc`. | Hand calculation photo or markdown table |
| 9 | **DNS** | Record types (A, AAAA, CNAME, MX, TXT, NS). Use `dig +trace` on a domain. Run a local resolver (`dnsmasq`) with a custom record. | `dig` output + dnsmasq config |
| 10 | **HTTP & TLS** | `curl -v`, status codes, headers, cert chains. Inspect certs with `openssl s_client`. Create a self-signed cert and serve it with nginx. | Nginx config + `curl -vk` output |
| 11 | **Linux network tools** | `ip`, `ss`, `nc`, `traceroute`, `tcpdump`. Capture one HTTP request in a `.pcap` and open it in Wireshark. **Security:** block a port with `ufw` or `nftables` and prove it. | pcap screenshot + firewall rules |
| 12 | **Proxies & tunnels** | Nginx reverse proxy in front of two Python backends with round-robin. Practice `ssh -L` and `ssh -D`. | Nginx config + curl loop showing alternating backends |
| 13 | **Troubleshooting drill** | Break three things on purpose (DNS record, closed port, firewall rule). Diagnose each using a written checklist: DNS -> route -> port -> TLS -> app. | `docs/network-debug-checklist.md` |
| 14 | **Checkpoint** | Retro + quiz yourself (below). | `retros/week-02.md` |

## Weekly checkpoint
1. How many usable hosts are in a `/26`?
2. Why can a site work by IP but not by name?
3. What is the difference between L4 and L7 load balancing?
4. What does a TLS handshake prove, and what does it not prove?
5. Your service listens on `127.0.0.1:8080`. Why can't a colleague reach it?

## Security thread
Understand what is exposed. Run `ss -tulpn` on your machine and justify every listening port.

## Stretch goals
- Set up a WireGuard tunnel between two machines.
- Issue a real certificate with Let's Encrypt (`certbot` or Caddy) on a cheap domain.
