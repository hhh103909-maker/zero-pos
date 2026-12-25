'use strict';
// Run locally with GOOGLE_APPLICATION_CREDENTIALS pointing to a Firebase service-account JSON.
// Never upload that JSON file to GitHub or include it in this project archive.
const admin = require('firebase-admin');
const [uid,email] = process.argv.slice(2);
if(!uid||!email){console.error('Usage: node bootstrap-admin.js FIREBASE_AUTH_UID EMAIL');process.exit(1);}
admin.initializeApp({credential:admin.credential.applicationDefault(),databaseURL:'https://zero-pos-b6257-default-rtdb.firebaseio.com'});
(async()=>{
  const user=await admin.auth().getUser(uid);
  if((user.email||'').toLowerCase()!==email.toLowerCase())throw new Error('UID 與 Firebase Authentication Email 不相符。');
  await admin.auth().setCustomUserClaims(uid,{...(user.customClaims||{}),role:'admin'});
  await admin.database().ref('staff/'+uid).set({uid,email:user.email,role:'admin',active:true,updatedAt:Date.now(),createdBy:'bootstrap'});
  console.log('已授予管理員權限。請登出再登入，讓 ID token 更新 Custom Claims。');
  process.exit(0);
})().catch(e=>{console.error(e);process.exit(1);});
