# علاء حميدة للتجارة والتوريدات

موقع ثابت خفيف (HTML/CSS/JS بدون أطر) لتوريد مهمات الحريق والمحابس والمواسير في القاهرة.

## التعديل
- المنتجات والنصوص ورقم الواتساب ورابط الموقع: `src/data.py`
- إعادة البناء: `python src/build.py`
- التشغيل محلياً: `python -m http.server 5178`

## إضافة الصور والفيديوهات
```
python src/add_media.py gate-valve-fire photo1.jpg photo2.jpg clip.mp4
python src/add_media.py reel 2239996190170885 gate.mp4
python src/build.py
```
معرّف المنتج هو قيمة `id` في `src/data.py`. الصور تحل تلقائياً محل الرسومات التوضيحية.

## الظهور على جوجل
1. أضف الموقع في [Google Search Console](https://search.google.com/search-console) وأرسل `sitemap.xml`.
2. أنشئ [ملف نشاط تجاري على جوجل](https://business.google.com) بنفس الاسم والرقم (أهم خطوة للظهور في القاهرة والخرائط).
3. ضع رابط الموقع في صفحة فيسبوك والواتساب.
4. يفضّل شراء دومين خاص ثم تعديل `SITE_URL` وإعادة البناء.
