# نشر أول إصدار على GitHub
1. فك ضغط حزمة المشروع. نزّل GitHub Desktop وسجّل الدخول.
2. من File اختر Add local repository وحدد المجلد اللي فيه README.md. لو ظهر إنه مش مستودع، اختار create a repository here. اتأكد إن المسار النهائي نفس المجلد وإن الملفات ظاهرة، بما فيها .github/workflows/check.yml.
3. لو الملفات لسه في Changes، اكتب Initial release واضغط Commit to main. اضغط Publish repository وحدد الخصوصية. للنشر العام راجع ترخيص MIT وألغ اختيار Keep this code private.
4. من History اضغط بالزر اليمين على آخر commit واختر Create Tag واكتب v1.0.0 ثم اضغط Push origin لإرسال الوسم. تابع Actions ثم Releases. لو رفع الوسم مش متاح من الواجهة، شغّل الأمرين التاليين من مجلد المشروع بعد نشره. تخطّ أول أمر لو الوسم موجود محليًا.
```sh
git tag v1.0.0
git push origin v1.0.0
```
5. افتح الإصدار وحمّل ملف التثبيت المرفق. لو فشل النشر راجع صلاحيات Actions ووجود الوسم وتطابق رقم النسخة مع عنوان SKILL.md. تجنّب إنشاء إصدار يدوي بنفس الوسم قبل التشغيل.

للتحديث عدّل رقم النسخة في عنوان SKILL.md وسجل التغييرات. بعد الاختبار ارفع وسمًا جديدًا بنفس الرقم مسبوقًا بحرف v. المستخدم يحدّث نسخته من ملف الإصدار الجديد. النشر لا يبدّل النسخ المثبتة تلقائيًا.

For a local CLI discovery check from the repository root use `npx skills add . --list` with a trusted Skills CLI. Public directory listing depends on the service. Replace OWNER/REPO in example commands with the actual GitHub path.
