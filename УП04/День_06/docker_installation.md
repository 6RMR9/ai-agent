# Установка Docker Engine

Установка выполнялась по официальному APT-репозиторию Docker для Ubuntu 24.04.

## Команды установки

```bash
sudo apt update
sudo apt install -y ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
```

Репозиторий:

```bash
sudo tee /etc/apt/sources.list.d/docker.sources > /dev/null <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF
```

Установка:

```bash
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

## Результат

- **Docker Engine:** 29.10.1, сборка c4866ef.
- **Docker Compose:** v5.8.1.
- **Служба docker:** `active (running)`, автозапуск включён.
- **Пакеты:** docker-ce, docker-ce-cli, containerd.io, docker-buildx-plugin, docker-compose-plugin.

Проверка:

```bash
sudo systemctl status docker --no-pager
docker --version
sudo docker compose version
```

## Замечания

При `apt update` появились предупреждения `N: Missing Signed-By in the sources.list(s) entry` для стандартных репозиториев Ubuntu. Это предупреждение, а не ошибка: репозиторий Docker подключён с ключом `docker.asc`, пакеты Docker установились. Ошибок установки не было.

Пользователь в группу docker не добавлялся: все команды выполнялись через `sudo docker`, как требует инструкция.
