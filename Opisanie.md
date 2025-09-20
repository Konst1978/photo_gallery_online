Лучше открывать в текстовом редакроре

##### **Экзаменационный мини-проект**



Структурированное описание. Проект сделан в стиле Пользовательская часть, Административная часть, REST API.



**1. Описание проекта**



Веб-додаток «Фото Галерея Онлайн» разработан на базе Django, Python, с использованием PostgreSQL (через Docker).

Приложение состоит из пользовательской и административной частей.

Также реализован REST API (на Django REST Framework с JWT-аутентификацией), возможность тестировать эндпоинты через Postman.



Проект запускается командой:



docker compose up



&nbsp;	Адрес: http://localhost:8000/



&nbsp;	Админка: http://localhost:8000/admin/ - администратор: логин - root пароль - root



##### **2. Пользовательская часть**



**2.1 Регистрация пользователя**



* URL: /account/signup/
* Запрашиваются: полное имя (ФИО), город, страна, email, никнейм, пароль.
* Данные сохраняются в стандартную модель User + связанную модель Profile.



**2.2 Авторизация**



Встроенные страницы входа/выхода Django: /account/login/, /account/logout/.



**2.3 Загрузка фотографий**



* URL: /upload/ (доступен только авторизованным).
* Указываются название, описание, категории.
* Фото автоматически попадает на модерацию (статус PENDING).



**2.4 Просмотр галереи**



* URL: / (главная).
* Возможности:

&nbsp;	- фильтр по категории (?category=ID),

&nbsp;	- сортировка (?sort=date или ?sort=popular),

&nbsp;	- пагинация (?page=N\&page\_size=12|24|48).



**2.5 Детальная страница фото**



* URL: /photo/<id>/.
* Можно ставить/убирать лайки, оставлять комментарии.



**2.6 Лайки и комментарии**



* Реализованы как отдельные модели Like и Comment.
* Счётчик лайков синхронизируется в поле likes\_count у фотографии.



**2.7 Личный профиль**



* URL: /account/profile/.
* Список собственных фотографий с пагинацией.
* Возможность удалить своё фото (страница подтверждения).



##### **3. Административная часть**



**3.1 Управление категориями**



* Через стандартную админку (/admin/), модель Category.



**3.2 Модерация фотографий**



* В админке доступны действия: «Одобрить выбранные», «Отклонить выбранные».
* Также добавлены API-эндпоинты approve/reject (см. ниже).



**3.3 Удаление фотографий**



* В админке — стандартное удаление.
* В API — админ или владелец может удалить запись.



**3.4 Блокировка пользователей**



* В админке в модели User: снятие галочки «Активный» (is\_active=False).



**3.5 Статистика**



* URL: /admin/gallery/stats/.
* Доступ только для сотрудников (is\_staff).
* Показаны: количество фото по статусам, загрузки по дням (30 дней), топ-категории, топ-авторы, количество комментариев и лайков.



##### **4. REST API (для проверки через Postman)**



**Аутентификация**



* &nbsp;	POST /api/token/

&nbsp;	Вход: {"username": "...", "password": "..."}

&nbsp;	Ответ: {"access": "...", "refresh": "..."}



* &nbsp;	POST /api/token/refresh/

&nbsp;	Вход: {"refresh": "..."}

&nbsp;	Ответ: новый {"access": "..."}



* &nbsp;	При работе с защищёнными эндпоинтами в заголовке:



&nbsp;	Authorization: Bearer <access>



##### **5. Эндпоинты галереи**



###### **Категории**



* &nbsp;	GET /api/gallery/categories/ — список категорий
* &nbsp;	POST /api/gallery/categories/ — создать (только авторизованные)
* &nbsp;	GET /api/gallery/categories/{id}/ — детальная
* &nbsp;	PUT/PATCH/DELETE /api/gallery/categories/{id}/ — редактировать/удалять (авторизованные, в основном админ)



###### **Фотографии**



* &nbsp;	GET /api/gallery/photos/

&nbsp;	Параметры:

&nbsp;	- ?page=N и ?page\_size=K — пагинация

&nbsp;	- ?category=ID — фильтр по категории

&nbsp;	- ?ordering=created\_at|-created\_at|likes\_count|-likes\_count — сортировка



Анонимные видят только одобренные администратором фото; авторизованные — свои и одобренные; админ — все.



* &nbsp;	POST /api/gallery/photos/ — загрузить фото (авторизованный пользователь; статус PENDING).
* &nbsp;	GET /api/gallery/photos/{id}/ — деталка.
* &nbsp;	DELETE /api/gallery/photos/{id}/ — удалить (владелец или админ).
* &nbsp;	Дополнительные действия:



&nbsp;	- POST /api/gallery/photos/{id}/like/ — поставить лайк (авторизованный).

&nbsp;	- POST /api/gallery/photos/{id}/unlike/ — убрать лайк.

&nbsp;	- POST /api/gallery/photos/{id}/approve/ — одобрить (только админ).

&nbsp;	- POST /api/gallery/photos/{id}/reject/ — отклонить (только админ).



###### **Комментарии**



* &nbsp;	GET /api/gallery/comments/

&nbsp;	Параметры: ?photo=ID — фильтр по фото.

* &nbsp;	POST /api/gallery/comments/ — создать (авторизованный, поле photo, content).
* &nbsp;	GET /api/gallery/comments/{id}/ — деталка.
* &nbsp;	PUT/PATCH/DELETE /api/gallery/comments/{id}/ — редактировать/удалить (автор или админ).



**6. Структура проекта**



* &nbsp;	Видна по структуре папок и файлов в самом проекте. 



##### **6. Вывод**



Все требования задания реализованы:



* регистрация с расширенными данными,



* загрузка и просмотр фото,



* категории, сортировки, лайки и комментарии,



* административные возможности (категории, модерация, удаление, блокировки),



* статистика в админке,



* REST API с JWT для проверки через Postman.











##### 	**Быстрые шаги (Postman)**



**A. Получить токен (JWT)**



* &nbsp;	Метод: POST

&nbsp;	URL: http://localhost:8000/api/token/

&nbsp;	Headers: Content-Type: application/json

&nbsp;	Body (raw JSON):



&nbsp;	{

&nbsp;	  "username": "root",

&nbsp;	  "password": "…"

&nbsp;	}





* &nbsp;	В ответе будут access и refresh.

&nbsp;	Скопиррвать access → в следующие запросы добавлять заголовок:



&nbsp;	Authorization: Bearer <access>



**B. Категории**



* &nbsp;	GET /api/gallery/categories/ — список (публично).



* &nbsp;	POST /api/gallery/categories/ — создать (нужен токен).



&nbsp;	{

&nbsp;	  "name": "Nature",

&nbsp;	  "slug": "nature"

&nbsp;	}



**C. Фото**



* &nbsp;	GET /api/gallery/photos/ — список (анонимно видно только APPROVED).

&nbsp;	Параметры: ?page=1\&page\_size=12\&category=1\&ordering=-likes\_count



* &nbsp;	POST /api/gallery/photos/ — загрузка фото (multipart/form-data, нужен токен):



&nbsp;	- title: text

&nbsp;	- description: text

&nbsp;	- categories: text (можно несколько строк с одинаковым ключом, например 1, 2)

&nbsp;	- image: file (выбрать файл)



* &nbsp;	GET /api/gallery/photos/{id}/ — детально.
* &nbsp;	POST /api/gallery/photos/{id}/like/ — лайк (нужен токен).
* &nbsp;	POST /api/gallery/photos/{id}/unlike/ — убрать лайк (нужен токен).
* &nbsp;	DELETE /api/gallery/photos/{id}/ — удалить (владелец или админ; нужен токен).



**D. Комментарии**



* &nbsp;	GET /api/gallery/comments/?photo={id} — список комментов к фото.
* &nbsp;	POST /api/gallery/comments/ — создать (нужен токен):



&nbsp;	{

&nbsp;	  "photo": 1,

&nbsp;	  "content": "Nice shot!"

&nbsp;	}



**E. Модерация (только админ)**



* &nbsp;	POST /api/gallery/photos/{id}/approve/ — одобрить.
* &nbsp;	POST /api/gallery/photos/{id}/reject/ — отклонить.



**F. Обновить токен**



* &nbsp;	POST /api/token/refresh/



&nbsp;	{

&nbsp;	  "refresh": "<refresh\_from\_step\_A>"

&nbsp;	}





**Внутри уже настроены группы запросов:**



* Auth (JWT) — получить и обновить токен;



* Categories — список и создание;



* Photos — список, создание (multipart), деталка, лайк/анлайк, удаление;



* Comments — список по фото, создание;



* Admin — approve/reject.



