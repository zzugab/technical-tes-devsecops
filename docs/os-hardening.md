# Ubuntu Server VM hardening

Execute on the real Ubuntu VM, not inside the app container. Take a VM snapshot before changes. Check the OS and networking:
```sh
cat /etc/os-release
hostnamectl
systemctl get-default
sudo apt update
sudo apt upgrade
sudo apt install openssh-server ufw unattended-upgrades auditd
sudo systemctl enable --now ssh auditd
sudo dpkg-reconfigure -plow unattended-upgrades
sudo ss -tulpn
```
Generate an SSH key on your Mac and install its public key into your VM user authorized_keys. Confirm a second SSH session works before disabling password authentication or root login. Add a drop-in under /etc/ssh/sshd_config.d/ with PermitRootLogin no, PasswordAuthentication no, PubkeyAuthentication yes. Verify effective settings with sudo sshd -T and syntax with sudo sshd -t before sudo systemctl reload ssh.

Use sudo ufw default deny incoming, sudo ufw default allow outgoing, sudo ufw allow from YOUR_MAC_IP to any port 22 proto tcp, then sudo ufw enable (replace YOUR_MAC_IP with the correct trusted address). Keep console access. Docker published ports can bypass ordinary UFW rules; this lab binds the app to loopback and does not publish DB ports. Restrict SigNoz ingestion ports to trusted networks; do not expose them publicly.

Audit file permissions with sudo find / -xdev -type f -perm -0002; inspect results rather than changing them blindly. Review users/groups, SSH logs, enabled services, kernel updates and security audit logs. These are baseline examples, not a certification of production compliance.
