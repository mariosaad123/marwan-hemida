# مروان حميدة للتجارة والتوريدات

موقع ثابت خفيف (HTML/CSS/JS بدون أطر) لتوريد مهمات الحريق والمحابس والمواسير في القاهرة.

## التعديل
- المنتجات والنصوص ورقم الواتساب ورابط الموقع: `src/data.py`
- إعادة البناء: `python src/build.py`
- التشغيل محلياً: `python -m http.server 5178`

## تواصل معنا
املأ `ADDRESS` و `HOURS` و `MAP_EMBED` و `MAP_LINK` في `src/data.py` ثم أعد البناء.
أي خانة فاضية لا تظهر في الموقع.

## إضافة صور وفيديوهات
```
python src/add_media.py gate-valve-fire photo1.jpg photo2.jpg
python src/add_media.py reel 2239996190170885 gate.mp4
python src/build.py
```
معرّف المنتج هو قيمة `id` في `src/data.py`. الملف `00.webp` داخل مجلد المنتج هو غلاف الكارت (800×600).

## النشر على جوجل (لاحقاً)
الموقع حالياً مخفي عن محركات البحث (`INDEXABLE = False`). عند قرار النشر:
1. غيّر `INDEXABLE` إلى `True` وأعد البناء.
2. أضف الموقع في [Google Search Console](https://search.google.com/search-console) وأرسل `sitemap.xml`.
3. أنشئ [ملف نشاط تجاري على جوجل](https://business.google.com) بنفس الاسم والرقم.
4. ضع رابط الموقع في صفحة فيسبوك والواتساب.
5. يفضّل شراء دومين خاص ثم تعديل `SITE_URL` وإعادة البناء.
