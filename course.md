# مسیر ۴: Psycopg 3 و لایهٔ دسترسی به داده

این مرحله پلی است میان دانستن SQL و ساخت یک برنامهٔ واقعی که بتواند داده‌ها را با اطمینان ذخیره و بازیابی کند.

در پروژهٔ دستیار آموزشی، مثلاً وقتی دانشجو آزمونی را تمام می‌کند، باید نتیجه ذخیره شود؛ اگر ذخیره‌سازی شکست خورد، نباید داده‌ای ناقص باقی بماند. اگر ده‌ها کاربر هم‌زمان درخواست بفرستند، نباید برای هر درخواست یک اتصال جدید و کنترل‌نشده به PostgreSQL بسازیم.

هدف نهایی: بتوانی لایه‌ای برای ارتباط با دیتابیس طراحی کنی که امن، قابل‌آزمایش، قابل‌نگهداری و سازگار با اجرای ناهمگام باشد.

## ۱. منابع اصلی و لینک‌های مستقیم

[GitHub - psycopg/psycopg: New generation PostgreSQL database adapter for the Python programming language](https://images.openai.com/static-rsc-4/ZLrnTDoHoGo0XJ6gJgAv94vZnZmwjhQcMSHLBLqok-HpyqTTaRZx_tyk6cNZHFFhw_PB1LhxBiLhjY3oiF_4uI7lSVF_ii4YrfBfRhx1ssAnTEyJgVZVCEkMmiUK0oWnzd11TP0yk_Y9Jp-t4s28akSH0uVtryScwhxxz0J5lRU?purpose=inline)

۱. مستندات رسمی Psycopg 3

[Psycopg 3 — Documentation](https://www.psycopg.org/psycopg3/docs/?utm_source=chatgpt.com)

[اتصال و اجرای Query](https://www.psycopg.org/psycopg3/docs/basic/usage.html?utm_source=chatgpt.com)

[نسخهٔ Async](https://www.psycopg.org/psycopg3/docs/advanced/async.html?utm_source=chatgpt.com)

منبع اصلی این مرحله است. هم API همگام را یاد بگیر و هم API ناهمگام را؛ این دو از نظر الگوی استفاده شبیه‌اند، اما نوع اتصال و رفتارشان یکسان نیست.

[7 Psycopg3 Features That Make Postgres Fly | by Bhagya Rana | Medium](https://images.openai.com/static-rsc-4/O_ywIttyZqnvthRSjEoMa2gl6opCFn7j8br0dHXcBC49Vtf9vXEkzWwAd66BKKuWM1QCN-63aM2q1KTnqrDk3y0zL5_fdqEpu_QHrkZT7sPH7mDjEJNV5JuUTHIgrH-r3LcH9pAQZIE5f2I-wVjJZG6Jr3jLqeC3yJIZAh1ZFp8?purpose=inline)

۲. مدیریت Connection و Pool

[Connection Pools](https://www.psycopg.org/psycopg3/docs/advanced/pool.html?utm_source=chatgpt.com)

[Transactions](https://www.psycopg.org/psycopg3/docs/basic/transactions.html?utm_source=chatgpt.com)

برای مدیریت تعداد اتصالات، استفادهٔ مجدد از connectionها و فهمیدن این‌که context manager دقیقاً چه مسئولیتی دارد.

[Escaping Single Quotes in PostgreSQL: Best Practices for Developers and DBAs | by Ajaymaurya | Medium](https://images.openai.com/static-rsc-4/sGYpN3P8B_8Qjr_5i8_fVzG-yBzBGBiR4oZHSw0u4GaKTo9_RFdEKpkzqgmQemuqKr2sqCtOLMF3WWvqmwo-8A8Fx4OGz_UBqPLg1Pv_wacYCntRXKSEvCiepRX9yfaZifoWjFy_5Fdh4a0AZYg_Kix8m5a9mlGNV1YUBuXC0I0?purpose=inline)

۳. امنیت Query و مدیریت خطا

[پارامترهای Query و اجرای SQL](https://www.psycopg.org/psycopg3/docs/basic/params.html?utm_source=chatgpt.com)

[خطاها و Exceptionها](https://www.psycopg.org/psycopg3/docs/api/errors.html?utm_source=chatgpt.com)

برای جلوگیری از SQL Injection، شناخت خطاهای دیتابیس و تشخیص خطاهایی که قابل بازیابی‌اند از خطاهایی که باید به لایهٔ بالاتر گزارش شوند.

[Пишем обёртку над SQLAlchemy Сore / Хабр](https://images.openai.com/static-rsc-4/hLrpLa-52gHNOcnRQ4SyAS4DH-pZK3OxK7YU_5JKUL5bibb6rf_T8Lz4-SoQxXileWVaaif0gPAY0qE7q4nmpVcpuMnNYLXCbeGqA_V5kGOFXO8UFQDl65WMMs2v_prhMwBDUhm2Qe0N2XoXlsJLa8eXpJA_VSOXyriSd-vqiw4?purpose=inline)

۴. مقایسهٔ SQL مستقیم و ORM

[SQLAlchemy 2.0 Tutorial](https://docs.sqlalchemy.org/en/20/tutorial/?utm_source=chatgpt.com)

[Alembic — Database Migrations](https://alembic.sqlalchemy.org/en/latest/tutorial.html?utm_source=chatgpt.com)

Psycopg در اصل درایور PostgreSQL است؛ SQLAlchemy یک لایهٔ بالاتر برای کار با SQL و ORM ارائه می‌کند. یادگیری این تفاوت کمک می‌کند ابزار مناسب را آگاهانه انتخاب کنی.

[Use pytest-postgresql for database testing | Khuyen Tran posted on the topic | LinkedIn](https://images.openai.com/static-rsc-4/ivC11gE2tAhKehFVkh7biP6aX2oP6dbnrpDX4YlnhnpPabKhSc6jM6TFxppU313kky3cIjU73-m-kTVtaUUqeOunXRGqJ5cjUw7mcetblw2izlnLcw7iCNFRK_bna1AdCqmavk5cjkqWoa5nJxOngWZkH3_ewB_0tXVkZ-ENOhw?purpose=inline)

۵. تست دیتابیس واقعی

[Testcontainers for Python](https://testcontainers-python.readthedocs.io/en/latest/?utm_source=chatgpt.com)

[pytest](https://docs.pytest.org/en/stable/?utm_source=chatgpt.com)

برای اجرای تست‌های یکپارچه با PostgreSQL آزمایشی، بدون وابسته کردن تست‌ها به دیتابیس اصلی پروژه.

نکته: مستندات Psycopg ممکن است با نسخهٔ نصب‌شده تفاوت داشته باشد. هنگام مطالعه، نسخهٔ مستندات را با نسخهٔ واقعی پکیج تطبیق بده.

## ۲. ترتیب یادگیری پیشنهادی

این ترتیب را دنبال کن تا به‌جای حفظ کردن APIها، بفهمی مسئولیت هر لایه چیست.

| مرحله | مبحث                    | تمرین تسلط                                               |
| ----- | ----------------------- | -------------------------------------------------------- |
| ۱     | Connection و Cursor     | اتصال به PostgreSQL، اجرای `SELECT` و خواندن نتیجه       |
| ۲     | Parameterized Queries   | جست‌وجوی دانشجو با ورودی کاربر، بدون ساخت SQL با رشته‌ها |
| ۳     | Transaction و Rollback  | ذخیرهٔ نتیجهٔ آزمون به‌صورت اتمیک                        |
| ۴     | Context Manager         | آزادسازی درست اتصال و rollback در زمان خطا               |
| ۵     | Async Psycopg           | اجرای Query با `AsyncConnection` و `await`               |
| ۶     | Connection Pool         | مدیریت تعداد اتصال‌ها زیر بار هم‌زمان                    |
| ۷     | خطا، Timeout و Retry    | بازیابی کنترل‌شده از قطعی‌های موقت                       |
| ۸     | Repository Pattern      | جدا کردن منطق برنامه از جزئیات PostgreSQL                |
| ۹     | SQL مستقیم در برابر ORM | مقایسهٔ Psycopg و SQLAlchemy                             |
| ۱۰    | تست یکپارچه             | آزمودن commit، rollback، constraint و خطاهای واقعی       |

## ۳. درس اول: Connection، Cursor و Query امن

برای شروع، Psycopg 3 را نصب کن:

```
pip install "psycopg[binary]"
```

این مثال به یک سرور PostgreSQL قابل‌دسترسی نیاز دارد. فرض می‌کنیم دیتابیس و جدول `students` را از مسیر SQL قبلی ساخته‌ای.

### اجرای همگام

```
import psycopgdef get_student(student_id: int):    with psycopg.connect(        "dbname=learning_assistant user=postgres"    ) as conn:        with conn.cursor() as cur:            cur.execute(                """                SELECT id, name                FROM students                WHERE id = %s                """,                (student_id,),            )            return cur.fetchone()
```

در این کد:

- Connection (`conn`) نمایندهٔ اتصال به دیتابیس است و تراکنش‌ها را مدیریت می‌کند.
- Cursor (`cur`) برای اجرای Query و دریافت نتایج استفاده می‌شود.
- `execute()` دستور SQL را اجرا می‌کند.
- `fetchone()` یک ردیف از نتیجه را برمی‌گرداند؛ اگر ردیفی وجود نداشته باشد، `None` برمی‌گرداند.
- `with` کمک می‌کند منابع درست مدیریت شوند. خروج از context اتصال، در حالت عادی commit و در صورت بروز exception rollback را انجام می‌دهد و اتصال را می‌بندد.

در مثال بالا، تابع پس از خواندن نتیجه خارج می‌شود و اتصال بسته می‌شود. در یک سرویس پرترافیک، معمولاً از connection pool استفاده می‌کنیم تا مجبور نباشیم برای هر درخواست اتصال جدید بسازیم.

## ۴. مهم‌ترین اصل امنیتی: پارامتری‌سازی Query

فرض کن دانشجو نامش را در فرم جست‌وجو وارد می‌کند.

روش ناامن:

```
# این روش را استفاده نکنquery = (    "SELECT id, name FROM students "    f"WHERE name = '{student_name}'")cur.execute(query)
```

اگر ورودی کاربر شامل کد SQL مخرب باشد، ترکیب مستقیم آن با رشته می‌تواند ساختار Query را تغییر دهد.

روش صحیح در Psycopg:

```
cur.execute(    "SELECT id, name FROM students WHERE name = %s",    (student_name,),)
```

Psycopg مقدار ورودی را به‌عنوان دادهٔ پارامتری مدیریت می‌کند، نه بخشی از ساختار SQL. توجه کن که placeholder در Psycopg برابر `%s` است، حتی برای مقداری از نوع عددی؛ و `(student_name,)` یک tuple تک‌عضوی است.

قاعدهٔ مهم: مقدارها را پارامتری کن؛ برای نام جدول یا ستون از placeholder معمولی استفاده نکن. اگر لازم است نام یک شناسهٔ SQL را پویا انتخاب کنی، از ابزارهایی مانند `psycopg.sql.Identifier` استفاده کن و ورودی مجاز را نیز محدود کن.

منبع: [Psycopg — Passing parameters to SQL queries](https://www.psycopg.org/psycopg3/docs/basic/params.html?utm_source=chatgpt.com)

## ۵. تراکنش و rollback هنگام خطا

فرض کن پس از آزمون، باید نتیجهٔ دانشجو ثبت شود و وضعیت پیشرفت او هم به‌روزرسانی شود. اگر ثبت نتیجه موفق باشد ولی به‌روزرسانی پیشرفت شکست بخورد، نباید سیستم در وضعیت نیمه‌کاره باقی بماند.

### منطق تراکنش

شروع تراکنش

ثبت نتیجهٔ آزمون

به‌روزرسانی پیشرفت دانشجو

هر دو موفق

COMMIT

یکی شکست بخورد

ROLLBACK

این مثال فرض می‌کند هر دو تغییر داخل یک تراکنش PostgreSQL انجام می‌شوند.

نمونهٔ کد:

```
import psycopgdef save_assessment(    conn: psycopg.Connection,    student_id: int,    score: float,) -> None:    with conn.transaction():        conn.execute(            """            INSERT INTO assessment_attempts (student_id, score)            VALUES (%s, %s)            """,            (student_id, score),        )        conn.execute(            """            UPDATE students            SET name = name            WHERE id = %s            """,            (student_id,),        )
```

دستور `UPDATE` بالا فقط برای نشان دادن محل دومین عملیات در تراکنش است؛ در پروژهٔ واقعی باید آن را با تغییر واقعی وضعیت پیشرفت جایگزین کنی. اگر هر دستور exception ایجاد کند، context تراکنش rollback خواهد کرد، مشروط بر اینکه exception مدیریت نشود و به بیرون از context برسد.

منبع: [Psycopg — Transactions](https://www.psycopg.org/psycopg3/docs/basic/transactions.html?utm_source=chatgpt.com)

## ۶. نسخهٔ ناهمگام با Async Psycopg

از آنجا که مسیر قبلی‌ات Async Python بوده، لازم است نسخهٔ async را هم تمرین کنی.

```
import asyncioimport psycopgasync def get_student(student_id: int):    async with await psycopg.AsyncConnection.connect(        "dbname=learning_assistant user=postgres"    ) as conn:        async with conn.cursor() as cur:            await cur.execute(                "SELECT id, name FROM students WHERE id = %s",                (student_id,),            )            return await cur.fetchone()async def main():    student = await get_student(1)    print(student)asyncio.run(main())
```

در این نسخه، عملیات دیتابیس از API ناهمگام استفاده می‌کند:

- `AsyncConnection` برای اتصال async
- `await` برای عملیات ناهمگام
- `async with` برای مدیریت منابع
- `await cur.fetchone()` برای دریافت نتیجه

صرف استفاده از API ناهمگام به این معنی نیست که Query دیتابیس سریع‌تر شده است؛ مزیت اصلی این است که هنگام انتظار برای I/O، event loop می‌تواند کارهای دیگر را اجرا کند.

منبع: [Psycopg — Asynchronous operations](https://www.psycopg.org/psycopg3/docs/advanced/async.html?utm_source=chatgpt.com)

## ۷. Connection Pool: چرا در برنامهٔ واقعی مهم است؟

اگر هر درخواست وب یک اتصال جدید بسازد، در تعداد درخواست بالا ممکن است منابع PostgreSQL تمام شوند یا زمان زیادی صرف ایجاد اتصال شود. Pool تعداد مشخصی اتصال را نگه می‌دارد و پس از استفاده، آن‌ها را دوباره در اختیار درخواست‌های دیگر قرار می‌دهد.

منبع: [Psycopg Connection Pool](https://www.psycopg.org/psycopg3/docs/advanced/pool.html?utm_source=chatgpt.com)

برای شروع، بستهٔ Pool را جداگانه نصب کن:

```
pip install "psycopg_pool"
```

وقتی به این بخش رسیدی، باید این موارد را بررسی کنی:

- حداقل و حداکثر تعداد اتصال‌ها
- زمان انتظار برای گرفتن اتصال
- آزاد کردن اتصال پس از استفاده
- رفتار برنامه وقتی Pool پر است
- بستن Pool هنگام خاموش شدن برنامه

## ۸. Repository Pattern: جدا کردن منطق از دیتابیس

در دستیار آموزشی، سرویس ارزیابی نباید مجبور باشد جزئیات SQL را بداند.

ساختار ساده‌ای مثل این را در نظر بگیر:

```
app/
├── domain/
│   └── assessment.py
├── repositories/
│   └── assessment_repository.py
├── services/
│   └── assessment_service.py
├── infrastructure/
│   └── database.py
└── tests/
    └── test_assessment_repository.py
```

- `domain`: قوانین و مدل‌های اصلی کسب‌وکار
- `repositories`: Queryها و عملیات ذخیره‌سازی
- `services`: هماهنگ کردن منطق ارزیابی و ذخیرهٔ نتیجه
- `infrastructure`: اتصال‌ها، Pool و پیکربندی دیتابیس
- `tests`: بررسی رفتار واقعی لایهٔ ذخیره‌سازی

Repository نباید صرفاً یک لایهٔ اضافی برای هر Query باشد؛ ارزشش این است که مرز مشخصی میان منطق برنامه و شیوهٔ نگهداری داده ایجاد کند.

## ۹. تمرین اول — بررسی درک مفاهیم

## آزمایشگاه Psycopg شمارهٔ ۱

سؤال ۱ — امنیت

چرا این کد خطرناک است و چگونه آن را اصلاح می‌کنی؟

```
cur.execute(    f"SELECT * FROM students WHERE id = {student_id}")
```

سؤال ۲ — تراکنش

اگر دو دستور SQL داخل یک تراکنش اجرا شوند و دستور دوم شکست بخورد، چه اتفاقی باید برای تغییر اول بیفتد؟ چه زمانی این رفتار تضمین می‌شود؟

سؤال ۳ — Async

تفاوت `conn.execute(...)` در API همگام و `await conn.execute(...)` در API ناهمگام چیست؟ چرا اجرای API همگام داخل یک مسیر async ممکن است مشکل‌ساز شود؟

سؤال ۴ — طراحی

در دستیار آموزشی، کدام بخش باید مسئول اجرای SQL باشد: `assessment_service.py` یا `assessment_repository.py`؟ سرویس چه مسئولیتی دارد؟

بررسی پاسخ‌ها و ادامهٔ مسیر

بعد از این تمرین، گام بعدی ما ساخت یک Repository واقعی برای `assessment_attempts` خواهد بود؛ همراه با تست PostgreSQL، تراکنش، خطایابی و نسخهٔ async. این تمرین، دانش SQL و Async را به کدی تبدیل می‌کند که بتوانی در پروژهٔ واقعی به آن تکیه کنی.