# 🚀 Быстрый старт: Развертывание на VPS

## Краткая инструкция для домена vlad.horizonserver.space

### Шаг 1: Подключитесь к VPS
```bash
ssh root@ваш_ip_адрес
```

### Шаг 2: Установите необходимое ПО
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install python3 python3-pip python3-venv nginx git -y
```

### Шаг 3: Загрузите проект

**Вариант А - через Git:**
```bash
cd /home
git clone ваш_репозиторий itprog
```

**Вариант Б - через SCP (с вашего компьютера):**
```bash
scp -r c:\Users\user\Downloads\PythonProject\PythonProject\itprog root@ваш_ip:/home/
```

### Шаг 4: Настройте проект
```bash
cd /home/itprog
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Шаг 5: Создайте .env файл
```bash
nano .env
```

Вставьте:
```env
SECRET_KEY=$(python3 -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())")
DEBUG=False
ALLOWED_HOSTS=vlad.horizonserver.space,www.vlad.horizonserver.space
```

### Шаг 6: Подготовьте Django
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

### Шаг 7: Установите Gunicorn
```bash
pip install gunicorn
sudo nano /etc/systemd/system/gunicorn.service
```

Вставьте конфигурацию из DEPLOY.md, затем:
```bash
sudo systemctl start gunicorn
sudo systemctl enable gunicorn
```

### Шаг 8: Настройте Nginx
```bash
sudo nano /etc/nginx/sites-available/django
```

Вставьте конфигурацию из DEPLOY.md, затем:
```bash
sudo ln -s /etc/nginx/sites-available/django /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### Шаг 9: Настройте DNS
В панели управления horizonserver.space создайте A-запись:
- Домен: `vlad`
- Тип: `A`
- IP: `ваш_ip_vps`

### Шаг 10: Установите SSL
```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d vlad.horizonserver.space -d www.vlad.horizonserver.space
```

## ✅ Готово!
Ваш сайт доступен по адресу: **https://vlad.horizonserver.space**

📖 Подробная инструкция: см. DEPLOY.md
