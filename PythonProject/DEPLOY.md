# Инструкция по развертыванию Django-сайта на VPS

## Домен: vlad.horizonserver.space

---

## 1. Подключение к VPS

```bash
ssh root@ваш_ip_адрес
# или
ssh username@ваш_ip_адрес
```

---

## 2. Обновление системы и установка необходимых пакетов

```bash
# Обновление пакетов
sudo apt update && sudo apt upgrade -y

# Установка Python и необходимых инструментов
sudo apt install python3 python3-pip python3-venv nginx git -y

# Установка дополнительных зависимостей
sudo apt install build-essential libpq-dev -y
```

---

## 3. Создание пользователя для приложения (опционально, но рекомендуется)

```bash
sudo adduser django
sudo usermod -aG sudo django
su - django
```

---

## 4. Загрузка проекта на VPS

### Вариант А: Через Git (рекомендуется)

```bash
# Создайте репозиторий на GitHub/GitLab и загрузите туда проект
cd /home/django
git clone https://github.com/ваш_username/ваш_репозиторий.git
cd ваш_репозиторий
```

### Вариант Б: Через SCP (прямая загрузка)

На вашем локальном компьютере выполните:

```bash
# Из директории PythonProject
scp -r itprog django@ваш_ip:/home/django/
```

---

## 5. Настройка виртуального окружения

```bash
cd /home/django/itprog

# Создание виртуального окружения
python3 -m venv venv

# Активация
source venv/bin/activate

# Установка зависимостей
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 6. Настройка переменных окружения

```bash
# Создайте файл .env
nano .env
```

Добавьте следующее содержимое:

```env
SECRET_KEY=ваш-секретный-ключ-сгенерируйте-новый
DEBUG=False
ALLOWED_HOSTS=vlad.horizonserver.space,www.vlad.horizonserver.space
```

Для генерации SECRET_KEY:

```bash
python3 -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

---

## 7. Настройка Django settings.py

Файл settings.py уже должен быть обновлен, но проверьте:

```python
import os
from decouple import config

SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS', cast=lambda v: [s.strip() for s in v.split(',')])

# Для статических файлов
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
```

---

## 8. Подготовка базы данных и статических файлов

```bash
# Применение миграций
python manage.py migrate

# Создание суперпользователя
python manage.py createsuperuser

# Сбор статических файлов
python manage.py collectstatic --noinput
```

---

## 9. Настройка Gunicorn

Создайте systemd сервис:

```bash
sudo nano /etc/systemd/system/gunicorn.service
```

Содержимое файла:

```ini
[Unit]
Description=Gunicorn daemon for Django project
After=network.target

[Service]
User=django
Group=www-data
WorkingDirectory=/home/django/itprog
Environment="PATH=/home/django/itprog/venv/bin"
ExecStart=/home/django/itprog/venv/bin/gunicorn \
    --workers 3 \
    --bind unix:/home/django/itprog/gunicorn.sock \
    itprog.wsgi:application

[Install]
WantedBy=multi-user.target
```

Запуск и активация сервиса:

```bash
sudo systemctl start gunicorn
sudo systemctl enable gunicorn
sudo systemctl status gunicorn
```

---

## 10. Настройка Nginx

```bash
sudo nano /etc/nginx/sites-available/django
```

Содержимое:

```nginx
server {
    listen 80;
    server_name vlad.horizonserver.space www.vlad.horizonserver.space;

    location = /favicon.ico { access_log off; log_not_found off; }
    
    location /static/ {
        alias /home/django/itprog/staticfiles/;
    }

    location /media/ {
        alias /home/django/itprog/media/;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/home/django/itprog/gunicorn.sock;
    }
}
```

Активация конфигурации:

```bash
sudo ln -s /etc/nginx/sites-available/django /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

---

## 11. Настройка DNS

В панели управления вашего VPS-провайдера (horizonserver.space):

1. Создайте A-запись:
   - Имя: `vlad` или `@`
   - Тип: `A`
   - Значение: `IP_адрес_вашего_VPS`
   - TTL: `3600`

2. (Опционально) Создайте CNAME для www:
   - Имя: `www`
   - Тип: `CNAME`
   - Значение: `vlad.horizonserver.space`

Подождите 5-30 минут для распространения DNS.

---

## 12. Установка SSL-сертификата (HTTPS)

```bash
# Установка Certbot
sudo apt install certbot python3-certbot-nginx -y

# Получение сертификата
sudo certbot --nginx -d vlad.horizonserver.space -d www.vlad.horizonserver.space

# Автоматическое обновление
sudo certbot renew --dry-run
```

---

## 13. Настройка Firewall

```bash
sudo ufw allow 'Nginx Full'
sudo ufw allow OpenSSH
sudo ufw enable
sudo ufw status
```

---

## 14. Проверка работы

Откройте браузер и перейдите на:
- http://vlad.horizonserver.space
- https://vlad.horizonserver.space (после установки SSL)

---

## Полезные команды для управления

```bash
# Перезапуск Gunicorn после изменений в коде
sudo systemctl restart gunicorn

# Перезапуск Nginx
sudo systemctl restart nginx

# Просмотр логов
sudo journalctl -u gunicorn
sudo tail -f /var/log/nginx/error.log

# Обновление кода (если используете Git)
cd /home/django/itprog
git pull
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
sudo systemctl restart gunicorn
```

---

## Troubleshooting

### Проблема: 502 Bad Gateway
```bash
# Проверьте статус Gunicorn
sudo systemctl status gunicorn
# Проверьте логи
sudo journalctl -u gunicorn -n 50
```

### Проблема: Статические файлы не загружаются
```bash
# Проверьте права доступа
sudo chown -R django:www-data /home/django/itprog/staticfiles
sudo chmod -R 755 /home/django/itprog/staticfiles
```

### Проблема: Permission denied для сокета
```bash
sudo usermod -aG django www-data
sudo systemctl restart gunicorn nginx
```

---

## Безопасность

1. **Измените SSH порт** (опционально):
```bash
sudo nano /etc/ssh/sshd_config
# Измените Port 22 на другой порт
sudo systemctl restart ssh
```

2. **Отключите root-логин**:
```bash
sudo nano /etc/ssh/sshd_config
# PermitRootLogin no
sudo systemctl restart ssh
```

3. **Регулярно обновляйте систему**:
```bash
sudo apt update && sudo apt upgrade -y
```

---

## Готово! 🚀

Ваш сайт теперь доступен по адресу: **https://vlad.horizonserver.space**
