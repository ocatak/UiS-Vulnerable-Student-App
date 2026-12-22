FROM debian:12-slim

# Tools a foothold host plausibly has (and that you will use to pivot inward).
RUN apt-get update && apt-get install -y --no-install-recommends \
        openssh-server sudo iproute2 iputils-ping netcat-openbsd curl ca-certificates \
        procps nmap postgresql-client python3 \
    && rm -rf /var/lib/apt/lists/*

# Two accounts with weak, guessable passwords (both appear in rockyou.txt).
RUN useradd -m -s /bin/bash devops && echo 'devops:Password1' | chpasswd \
 && useradd -m -s /bin/bash deploy && echo 'deploy:letmein'  | chpasswd

# VULN (privesc): devops may run tar as root with no password — a classic GTFOBins path.
RUN echo 'devops ALL=(root) NOPASSWD: /usr/bin/tar' > /etc/sudoers.d/devops \
 && chmod 440 /etc/sudoers.d/devops

# Loot: a deployment env file holding the internal database password (reachable after foothold).
RUN mkdir -p /opt/corp \
 && printf 'DB_HOST=internal-db\nDB_USER=corp\nDB_PASSWORD=S3cretCorpPw\nDB_NAME=corp\n' > /opt/corp/.env \
 && chown devops:devops /opt/corp/.env && chmod 600 /opt/corp/.env

# sshd config: no root login, password auth on (the whole point is weak passwords).
RUN mkdir -p /run/sshd \
 && sed -ri 's/^#?PermitRootLogin.*/PermitRootLogin no/'            /etc/ssh/sshd_config \
 && sed -ri 's/^#?PasswordAuthentication.*/PasswordAuthentication yes/' /etc/ssh/sshd_config

EXPOSE 22
CMD ["/usr/sbin/sshd", "-D", "-e"]
