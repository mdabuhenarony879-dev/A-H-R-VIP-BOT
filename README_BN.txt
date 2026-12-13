AHR BOT — RAILWAY DEPLOYMENT PACKAGE
====================================

এই ZIP-এ আপনার আপলোড করা মূল A H R BOT.py স্ক্রিপ্টটিই আপডেট করা হয়েছে।

Reliability আপডেট:
• API Panel/Capture Panel-সহ সব admin settings local DB snapshot-এ সেভ হয়।
• Firestore settings revision number সহ sync হয়; পুরোনো revision নতুন settings overwrite করতে পারে না।
• পুরোনো local + Firestore format একবার merge করার migration path আছে।
• JSON database atomic temp-file, fsync ও replace দিয়ে লেখা হয়।
• DB, logs, user index, stats, balance, withdrawal ও ban files /data Volume-এ রাখা হয়।
• পুরোনো working directory-র runtime files পাওয়া গেলে /data-তে কপি করার চেষ্টা হয়।
• User ID append-only journal-এ যোগ হয়; প্রতিটি নতুন ইউজারে পুরো JSON list rewrite হয় না।
• Firestore sync একটি serialized worker-এ চলে।
• 500 workers বাদ দিয়ে configurable worker pool ও bounded pending-update queue ব্যবহার করা হয়।
• Duplicate polling আটকাতে lock file /data-তে থাকে।
• Embedded Telegram token ও Firebase private key source code থেকে বাদ; Railway Variables-এ দিতে হবে।

Railway সেটআপ:
1. Service → Settings → Volumes → Add Volume → Mount Path: /data
2. Variables-এ দিন:
   BOT_TOKEN = নতুন Telegram Bot Token
   OWNER_ID = আপনার numeric Telegram user ID
   FIREBASE_CREDENTIALS_JSON = Firebase service-account JSON-এর সম্পূর্ণ JSON text
   DATA_DIR = /data
   DB_FILE = /data/bot_data.json
   BOT_LOCK_FILE = /data/ahr_bot_polling.lock
   BOT_WORKERS = 8
   BOT_MAX_PENDING_UPDATES = 512
3. Replicas = 1 রাখুন (বর্তমান getUpdates polling architecture)।
4. Deploy-এর পর Logs দেখুন; Shell-এ `python verify_data.py` চালান।
5. Backup: `python backup_data.py`; backup ZIP /data/backups/ এ থাকবে।

পুরোনো ডেটা:
আগের deployment-এর bot_data.json, users_list.json, user_stats.json, user_balances_local.json,
withdrawals_local.json ও banned_users.json থাকলে redeploy-এর আগে backup নিয়ে /data-তে কপি করুন।
যদি ephemeral storage থেকে পুরোনো ডেটা ইতিমধ্যে মুছে যায়, এই ZIP তা ফিরিয়ে আনতে পারবে না।

User capacity সম্পর্কে জরুরি কথা:
কোডে নির্দিষ্ট ৫০০/১০০০ user cap বসানো নেই। কিন্তু ২ লাখ–১০ লাখ বা তার বেশি ইউজার/একসঙ্গে active
users একটি Railway instance-এ চালানোর নিশ্চয়তা দেওয়া যায় না। বর্তমান bot long-polling এবং in-memory
user index ব্যবহার করে। লাখ-লাখ স্কেলের আগে বাস্তব load test, database pagination/optimization,
webhook workers, PostgreSQL/Redis queue এবং rate-limited broadcast architecture দরকার হবে।
Telegram নিজস্ব API rate limits-ও প্রযোজ্য। “কখনো crash করবে না” কোনো platform নিশ্চিত করে না;
এই পরিবর্তন crash risk ও settings reset-এর ঝুঁকি কমায়, absolute uptime guarantee নয়।

Security:
আগের source-এ Telegram bot token ও Firebase private key hardcoded ছিল। এই ZIP-এ সেগুলো নেই।
নিরাপত্তার জন্য BotFather থেকে token revoke করে নতুন token নিন এবং Firebase Console-এ পুরোনো
service-account key revoke/rotate করুন। নতুন secret কেবল Railway Variables-এ রাখুন।
