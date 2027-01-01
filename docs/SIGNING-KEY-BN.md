# S-Droid Signing Key — বাংলা গাইড

F-Droid client repo index-এর সাইন যাচাই করে। এই key-টাই S-Droid-এর পরিচয়।

## নিয়ম

- **Private key / keystore কখনো public repo-তে commit করবে না।**
- Key শুধু GitHub Secrets-এ থাকবে, workflow চালানোর সময় অস্থায়ীভাবে ব্যবহার হয়ে মুছে যাবে।
- Key হারালে বা বদলালে ব্যবহারকারীদের F-Droid থেকে পুরোনো S-Droid repo মুছে নতুন করে যোগ করতে হবে। তাই backup জরুরি।

## Key বানানো (একবার)

কম্পিউটারে Java থাকলে:

```bash
keytool -genkeypair -v -keystore s-droid-keystore.p12 -storetype PKCS12 \
  -alias s-droid -keyalg RSA -keysize 4096 -validity 10950 \
  -dname "CN=S-Droid, O=CYBER TEAM HELP, C=BD"
```

তারপর base64 করে GitHub repo → Settings → Secrets and variables → Actions-এ এই secretগুলো বসাও:

| Secret | মান |
|---|---|
| `FDROID_KEYSTORE_BASE64` | `base64 -w0 s-droid-keystore.p12` এর output |
| `FDROID_KEYSTORE_PASS` | keystore password |
| `FDROID_KEY_PASS` | key password |
| `FDROID_KEY_ALIAS` | `s-droid` |

## Backup

`s-droid-keystore.p12` ফাইল আর password দুটোই নিরাপদ জায়গায় (যেমন password manager / encrypted backup) রাখো। GitHub-এ বা chat-এ পাঠাবে না।

Secret না থাকলে workflow unsigned index বানাবে — F-Droid client সতর্কবার্তা দেখাতে পারে, তাই signed করাই ভালো।
