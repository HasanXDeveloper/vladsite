# 📤 Загрузка проекта на GitHub

## Репозиторий: https://github.com/HasanXDeveloper/vladsite.git

---

## Шаг 1: Откройте терминал в папке проекта

Откройте PowerShell или CMD в папке `c:\Users\user\Downloads\PythonProject\PythonProject\itprog`

---

## Шаг 2: Инициализируйте Git (если еще не сделано)

```bash
git init
```

---

## Шаг 3: Создайте файл .env (локально)

**ВАЖНО**: Создайте файл `.env` в папке `itprog` со своими настройками для локальной разработки:

```env
SECRET_KEY=django-insecure-_l)qruvtxef)vyyxb_srwhtjdm$mpa3g+(w#)-sw5d78)tfl#j
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

Этот файл **НЕ будет загружен** на GitHub (он в .gitignore).

---

## Шаг 4: Добавьте файлы в Git

```bash
git add .
```

---

## Шаг 5: Создайте первый коммит

```bash
git commit -m "Initial commit: Django project setup"
```

---

## Шаг 6: Подключите удаленный репозиторий

```bash
git remote add origin https://github.com/HasanXDeveloper/vladsite.git
```

---

## Шаг 7: Проверьте ветку

```bash
git branch -M main
```

---

## Шаг 8: Загрузите на GitHub

```bash
git push -u origin main
```

При запросе введите:
- **Username**: HasanXDeveloper
- **Password**: Ваш Personal Access Token (не обычный пароль!)

### Как получить Personal Access Token:

1. Откройте: https://github.com/settings/tokens
2. Нажмите **"Generate new token"** → **"Generate new token (classic)"**
3. Выберите срок действия и отметьте `repo` (полный доступ к репозиториям)
4. Нажмите **"Generate token"**
5. Скопируйте токен (он больше не появится!)

---

## ✅ Готово!

Ваш проект теперь на GitHub: https://github.com/HasanXDeveloper/vladsite

---

## 🔄 Как обновлять проект в будущем:

```bash
git add .
git commit -m "Описание изменений"
git push
```

---

## 📝 Что загружено на GitHub:

✅ Весь код проекта  
✅ requirements.txt  
✅ .gitignore  
✅ Инструкции по развертыванию  
❌ .env (секретные данные - НЕ загружаются)  
❌ db.sqlite3 (база данных - НЕ загружается)  
❌ Виртуальное окружение (venv)  

---

## 🚨 ВАЖНО для безопасности:

- **НИКОГДА** не загружайте `.env` файл с секретными ключами на GitHub
- `.gitignore` уже настроен правильно
- На VPS создайте новый `.env` с другим SECRET_KEY
