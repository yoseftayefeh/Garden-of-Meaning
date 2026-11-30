# باغ معنا | Garden of Meaning

یک پلتفرم دانش فارسیِ میان‌رشته‌ای که روان‌شناسی (سازوکارهای دفاعیِ فروید–ویلانت–آنا فروید)، ادبیات فارسی (حافظ، مولانا، سعدی، خیام، عطار، باباطاهر)، فلسفه و معنا را به هم پیوند می‌زند — با رویکرد **Persian Botanical Academic**.

> محتوای سایت **آموزشی** است؛ تشخیص روان‌پزشکی یا روان‌درمانی ارائه نمی‌دهد. اگر افکار خودآزاری دارید، ایران: اورژانس اجتماعی **۱۲۳** / **۱۱۵** · خارج از ایران: خط بحران محلی کشور خودتان.

## اجرا (محلی)
```bash
git clone https://github.com/yoseftayefeh/Garden-of-Meaning.git
cd Garden-of-Meaning
python3 -m http.server 8080
# http://localhost:8080
```
هیچ وابستگی/بسته‌ای لازم نیست؛ سایت استاتیک است.

## انتشار
مخزن روی **GitHub Pages** از شاخهٔ `main` و ریشه سرو می‌شود. هر push به `main` سایت را به‌روز می‌کند. شاخه‌های توسعه (`2.1-botanical-academic`) جداگانه مرور و سپس merge می‌شوند.

## ساختار
```
index.html            اپ اصلی (تک‌فایل React باندل‌شده + دارایی‌های استاتیک)
methodology.html      روش‌شناسی: چارچوب A/B/C، گردش‌کار بازبینی، محدودیت‌ها
knowledge-map.html    نقشهٔ دانش تعاملی (SVG دست‌ساز، ۷۱ گره · ۹۸ پیوند، بدون وابستگی)
lab.html              آزمایشگاه یادگیری (تمرین‌های تعاملی + بازخورد)
philosophy.html       فلسفه و معنا (۶ تم میان‌رشته‌ای)
search.html           جست‌وجوی یکپارچهٔ فارسی‌آگاه (ی/ي · ک/ك · نیم‌فاصله)
404.html              صفحهٔ ۴۰۴ فارسی
manifest.webmanifest  PWA پایه (نام، آیکن، RTL، start_url «.»)
icon-192/512.png, apple-touch-icon.png, og-image.png
fonts/                vazirmatn.ttf · estedad.ttf · notonaskh.ttf (خودمیزبان، OFL)
data/                 (آمادهٔ مهاجرت) taxonomy/nodes/edges — فعلاً داخل صفحات embed شده
docs/                 design-system.md · scientific-guidelines.md · editorial-guidelines.md
AUDIT.md              ممیزی فنی/محتوایی · CHANGELOG-2.0.md · CHANGELOG-2.1.md
```

## افزودن محتوا جدید
### یک دفاع جدید (داخل اپ اصلی)
اپ خانه‌ای تک‌فایلی است؛ اضافه‌کردن کارت دفاع یعنی افزودن شیء `{id:"dNN", fa, en, level, school, source, definition, examples, signal, verse:{...}}` به آرایهٔ `DEFENSES` داخل باندل (دقت: فایل minified است؛ با دست ادیت نکنید مگر با استخراج و `node --check`). سپس **knowledge-map.html** را از همان منبع بازتولید کنید (اسکریپت استخراج در انتهای CHANGELOG-2.1.md).
### یک صفحهٔ جدید
کپیِ `methodology.html` را از header/footer و `@font-face` استفاده کنید؛ به `sitemap.xml` و ناوبری همهٔ صفحات اضافه کنید؛ `aria-current="page"` را روی لینک خودش تنظیم کنید.
### یک تحلیل شعر/خوانش
مطابق `docs/scientific-guidelines.md`: متن ← زمینه ← تعریف علمی ← تفسیر + برچسب A/B/C ← بدیل‌ها ← محدودیت ← ارجاع.

## کیفیت و راستی‌آزمایی
- اعتبارسنجی لینک‌های داخلی و ساختار HTML در CI محلی با اسکریپت پایتون (بدون وابستگی).
- آزمون تعاملی با Playwright (هر دو تم، موبایل ۳۹۰px): بدون خطای کنسول، کلیک روی گره‌ها/گزینه‌ها/جست‌وجو.
- روش‌شناسی کامل و تعهدات عدم-تولید در `docs/scientific-guidelines.md`.

## مجوز و حقوق
متون کلاسیک فارسی (حافظ، مولوی، سعدی، …) عمومی‌اند. تصاویر زمینه و نمادها: تولید/مجوز با سازندهٔ پروژه. کد: بدون لایسنس صریح تا اطلاع ثانوی — پیش از بازنشر هماهنگ کنید.

نگه‌دارنده: [@yosef_tyfh](https://www.instagram.com/yosef_tyfh)
