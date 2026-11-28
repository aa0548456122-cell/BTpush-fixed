# BTPush Fixed

גרסה נפרדת של BTPush למחשב Windows, עם תיקון תאימות לתשובות ה-API של אותנטי.

## מה תוקן
- תמיכה בשמות שדות באנגלית ובעברית בתשובות אותנטי.
- תמיכה במפתחות `messages` / `הודעות` וב-`channels` / `ערוצים`.
- הגדלת זמן ההמתנה לבקשות HTTP מ-20 ל-60 שניות.

## בנייה
הפעלת GitHub Actions בונה את BTPush.exe על Windows ומעלה אותו כ-artifact להורדה.
הקוד מבוסס על הפרויקט המקורי של [Xnet2/btpush](https://github.com/Xnet2/btpush).
