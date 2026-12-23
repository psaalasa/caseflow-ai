#!/bin/bash
set -euxo pipefail
fallocate -l 4G /swapfile
chmod 600 /swapfile
mkswap /swapfile
swapon /swapfile
echo '/swapfile none swap sw 0 0' >> /etc/fstab
apt-get update
apt-get install -y docker.io docker-compose-v2
usermod -aG docker ubuntu
