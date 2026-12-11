[![English](https://img.shields.io/badge/lang-English-lightgrey)](README.md) [![Русский](https://img.shields.io/badge/lang-Русский-brightgreen)](README_RU.md)

<h1>Бот желаний✨</h1>

<h3>Описание</h3>
<p>Бот создан для того, чтобы каждый мог оставить в нем свои пожелания по поводу подарка и поделиться ими со своими друзьями!</p>
<p>Отличительной чертой от аналогов можно считать то, что бот работает полностью через сообщения в самом мессенджере, а не использует mini-app что делает его более простым в использовании.</p>

<h3>Возможности</h3>
<ul>
  <li>Создание и просмотр собственного вишлиста подарков</li>
  <li>Просмотр вишлиста друга по username</li>
  <li>Добавление новых подарков (текст + изображение)</li>
  <li>Удаление подарков из своего вишлиста</li>
  <li>Закрытие вишлиста кодовым словом (для приватности)</li>
  <li>Работа полностью через обычные сообщения в Telegram (без mini-app)</li>
</ul>

<h3>Видеодемонстрация</h3>
<p>Посмотрите работу бота и интерфейс в действии:</p>
<img src="assets/video1.gif" width="600">
<img src="assets/video2.gif" width="600">

<h3>Принцип работы</h3>
<p>Для понимания работы бота я составил подобие диаграммы деятельности.</p>

<img src="assets/diagram_ru.png" width="800">

<p>Диаграмма выше показывает основные сценарии работы бота. Она создана для иллюстрации того, как бот обрабатывает действия пользователя: просмотр вишлистов (<code>ShowFriendList_handler.py</code> для просмотра вишлиста друзей и <code>ShowMyList_handler.py</code> для просмотра своего вишлиста), создание подарков (<code>CreateNewGift_handler.py</code>), закрытие вишлистов кодовым словом (<code>CloseMyList_handler.py</code>) и удаление подарков (<code>DeleteMyGift_handler.py</code>).</p>

<p>Так же стоит уделить внимание файлам <code>db.py</code> и <code>wishlist_view.py</code></p>

<p><code>wishlist_view.py</code> - содержит инструкцию для вызова самого вишлиста и сборки его в сообщения. Применяеется в <code>ShowFriendList_handler.py</code>, <code>ShowMyList_handler.py</code> а так же в <code>DeleteMyGift_handler.py</code></p>

<p><code>db.py</code> - указания подключения к бд и функцию регистрации пользователей в таблицу <code>users</code></p>

<h3>Требования к окружению</h3>
<table>
  <tr>
    <td><b>Python</b></td>
    <td>v3.13</td>
  </tr>
  <tr>
    <td><b>База данных</b></td>
    <td>PostgreSQL v18.6</td>
  </tr>
  <tr>
    <td><b>Библиотеки Python</b></td>
    <td><code>python-telegram-bot==22.5</code>, <code>psycopg2</code></td>
  </tr>
  <tr>
    <td><b>Telegram</b></td>
    <td>Токен бота от @BotFather</td>
  </tr>
  <tr>
    <td><b>Доступ к базе данных</b></td>
    <td>Доступ к экземпляру PostgreSQL (имя БД, пользователь, пароль, хост, порт)</td>
  </tr>
</table>

<h3>Настройка базы данных</h3>
<p>Следующий SQL-скрипт создаёт таблицы, необходимые для работы бота:</p>

```sql
CREATE TABLE users
(
    user_id BIGINT PRIMARY KEY,
    username VARCHAR(32) UNIQUE,
    wishlist_code VARCHAR(64)
);

CREATE TABLE gifts
(
    id SERIAL PRIMARY KEY,
    user_id BIGINT NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    label TEXT NOT NULL,
    image_file_id VARCHAR(255),
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_gifts_user_id ON gifts(user_id);
```

<h3>Установка</h3>
<ol>
  <li>Клонируйте репозиторий:
    <pre><code>git clone https://github.com/Dunwitch666/Wish-list-telegram-bot.git</code></pre>
    <pre><code>cd Wish-list-telegram-bot</code></pre>
  </li>
  <li>Установите Python 3.13.</li>
  <li>Установите зависимости:
    <pre><code>pip install python-telegram-bot psycopg2-binary python-dotenv</code></pre>
  </li>
  <li>Разверните PostgreSQL и создайте базу данных для бота.</li>
  <li>Настройте переменные окружения в .env файле: токен бота (<code>BOT_TOKEN</code>) и параметры подключения к БД.</li>
  <li>Запустите бота:
    <pre><code>python main.py</code></pre>
  </li>
</ol>

<h3>Стек</h3>
<ul>
  <li>python v3.13</li>
  <li>python telegram bot v22.5</li>
  <li>PostgreSQL v18.6</li>
  <li>psycopg2</li>
</ul>
