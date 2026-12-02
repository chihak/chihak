# Sketch Clinic — YouTube channel setup & upload plan

> **For the user (한국어 요약):** 이 문서를 Aside에게 그대로 넘기면 됩니다. 채널 만들기 → 로고/배너 → 영상 업로드 순서로 진행하고, 영상은 **공개(Public)**로 올립니다.

## Instructions for the browser agent
You are working in the user's own browser, already signed in to their Google account. Do the steps in order. Do not change any other Google/YouTube settings. Publish every video as **Public** (the user decided this on 2026-11-26). Stop and ask the user if Google asks for a password, phone verification, payment, or anything not described here. When done, report the channel URL and the list of uploaded video URLs.

All files are in this folder (`youtube/release/` of the repository branch `claude/vibrant-mayer-8ogz3v`, download/clone it to the computer first).

## Step 1 — Create the channel
1. Go to https://www.youtube.com → profile icon → **Create a channel** (if the account already has a personal channel, create a new channel via Settings → **Add or manage your channel(s)** → **Create a channel**, so it becomes a separate brand channel).
2. Name: **Sketch Clinic**
3. Handle: **@SketchClinic** (if taken, try @SketchClinicMD, then @SketchClinicHealth)
4. Profile picture: `logo-800.png`
5. In YouTube Studio → Customization → Branding: Banner image `banner-2560x1440.png`.
6. Customization → Basic info → Description:

```
Your body, explained in 60 seconds. Short hand-drawn explainers about the everyday medical questions people wonder about — in English, Español, Français and 日本語.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.
```

7. Settings → Channel → Basic info: Country = (user's choice), keywords: `health, medical explained, body, shorts, first aid, sketch clinic`.
8. Settings → Upload defaults: Visibility **Public**, Category **Education**, Audience **No, it's not made for kids**.

## Step 2 — Upload videos (Public)
First open YouTube Studio → Content and note the titles already on the channel. **Skip any video below that is already uploaded** (same or near-identical title) — never upload a duplicate. Upload the rest from **Create → Upload videos**; fill in exactly the title, description and tags, then:
- Audience: **No, it's not made for kids**
- Show more → Language: the video's language (below); Category: Education
- Altered or synthetic content: **No** (hand-drawn animation, no realistic people)
- Visibility: **Public** → Publish

Phase 1 uploads the **English** versions only. The Spanish, French and Japanese versions are ready in the same folders; upload them only if the user says so (they may become separate channels later).

### ep01-stroke — English
- File: `ep01-stroke/ep01-stroke-en.mp4`
- Video language: English
- Subtitles file: `ep01-stroke/ep01-stroke-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `5 Signs of a Stroke You Must Know (BE FAST) #Shorts`
- Description:
```
Every minute counts in a stroke. Learn the BE FAST signs: Balance, Eyes, Face, Arms, Speech, Time.
If you notice them, call emergency services right away, even if the symptoms go away.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#stroke #befast #health #firstaid #shorts
```
- Tags: `stroke, stroke signs, BE FAST, stroke symptoms, brain health, first aid, health tips, medical explained, emergency, sketch clinic`

### ep01-stroke — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep01-stroke/ep01-stroke-es.mp4`
- Video language: Spanish
- Subtitles file: `ep01-stroke/ep01-stroke-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `5 señales de un derrame cerebral que debes conocer #Shorts`
- Description:
```
En un derrame cerebral, cada minuto cuenta. Aprende las 5 señales: equilibrio, ojos, cara, brazos y habla.
Si las notas, llama a emergencias de inmediato, aunque los síntomas desaparezcan.

Solo con fines educativos — no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#derramecerebral #ACV #ictus #salud #shorts
```
- Tags: `derrame cerebral, ACV, ictus, señales de derrame, síntomas de ACV, salud, primeros auxilios, emergencia, salud cerebral, sketch clinic`

### ep01-stroke — French  *(Phase 2 — only if the user asks)*
- File: `ep01-stroke/ep01-stroke-fr.mp4`
- Video language: French
- Subtitles file: `ep01-stroke/ep01-stroke-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `5 signes d'un AVC à connaître absolument #Shorts`
- Description:
```
Lors d'un AVC, chaque minute compte. Retiens les 5 signes : équilibre, yeux, visage, bras et parole.
Si tu les remarques, appelle les secours immédiatement (15 ou 112), même si les symptômes disparaissent.

À but éducatif uniquement — ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#AVC #santé #premierssecours #cerveau #shorts
```
- Tags: `AVC, accident vasculaire cérébral, signes AVC, symptômes AVC, santé, premiers secours, urgence, cerveau, santé explication, sketch clinic`

### ep01-stroke — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep01-stroke/ep01-stroke-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep01-stroke/ep01-stroke-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `知っておきたい脳卒中の5つのサイン #Shorts`
- Description:
```
脳卒中は1分1秒が大切です。バランス・目・顔・腕・言葉の5つのサインを覚えておきましょう。
気づいたら、症状が治まってもすぐに119番へ。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#脳卒中 #健康 #応急処置 #医療 #shorts
```
- Tags: `脳卒中, 脳梗塞, 脳出血, 脳卒中 サイン, 脳卒中 症状, 健康, 応急処置, 119, 医療解説, sketch clinic`

### ep02-heart-attack — English
- File: `ep02-heart-attack/ep02-heart-attack-en.mp4`
- Video language: English
- Subtitles file: `ep02-heart-attack/ep02-heart-attack-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `5 Heart Attack Warning Signs You Shouldn't Ignore #Shorts`
- Description:
```
Not every heart attack looks like the movies — many start slowly.
Chest pressure, pain spreading to the arm or jaw, shortness of breath, cold sweat, nausea.
Call emergency services right away. Don't drive yourself.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#heartattack #hearthealth #firstaid #health #shorts
```
- Tags: `heart attack, heart attack symptoms, heart attack warning signs, chest pain, heart health, heart attack in women, first aid, emergency, cardiology, health education, whiteboard animation`

### ep02-heart-attack — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep02-heart-attack/ep02-heart-attack-es.mp4`
- Video language: Spanish
- Subtitles file: `ep02-heart-attack/ep02-heart-attack-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `5 señales de un infarto que no debes ignorar #Shorts`
- Description:
```
No todos los infartos son como en las películas: muchos empiezan poco a poco.
Presión en el pecho, dolor que se extiende al brazo o la mandíbula, falta de aire, sudor frío, náuseas.
Llama a emergencias de inmediato. No conduzcas tú mismo.
Solo con fines educativos, no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#infarto #saludcardiovascular #primerosauxilios #salud #shorts
```
- Tags: `infarto, síntomas de infarto, señales de infarto, ataque al corazón, dolor de pecho, infarto en mujeres, salud del corazón, primeros auxilios, emergencias, educación en salud`

### ep02-heart-attack — French  *(Phase 2 — only if the user asks)*
- File: `ep02-heart-attack/ep02-heart-attack-fr.mp4`
- Video language: French
- Subtitles file: `ep02-heart-attack/ep02-heart-attack-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `5 signes d'une crise cardiaque à ne pas ignorer #Shorts`
- Description:
```
Une crise cardiaque n'est pas toujours brutale : beaucoup commencent doucement.
Poitrine serrée, douleur qui s'étend au bras ou à la mâchoire, essoufflement, sueurs froides, nausées.
Appelle immédiatement les secours. Ne conduis pas toi-même.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#crisecardiaque #infarctus #santé #premierssecours #shorts
```
- Tags: `crise cardiaque, infarctus, symptômes infarctus, signes crise cardiaque, douleur thoracique, infarctus femme, santé du cœur, premiers secours, urgence, éducation santé`

### ep02-heart-attack — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep02-heart-attack/ep02-heart-attack-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep02-heart-attack/ep02-heart-attack-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `見逃さないで！心筋梗塞の5つのサイン #Shorts`
- Description:
```
心筋梗塞はドラマのように突然とは限りません。
胸の圧迫感、腕やあごへ広がる痛み、息切れ、冷や汗、吐き気。
迷ったらすぐ119番。自分で運転して病院へ行かないで。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#心筋梗塞 #心臓 #健康 #応急処置 #shorts
```
- Tags: `心筋梗塞, 心臓発作, 心筋梗塞 症状, 心筋梗塞 前兆, 胸の痛み, 女性 心筋梗塞, 救急車, 応急処置, 健康, 医療 解説`

### ep03-leg-cramps — English
- File: `ep03-leg-cramps/ep03-leg-cramps-en.mp4`
- Video language: English
- Subtitles file: `ep03-leg-cramps/ep03-leg-cramps-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Do Your Legs Cramp at Night? (+ Quick Fix) #Shorts`
- Description:
```
That rock-hard calf at 3 a.m. is a muscle that tightens and won't relax.
Common triggers: tired muscles, long sitting, dehydration, some medicines, pregnancy, age.
Quick relief: straighten your leg and pull your toes toward you.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#legcramps #nightcramps #musclecramp #health #shorts
```
- Tags: `leg cramps, night leg cramps, calf cramp, charley horse, muscle cramp, leg cramp relief, why do legs cramp, cramp stretch, health, whiteboard animation`

### ep03-leg-cramps — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep03-leg-cramps/ep03-leg-cramps-es.mp4`
- Video language: Spanish
- Subtitles file: `ep03-leg-cramps/ep03-leg-cramps-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué dan calambres en las piernas de noche? #Shorts`
- Description:
```
Esa pantorrilla dura como piedra es un músculo que se contrae y no se relaja.
Causas comunes: músculos cansados, estar mucho sentado, deshidratación, algunos medicamentos, embarazo y edad.
Alivio rápido: estira la pierna y tira de los dedos del pie hacia ti.
Solo con fines educativos, no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#calambres #salud #pantorrilla #musculos #shorts
```
- Tags: `calambres, calambres nocturnos, calambre en la pantorrilla, calambres en las piernas, calambre muscular, cómo quitar un calambre, estiramiento, salud, educación en salud`

### ep03-leg-cramps — French  *(Phase 2 — only if the user asks)*
- File: `ep03-leg-cramps/ep03-leg-cramps-fr.mp4`
- Video language: French
- Subtitles file: `ep03-leg-cramps/ep03-leg-cramps-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi a-t-on des crampes aux jambes la nuit ? #Shorts`
- Description:
```
Ce mollet dur comme de la pierre, c'est un muscle qui se contracte et ne se relâche plus.
Causes fréquentes : muscles fatigués, position assise prolongée, déshydratation, certains médicaments, grossesse, âge.
Pour soulager : tends la jambe et tire tes orteils vers toi.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#crampes #santé #mollet #muscles #shorts
```
- Tags: `crampes, crampes nocturnes, crampe au mollet, crampes jambes, crampe musculaire, soulager une crampe, étirement, santé, éducation santé`

### ep03-leg-cramps — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep03-leg-cramps/ep03-leg-cramps-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep03-leg-cramps/ep03-leg-cramps-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `夜中に足がつるのはなぜ？すぐできる対処法 #Shorts`
- Description:
```
夜中のこむら返りは、筋肉が急に縮んでゆるまない状態。
よくある原因：筋肉の疲れ、長時間の同じ姿勢、水分不足、一部の薬、妊娠、加齢。
対処法：脚を伸ばし、つま先を手前に引いてストレッチ。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#こむら返り #足がつる #健康 #ストレッチ #shorts
```
- Tags: `こむら返り, 足がつる, 夜中 足がつる, ふくらはぎ つる, 筋肉のけいれん, 足がつる 原因, 足がつる 治し方, ストレッチ, 健康, 医療 解説`

### ep04-knuckle-cracking — English
- File: `ep04-knuckle-cracking/ep04-knuckle-cracking-en.mp4`
- Video language: English
- Subtitles file: `ep04-knuckle-cracking/ep04-knuckle-cracking-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `What Really Happens When You Crack Your Knuckles? #Shorts`
- Description:
```
That pop isn't bones grinding — it's a gas bubble forming in the joint fluid.
It takes about 20–30 minutes before the same knuckle can crack again.
Arthritis? Studies haven't found a link.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#knucklecracking #joints #science #health #shorts
```
- Tags: `knuckle cracking, cracking knuckles, why do knuckles crack, does cracking knuckles cause arthritis, joint popping, synovial fluid, gas bubble, joints, health myths, whiteboard animation`

### ep04-knuckle-cracking — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep04-knuckle-cracking/ep04-knuckle-cracking-es.mp4`
- Video language: Spanish
- Subtitles file: `ep04-knuckle-cracking/ep04-knuckle-cracking-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Qué pasa realmente al crujirte los nudillos? #Shorts`
- Description:
```
Ese crac no son huesos rozando: es una burbuja de gas que se forma en el líquido articular.
Hay que esperar unos 20–30 minutos para que el mismo nudillo vuelva a sonar.
¿Artritis? Los estudios no han encontrado relación.
Solo con fines educativos, no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#nudillos #articulaciones #ciencia #salud #shorts
```
- Tags: `crujir los nudillos, tronar los dedos, por qué suenan los nudillos, artritis, articulaciones, líquido sinovial, burbuja de gas, mitos de salud, salud, ciencia`

### ep04-knuckle-cracking — French  *(Phase 2 — only if the user asks)*
- File: `ep04-knuckle-cracking/ep04-knuckle-cracking-fr.mp4`
- Video language: French
- Subtitles file: `ep04-knuckle-cracking/ep04-knuckle-cracking-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Que se passe-t-il quand on fait craquer ses doigts ? #Shorts`
- Description:
```
Ce crac, ce ne sont pas les os : c'est une bulle de gaz qui se forme dans le liquide articulaire.
Il faut environ 20 à 30 minutes avant de pouvoir refaire craquer la même articulation.
L'arthrose ? Les études n'ont pas trouvé de lien.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#craquerlesdoigts #articulations #science #santé #shorts
```
- Tags: `craquer ses doigts, faire craquer ses doigts, pourquoi les doigts craquent, arthrose, articulations, liquide synovial, bulle de gaz, idées reçues santé, santé, science`

### ep04-knuckle-cracking — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep04-knuckle-cracking/ep04-knuckle-cracking-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep04-knuckle-cracking/ep04-knuckle-cracking-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `指をポキッと鳴らすと何が起きている？ #Shorts`
- Description:
```
あの音は骨がこすれる音ではなく、関節液の中で気泡ができる音。
同じ関節がまた鳴るまで約20〜30分かかります。
関節炎の原因？これまでの研究では関連は見つかっていません。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#指鳴らし #関節 #雑学 #健康 #shorts
```
- Tags: `指 鳴らす, 指をポキポキ, 指 鳴らす 理由, 関節 音, 関節炎, 関節液, 気泡, 健康 雑学, 医療 解説, 健康`

### ep05-hiccups — English
- File: `ep05-hiccups/ep05-hiccups-en.mp4`
- Video language: English
- Subtitles file: `ep05-hiccups/ep05-hiccups-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Do We Get Hiccups? The “Hic” Explained #Shorts`
- Description:
```
That “hic” is your vocal cords snapping shut after your diaphragm spasms.
Common triggers: eating fast, big meals, fizzy drinks, excitement.
See a doctor if hiccups last more than 48 hours.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.
#hiccups #health #body #Shorts
```
- Tags: `hiccups, why do we hiccup, diaphragm, vocal cords, how to stop hiccups, hiccup causes, health facts, human body, sketch clinic, medical explainer`

### ep05-hiccups — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep05-hiccups/ep05-hiccups-es.mp4`
- Video language: Spanish
- Subtitles file: `ep05-hiccups/ep05-hiccups-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué nos da hipo? El “hip”, explicado #Shorts`
- Description:
```
El “hip” es el sonido de tus cuerdas vocales cerrándose tras un espasmo del diafragma.
Causas comunes: comer rápido, comidas abundantes, bebidas con gas, emociones fuertes.
Consulta al médico si dura más de 48 horas.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.
#hipo #salud #cuerpohumano #Shorts
```
- Tags: `hipo, por qué nos da hipo, diafragma, cuerdas vocales, cómo quitar el hipo, causas del hipo, salud, cuerpo humano, datos curiosos, sketch clinic`

### ep05-hiccups — French  *(Phase 2 — only if the user asks)*
- File: `ep05-hiccups/ep05-hiccups-fr.mp4`
- Video language: French
- Subtitles file: `ep05-hiccups/ep05-hiccups-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi a-t-on le hoquet ? Le « hic » expliqué #Shorts`
- Description:
```
Le « hic », ce sont tes cordes vocales qui se ferment après un spasme du diaphragme.
Déclencheurs fréquents : manger vite, gros repas, boissons gazeuses, émotions.
Consulte un médecin si le hoquet dure plus de 48 heures.
À but éducatif uniquement — pas un avis médical. En cas de symptômes, consulte un professionnel de santé.
#hoquet #santé #corpshumain #Shorts
```
- Tags: `hoquet, pourquoi a-t-on le hoquet, diaphragme, cordes vocales, arrêter le hoquet, causes du hoquet, santé, corps humain, le savais-tu, sketch clinic`

### ep05-hiccups — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep05-hiccups/ep05-hiccups-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep05-hiccups/ep05-hiccups-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `しゃっくりはなぜ起こる？「ヒック」の正体 #Shorts`
- Description:
```
「ヒック」は、横隔膜のけいれん直後に声帯が閉じる音。
早食い・食べすぎ・炭酸飲料・興奮などがきっかけに。
48時間以上続くときは受診を。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関にご相談ください。
#しゃっくり #健康 #雑学 #Shorts
```
- Tags: `しゃっくり, しゃっくり 原因, しゃっくり 止め方, 横隔膜, 声帯, 健康, 雑学, 体の仕組み, 医学解説, スケッチクリニック`

### ep06-eye-twitch — English
- File: `ep06-eye-twitch/ep06-eye-twitch-en.mp4`
- Video language: English
- Subtitles file: `ep06-eye-twitch/ep06-eye-twitch-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Does Your Eyelid Twitch? (It Has a Name) #Shorts`
- Description:
```
That eyelid flicker is called myokymia: tiny involuntary contractions of the eyelid muscle.
Common triggers: stress, lack of sleep, caffeine, screens and dry eyes. Usually harmless.
See a doctor if it lasts weeks, the eyelid fully closes, or other parts of the face twitch.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.
#eyetwitch #health #eyes #Shorts
```
- Tags: `eye twitch, eyelid twitching, myokymia, why does my eye twitch, stress, caffeine, eye strain, dry eyes, health facts, sketch clinic`

### ep06-eye-twitch — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep06-eye-twitch/ep06-eye-twitch-es.mp4`
- Video language: Spanish
- Subtitles file: `ep06-eye-twitch/ep06-eye-twitch-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué te tiembla el párpado? Esto es lo que pasa #Shorts`
- Description:
```
Ese temblor se llama mioquimia: pequeñas contracciones involuntarias del músculo del párpado.
Causas comunes: estrés, dormir poco, cafeína, pantallas y ojos secos. Suele ser inofensivo.
Consulta si dura semanas, el párpado se cierra del todo o tiembla otra parte de la cara.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.
#párpado #salud #ojos #Shorts
```
- Tags: `tic en el ojo, párpado que tiembla, mioquimia, por qué tiembla el ojo, estrés, cafeína, fatiga visual, ojo seco, salud, sketch clinic`

### ep06-eye-twitch — French  *(Phase 2 — only if the user asks)*
- File: `ep06-eye-twitch/ep06-eye-twitch-fr.mp4`
- Video language: French
- Subtitles file: `ep06-eye-twitch/ep06-eye-twitch-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi ta paupière saute toute seule ? #Shorts`
- Description:
```
Ça s’appelle la myokymie : de petites contractions involontaires du muscle de la paupière.
Déclencheurs fréquents : stress, manque de sommeil, caféine, écrans, yeux secs. Généralement bénin.
Consulte si ça dure des semaines, si la paupière se ferme ou si le visage tressaute.
À but éducatif uniquement — pas un avis médical. En cas de symptômes, consulte un professionnel de santé.
#paupière #santé #yeux #Shorts
```
- Tags: `paupière qui saute, tic de la paupière, myokymie, oeil qui tremble, stress, caféine, fatigue visuelle, yeux secs, santé, sketch clinic`

### ep06-eye-twitch — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep06-eye-twitch/ep06-eye-twitch-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep06-eye-twitch/ep06-eye-twitch-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `まぶたがピクピクするのはなぜ？原因4つ #Shorts`
- Description:
```
まぶたのピクピクは「眼瞼ミオキミア」。まぶたの筋肉の小さなけいれんです。
主なきっかけ：ストレス、睡眠不足、カフェイン、画面による目の疲れ・ドライアイ。
何週間も続く、まぶたが閉じきる、顔の他の部分も動くときは受診を。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関にご相談ください。
#まぶた #健康 #目の疲れ #Shorts
```
- Tags: `まぶた ピクピク, まぶたの痙攣, 眼瞼ミオキミア, 目の疲れ, ストレス, 睡眠不足, カフェイン, ドライアイ, 健康, スケッチクリニック`

### ep07-brain-freeze — English
- File: `ep07-brain-freeze/ep07-brain-freeze-en.mp4`
- Video language: English
- Subtitles file: `ep07-brain-freeze/ep07-brain-freeze-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Brain Freeze Has a Real Medical Name #Shorts`
- Description:
```
Brain freeze = sphenopalatine ganglioneuralgia.
Cold on the roof of your mouth makes vessels narrow then widen, and your brain feels the pain in your forehead.
Fix: press your tongue to your palate or sip lukewarm water. Prevent it: eat cold things slowly.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.
#brainfreeze #icecream #health #Shorts
```
- Tags: `brain freeze, ice cream headache, sphenopalatine ganglioneuralgia, why does brain freeze happen, referred pain, cold headache, how to stop brain freeze, health facts, human body, sketch clinic`

### ep07-brain-freeze — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep07-brain-freeze/ep07-brain-freeze-es.mp4`
- Video language: Spanish
- Subtitles file: `ep07-brain-freeze/ep07-brain-freeze-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué duele la cabeza con el helado? #Shorts`
- Description:
```
El “cerebro congelado” se llama ganglioneuralgia esfenopalatina.
El frío en el paladar estrecha y luego dilata los vasos, y el cerebro siente el dolor en la frente.
Alivio: lengua contra el paladar o agua tibia. Prevención: come lo frío despacio.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.
#cerebrocongelado #helado #salud #Shorts
```
- Tags: `cerebro congelado, dolor de cabeza por helado, ganglioneuralgia esfenopalatina, dolor referido, dolor de cabeza por frío, helado, salud, cuerpo humano, datos curiosos, sketch clinic`

### ep07-brain-freeze — French  *(Phase 2 — only if the user asks)*
- File: `ep07-brain-freeze/ep07-brain-freeze-fr.mp4`
- Video language: French
- Subtitles file: `ep07-brain-freeze/ep07-brain-freeze-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi la glace fait mal à la tête ? #Shorts`
- Description:
```
Ce mal de tête a un nom : la ganglioneuralgie sphénopalatine.
Le froid sur le palais resserre puis dilate les vaisseaux, et le cerveau ressent la douleur au front.
Astuce : langue contre le palais ou eau tiède. Pour l’éviter : mange le froid lentement.
À but éducatif uniquement — pas un avis médical. En cas de symptômes, consulte un professionnel de santé.
#glace #santé #corpshumain #Shorts
```
- Tags: `mal de tête glace, brain freeze, ganglioneuralgie sphénopalatine, douleur projetée, céphalée du froid, glace, santé, corps humain, le savais-tu, sketch clinic`

### ep07-brain-freeze — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep07-brain-freeze/ep07-brain-freeze-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep07-brain-freeze/ep07-brain-freeze-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `アイスクリーム頭痛の正体とは？キーンの仕組み #Shorts`
- Description:
```
アイスクリーム頭痛の医学名は「蝶口蓋神経節神経痛」。
冷たさで上あごの血管が縮んで広がり、脳がおでこの痛みと勘違いする「関連痛」です。
対処：舌を上あごに当てる・ぬるま湯。予防：冷たいものはゆっくりと。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関にご相談ください。
#アイスクリーム頭痛 #健康 #雑学 #Shorts
```
- Tags: `アイスクリーム頭痛, キーン, かき氷 頭痛, 蝶口蓋神経節神経痛, 関連痛, 頭痛, 健康, 雑学, 体の仕組み, スケッチクリニック`

### ep08-head-rush — English
- File: `ep08-head-rush/ep08-head-rush-en.mp4`
- Video language: English
- Subtitles file: `ep08-head-rush/ep08-head-rush-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Do You Get Dizzy When You Stand Up Fast? #Shorts`
- Description:
```
Ever stood up and the room spun or your vision went dark?
That “head rush” is a brief drop in blood pressure as gravity pulls blood to your legs.
Usually harmless — here’s why it happens and how to avoid it.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #HeadRush #Dizziness #HealthTips #SketchClinic
```
- Tags: `head rush, dizzy when standing up, orthostatic hypotension, lightheaded, blood pressure, dizziness, vision goes black, health explained, body facts, sketch clinic`

### ep08-head-rush — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep08-head-rush/ep08-head-rush-es.mp4`
- Video language: Spanish
- Subtitles file: `ep08-head-rush/ep08-head-rush-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué te mareas al levantarte rápido? #Shorts`
- Description:
```
¿Te levantas y todo da vueltas o se pone negro?
Es una bajada breve de la presión: la gravedad lleva sangre a las piernas.
Casi siempre es inofensivo. Aquí te explicamos por qué pasa y cómo evitarlo.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #Mareo #Salud #PresiónArterial #SketchClinic
```
- Tags: `mareo al levantarse, hipotensión ortostática, presión arterial baja, vista nublada, mareos, salud, cuerpo humano, consejos de salud, sketch clinic`

### ep08-head-rush — French  *(Phase 2 — only if the user asks)*
- File: `ep08-head-rush/ep08-head-rush-fr.mp4`
- Video language: French
- Subtitles file: `ep08-head-rush/ep08-head-rush-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi la tête tourne quand on se lève vite ? #Shorts`
- Description:
```
Tu te lèves et tout tourne, ou ta vue devient noire ?
C'est une baisse brève de la tension : la gravité attire le sang vers les jambes.
Le plus souvent sans danger — voici pourquoi et comment l'éviter.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #Vertige #Santé #TensionArtérielle #SketchClinic
```
- Tags: `tête qui tourne, vertige en se levant, hypotension orthostatique, tension artérielle, voile noir, étourdissement, santé, corps humain, sketch clinic`

### ep08-head-rush — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep08-head-rush/ep08-head-rush-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep08-head-rush/ep08-head-rush-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `急に立つとクラッとするのはなぜ？立ちくらみの正体 #Shorts`
- Description:
```
立ち上がった瞬間、目の前が暗くなったことはありませんか？
重力で血液が脚に下がり、血圧が一瞬下がるのが原因です。
しくみと、防ぐコツをイラストで解説。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #立ちくらみ #めまい #健康 #SketchClinic
```
- Tags: `立ちくらみ, めまい, 起立性低血圧, 血圧, 目の前が暗くなる, 脱水, 健康, 体のしくみ, 医学解説, sketch clinic`

### ep09-nosebleed — English
- File: `ep09-nosebleed/ep09-nosebleed-en.mp4`
- Video language: English
- Subtitles file: `ep09-nosebleed/ep09-nosebleed-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Nosebleed? Do THIS, Not That (Don’t Tilt Back!) #Shorts`
- Description:
```
Head back or head forward? Many people get this wrong.
Lean forward, pinch the soft part of your nose for 10–15 minutes, and breathe through your mouth.
Know when a nosebleed needs urgent care.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #Nosebleed #FirstAid #HealthTips #SketchClinic
```
- Tags: `nosebleed, how to stop a nosebleed, first aid, epistaxis, nose bleeding, lean forward, pinch nose, health tips, first aid tips, sketch clinic`

### ep09-nosebleed — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep09-nosebleed/ep09-nosebleed-es.mp4`
- Video language: Spanish
- Subtitles file: `ep09-nosebleed/ep09-nosebleed-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Sangrado de nariz? Haz ESTO, no aquello #Shorts`
- Description:
```
¿Cabeza atrás o adelante? Muchos se equivocan.
Inclínate hacia adelante, aprieta la parte blanda de la nariz 10–15 minutos y respira por la boca.
Y cuándo hay que buscar atención urgente.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #PrimerosAuxilios #SangradoNasal #Salud #SketchClinic
```
- Tags: `sangrado nasal, sangrado de nariz, cómo parar un sangrado de nariz, epistaxis, primeros auxilios, salud, consejos de salud, sketch clinic`

### ep09-nosebleed — French  *(Phase 2 — only if the user asks)*
- File: `ep09-nosebleed/ep09-nosebleed-fr.mp4`
- Video language: French
- Subtitles file: `ep09-nosebleed/ep09-nosebleed-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Saignement de nez : fais ÇA, pas ça ! #Shorts`
- Description:
```
Tête en arrière ou en avant ? Beaucoup se trompent.
Penche-toi en avant, pince la partie molle du nez 10 à 15 minutes et respire par la bouche.
Et quand il faut aller aux urgences.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #PremiersSecours #SaignementDeNez #Santé #SketchClinic
```
- Tags: `saignement de nez, arrêter un saignement de nez, épistaxis, premiers secours, nez qui saigne, santé, conseils santé, sketch clinic`

### ep09-nosebleed — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep09-nosebleed/ep09-nosebleed-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep09-nosebleed/ep09-nosebleed-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `鼻血は上を向かないで！正しい止め方 #Shorts`
- Description:
```
鼻血のとき、上を向いていませんか？
座って前かがみ、小鼻を10〜15分しっかりつまむ、息は口で。
すぐ受診すべきサインも紹介します。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #鼻血 #応急処置 #健康 #SketchClinic
```
- Tags: `鼻血, 鼻血 止め方, 応急処置, 鼻出血, 上を向かない, 小鼻, 健康, 家庭の医学, sketch clinic`

### ep10-foot-asleep — English
- File: `ep10-foot-asleep/ep10-foot-asleep-en.mp4`
- Video language: English
- Subtitles file: `ep10-foot-asleep/ep10-foot-asleep-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Does Your Foot “Fall Asleep”? #Shorts`
- Description:
```
That numb, then pins-and-needles feeling has a simple cause.
Pressure on a nerve disrupts its signals — then it “wakes up” when you move.
Usually harmless, but here’s when to see a doctor.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #PinsAndNeedles #BodyFacts #HealthTips #SketchClinic
```
- Tags: `foot falls asleep, pins and needles, numb foot, paresthesia, nerve pressure, crossed legs, tingling, body facts, health explained, sketch clinic`

### ep10-foot-asleep — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep10-foot-asleep/ep10-foot-asleep-es.mp4`
- Video language: Spanish
- Subtitles file: `ep10-foot-asleep/ep10-foot-asleep-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué se te “duerme” el pie? #Shorts`
- Description:
```
Esa sensación de adormecimiento y hormigueo tiene una causa sencilla.
La presión sobre un nervio altera sus señales, y al moverte “despierta”.
Suele ser inofensivo, pero te contamos cuándo consultar.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #Hormigueo #CuerpoHumano #Salud #SketchClinic
```
- Tags: `pie dormido, hormigueo, adormecimiento, parestesia, nervio, piernas cruzadas, cuerpo humano, salud, sketch clinic`

### ep10-foot-asleep — French  *(Phase 2 — only if the user asks)*
- File: `ep10-foot-asleep/ep10-foot-asleep-fr.mp4`
- Video language: French
- Subtitles file: `ep10-foot-asleep/ep10-foot-asleep-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi le pied « s'endort » ? #Shorts`
- Description:
```
Engourdi, puis des fourmis : la cause est simple.
La pression sur un nerf perturbe ses signaux, puis il « se réveille » quand tu bouges.
En général sans danger, mais voici quand consulter.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #Fourmillements #CorpsHumain #Santé #SketchClinic
```
- Tags: `pied engourdi, fourmis dans les pieds, fourmillements, paresthésie, nerf comprimé, jambes croisées, corps humain, santé, sketch clinic`

### ep10-foot-asleep — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep10-foot-asleep/ep10-foot-asleep-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep10-foot-asleep/ep10-foot-asleep-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `足がしびれるのはなぜ？ジンジンの正体 #Shorts`
- Description:
```
正座や足を組んだあとの、あのジンジン。
神経が圧迫されて信号が乱れ、圧迫がとれると「目を覚ます」ために起こります。
ふつうは心配なし。受診の目安も紹介。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #足のしびれ #体のしくみ #健康 #SketchClinic
```
- Tags: `足のしびれ, しびれ, ジンジン, 正座, 足を組む, 神経, 感覚異常, 体のしくみ, 健康, sketch clinic`

### ep11-stomach-growl — English
- File: `ep11-stomach-growl/ep11-stomach-growl-en.mp4`
- Video language: English
- Subtitles file: `ep11-stomach-growl/ep11-stomach-growl-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Does Your Stomach Growl? (It’s Not Just Hunger) #Shorts`
- Description:
```
That rumble has a name: borborygmi.
Your gut squeezes food, gas and liquid along in waves (peristalsis) — and when it's empty, the sound echoes louder.
When growling comes with pain or other symptoms, see a doctor.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #StomachGrowl #Digestion #HealthTips #SketchClinic
```
- Tags: `stomach growling, why does my stomach growl, borborygmi, stomach noises, digestion, peristalsis, hunger, gut health, health tips, sketch clinic`

### ep11-stomach-growl — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep11-stomach-growl/ep11-stomach-growl-es.mp4`
- Video language: Spanish
- Subtitles file: `ep11-stomach-growl/ep11-stomach-growl-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué ruge tu estómago? No es solo hambre #Shorts`
- Description:
```
Ese rugido tiene nombre: borborigmos.
El intestino empuja comida, gas y líquido con ondas (peristalsis), y cuando está vacío, suena más fuerte.
Si el ruido viene con dolor u otros síntomas, consulta al médico.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #Estómago #Digestión #Salud #SketchClinic
```
- Tags: `estómago que ruge, ruidos de estómago, borborigmos, digestión, peristalsis, hambre, salud intestinal, salud, sketch clinic`

### ep11-stomach-growl — French  *(Phase 2 — only if the user asks)*
- File: `ep11-stomach-growl/ep11-stomach-growl-fr.mp4`
- Video language: French
- Subtitles file: `ep11-stomach-growl/ep11-stomach-growl-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi ton ventre gargouille ? Pas seulement la faim #Shorts`
- Description:
```
Ce grondement a un nom : les borborygmes.
L'intestin fait avancer aliments, gaz et liquide par vagues (péristaltisme) — et vide, il résonne plus fort.
Si les bruits s'accompagnent de douleur ou d'autres symptômes, consulte un médecin.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #Ventre #Digestion #Santé #SketchClinic
```
- Tags: `ventre qui gargouille, gargouillements, borborygmes, digestion, péristaltisme, faim, santé intestinale, santé, sketch clinic`

### ep11-stomach-growl — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep11-stomach-growl/ep11-stomach-growl-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep11-stomach-growl/ep11-stomach-growl-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `お腹がグーっと鳴るのはなぜ？空腹だけじゃない #Shorts`
- Description:
```
お腹の「グー」は腹鳴（ふくめい）と呼ばれます。
腸はぜん動運動で食べ物・ガス・水分を送り出していて、空っぽのときほど音が響きます。
痛みなどの症状をともなう場合は受診しましょう。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #お腹が鳴る #腸 #健康 #SketchClinic
```
- Tags: `お腹が鳴る, 腹鳴, お腹の音, 腸, ぜん動運動, 空腹, 消化, 健康, sketch clinic`

### ep12-sneeze — English
- File: `ep12-sneeze/ep12-sneeze-en.mp4`
- Video language: English
- Subtitles file: `ep12-sneeze/ep12-sneeze-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Do We Sneeze? (And the Right Way to Do It) #Shorts`
- Description:
```
A sneeze is your nose's alarm and cleaning system: an irritant triggers nerves, your brainstem fires, and air bursts out.
Those droplets carry germs — so sneeze into a tissue or your elbow, bin the tissue and wash your hands.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #Sneeze #CoughEtiquette #HealthTips #SketchClinic
```
- Tags: `sneeze, why do we sneeze, sneezing, sneeze into elbow, cough etiquette, germs, allergy, hand washing, health tips, sketch clinic`

### ep12-sneeze — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep12-sneeze/ep12-sneeze-es.mp4`
- Video language: Spanish
- Subtitles file: `ep12-sneeze/ep12-sneeze-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué estornudamos? Y cómo hacerlo bien #Shorts`
- Description:
```
El estornudo es la alarma y limpieza de tu nariz: algo irrita los nervios, el tronco cerebral reacciona y el aire sale disparado.
Las gotitas llevan gérmenes: estornuda en un pañuelo o en el codo, tira el pañuelo y lávate las manos.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #Estornudo #Higiene #Salud #SketchClinic
```
- Tags: `estornudo, por qué estornudamos, estornudar en el codo, gérmenes, alergia, lavado de manos, salud, sketch clinic`

### ep12-sneeze — French  *(Phase 2 — only if the user asks)*
- File: `ep12-sneeze/ep12-sneeze-fr.mp4`
- Video language: French
- Subtitles file: `ep12-sneeze/ep12-sneeze-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi on éternue ? Et comment bien le faire #Shorts`
- Description:
```
L'éternuement, c'est l'alarme et le nettoyage du nez : un irritant stimule les nerfs, le tronc cérébral réagit et l'air jaillit.
Les gouttelettes portent des microbes : éternue dans un mouchoir ou ton coude, jette le mouchoir et lave-toi les mains.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #Éternuement #GestesBarrières #Santé #SketchClinic
```
- Tags: `éternuement, pourquoi on éternue, éternuer dans son coude, microbes, allergie, lavage des mains, santé, sketch clinic`

### ep12-sneeze — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep12-sneeze/ep12-sneeze-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep12-sneeze/ep12-sneeze-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `くしゃみはなぜ出る？正しいくしゃみのしかた #Shorts`
- Description:
```
くしゃみは鼻の警報＆おそうじ。異物が神経を刺激し、脳幹のくしゃみ中枢が反応して空気を一気に吹き出します。
しぶきはウイルスを運ぶので、ティッシュかひじの内側でおおい、ティッシュは捨てて手を洗いましょう。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #くしゃみ #咳エチケット #健康 #SketchClinic
```
- Tags: `くしゃみ, くしゃみ なぜ, 咳エチケット, ひじでくしゃみ, 花粉, 手洗い, かぜ予防, 健康, sketch clinic`

### ep13-frostbite — English
- File: `ep13-frostbite/ep13-frostbite-en.mp4`
- Video language: English
- Subtitles file: `ep13-frostbite/ep13-frostbite-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Frostbite vs Frostnip: How to Rewarm Safely (Don’t Rub!) #Shorts`
- Description:
```
Frostnip vs frostbite, and how to rewarm safely.
Get warm, remove wet clothes and rings, and rewarm in warm (not hot) water or with body heat. Don't rub, and no direct heat like fires or heaters. Don't rewarm if it could freeze again.
Frostbite needs medical care.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #Frostbite #FirstAid #WinterSafety #SketchClinic
```
- Tags: `frostbite, frostnip, frostbite first aid, how to treat frostbite, cold injury, winter safety, rewarming, first aid, health tips, sketch clinic`

### ep13-frostbite — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep13-frostbite/ep13-frostbite-es.mp4`
- Video language: Spanish
- Subtitles file: `ep13-frostbite/ep13-frostbite-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `Congelación: cómo recalentar sin peligro (¡no frotes!) #Shorts`
- Description:
```
Congelación leve vs congelación, y cómo recalentar sin peligro.
Busca calor, quítate ropa mojada y anillos, y recalienta en agua tibia (no caliente) o con calor corporal. No frotes ni uses calor directo. No recalientes si se puede volver a congelar.
La congelación necesita atención médica.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #Congelación #PrimerosAuxilios #Invierno #SketchClinic
```
- Tags: `congelación, congelación leve, primeros auxilios, lesiones por frío, invierno, recalentar, salud, sketch clinic`

### ep13-frostbite — French  *(Phase 2 — only if the user asks)*
- File: `ep13-frostbite/ep13-frostbite-fr.mp4`
- Video language: French
- Subtitles file: `ep13-frostbite/ep13-frostbite-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Gelure : comment réchauffer sans danger (ne frotte pas !) #Shorts`
- Description:
```
Engelure légère ou gelure, et comment réchauffer sans danger.
Va au chaud, retire vêtements mouillés et bagues, réchauffe dans l'eau tiède (pas chaude) ou avec la chaleur du corps. Ne frotte pas, pas de chaleur directe. Ne réchauffe pas s'il y a risque de regel.
Une gelure nécessite des soins médicaux.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #Gelure #PremiersSecours #Hiver #SketchClinic
```
- Tags: `gelure, engelure, premiers secours gelure, froid, hiver, réchauffer, santé, sketch clinic`

### ep13-frostbite — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep13-frostbite/ep13-frostbite-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep13-frostbite/ep13-frostbite-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `凍傷の正しい温め方｜こすらない・直接温めない #Shorts`
- Description:
```
軽い凍傷と凍傷のちがい、そして安全な温め方。
暖かい場所へ移り、ぬれた服や指輪を外し、ぬるま湯（熱すぎない）か体温で温めます。こすらない・たき火やヒーターで直接温めない。再び凍るおそれがあるなら温めないでください。
凍傷は医療機関での治療が必要です。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #凍傷 #応急処置 #冬 #SketchClinic
```
- Tags: `凍傷, 凍傷 応急処置, しもやけ, 寒さ, 冬, 応急処置, 健康, sketch clinic`

### ep14-mouth-ulcer — English
- File: `ep14-mouth-ulcer/ep14-mouth-ulcer-en.mp4`
- Video language: English
- Subtitles file: `ep14-mouth-ulcer/ep14-mouth-ulcer-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Mouth Ulcer (Canker Sore)? What Helps + When to See a Doctor #Shorts`
- Description:
```
Canker sores are small, painful, non-contagious mouth ulcers. Triggers include biting your cheek, sharp teeth or braces, stress, tiredness and some foods.
Most heal on their own in 1–2 weeks. A soft toothbrush, avoiding spicy/acidic foods and a pharmacy gel or mouthwash can help.
See a doctor or dentist if one lasts over 2 weeks, keeps coming back, is very large, or you feel unwell.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #MouthUlcer #CankerSore #HealthTips #SketchClinic
```
- Tags: `mouth ulcer, canker sore, aphthous ulcer, mouth sore, mouth ulcer treatment, oral health, when to see a doctor, health tips, sketch clinic`

### ep14-mouth-ulcer — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep14-mouth-ulcer/ep14-mouth-ulcer-es.mp4`
- Video language: Spanish
- Subtitles file: `ep14-mouth-ulcer/ep14-mouth-ulcer-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Aftas en la boca? Qué ayuda y cuándo ir al médico #Shorts`
- Description:
```
Las aftas son llagas pequeñas, dolorosas y no contagiosas. Pueden aparecer por morderte la mejilla, dientes afilados o brackets, estrés, cansancio o algunos alimentos.
La mayoría se curan solas en 1–2 semanas. Ayuda un cepillo suave, evitar comidas picantes/ácidas y un gel o enjuague de farmacia.
Consulta si dura más de 2 semanas, vuelve a menudo, es muy grande o te sientes mal.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #Aftas #SaludBucal #Salud #SketchClinic
```
- Tags: `afta, aftas bucales, llaga en la boca, úlcera bucal, salud bucal, salud, sketch clinic`

### ep14-mouth-ulcer — French  *(Phase 2 — only if the user asks)*
- File: `ep14-mouth-ulcer/ep14-mouth-ulcer-fr.mp4`
- Video language: French
- Subtitles file: `ep14-mouth-ulcer/ep14-mouth-ulcer-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Aphte : ce qui soulage et quand consulter #Shorts`
- Description:
```
L'aphte est une petite plaie douloureuse et non contagieuse. En cause : morsure de la joue, dent coupante ou appareil, stress, fatigue, certains aliments.
La plupart guérissent seuls en 1 à 2 semaines. Brosse souple, éviter épicé/acide, et un gel ou bain de bouche en pharmacie peuvent aider.
Consulte s'il dure plus de 2 semaines, revient souvent, est très gros ou si tu te sens mal.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #Aphte #SantéBuccale #Santé #SketchClinic
```
- Tags: `aphte, aphtes, plaie dans la bouche, ulcère buccal, santé buccale, santé, sketch clinic`

### ep14-mouth-ulcer — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep14-mouth-ulcer/ep14-mouth-ulcer-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep14-mouth-ulcer/ep14-mouth-ulcer-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `口内炎の原因とケア｜受診の目安は2週間 #Shorts`
- Description:
```
口内炎（アフタ）は小さく痛む、うつらない口の中の潰瘍です。頬をかむ、とがった歯や矯正器具、ストレス、疲れ、食べ物などが引き金に。
多くは1〜2週間で自然に治ります。やわらかい歯ブラシ、刺激物を控える、薬局の塗り薬やうがい薬が役立ちます。
2週間以上治らない・くり返す・とても大きい・体調が悪いときは受診を。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #口内炎 #口腔ケア #健康 #SketchClinic
```
- Tags: `口内炎, アフタ, 口内炎 治し方, 口の中 痛い, 口腔ケア, 健康, sketch clinic`

### ep15-bee-sting — English
- File: `ep15-bee-sting/ep15-bee-sting-en.mp4`
- Video language: English
- Subtitles file: `ep15-bee-sting/ep15-bee-sting-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Bee Sting First Aid: What to Do + Allergy Warning Signs #Shorts`
- Description:
```
Scrape the stinger out quickly, wash with soap and water, and use a cold compress. Don't scratch.
Call emergency services right away for trouble breathing, swelling of the face, lips or throat, dizziness or fainting — signs of anaphylaxis. Use an adrenaline auto-injector if the person has one.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #BeeSting #FirstAid #Anaphylaxis #SketchClinic
```
- Tags: `bee sting, bee sting first aid, remove stinger, anaphylaxis, allergic reaction, epipen, insect sting, first aid, health tips, sketch clinic`

### ep15-bee-sting — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep15-bee-sting/ep15-bee-sting-es.mp4`
- Video language: Spanish
- Subtitles file: `ep15-bee-sting/ep15-bee-sting-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `Picadura de abeja: qué hacer y señales de alergia grave #Shorts`
- Description:
```
Saca el aguijón rápido raspándolo, lava con agua y jabón y aplica frío. No te rasques.
Llama a emergencias de inmediato si hay dificultad para respirar, hinchazón de cara, labios o garganta, mareo o desmayo (anafilaxia). Usa el autoinyector de adrenalina si la persona tiene uno.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #PicaduraDeAbeja #PrimerosAuxilios #Anafilaxia #SketchClinic
```
- Tags: `picadura de abeja, primeros auxilios, aguijón, anafilaxia, reacción alérgica, autoinyector, salud, sketch clinic`

### ep15-bee-sting — French  *(Phase 2 — only if the user asks)*
- File: `ep15-bee-sting/ep15-bee-sting-fr.mp4`
- Video language: French
- Subtitles file: `ep15-bee-sting/ep15-bee-sting-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Piqûre d’abeille : les bons gestes et les signes d’allergie grave #Shorts`
- Description:
```
Retire vite le dard en grattant, lave à l'eau et au savon, applique du froid. Ne gratte pas.
Appelle immédiatement les secours en cas de difficulté à respirer, gonflement du visage, des lèvres ou de la gorge, malaise ou évanouissement (anaphylaxie). Utilise le stylo d'adrénaline si la personne en a un.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #PiqûreAbeille #PremiersSecours #Anaphylaxie #SketchClinic
```
- Tags: `piqûre d'abeille, premiers secours, dard, anaphylaxie, réaction allergique, stylo d'adrénaline, santé, sketch clinic`

### ep15-bee-sting — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep15-bee-sting/ep15-bee-sting-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep15-bee-sting/ep15-bee-sting-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `ハチに刺されたときの応急処置とアナフィラキシーのサイン #Shorts`
- Description:
```
針はすぐにこすり出し、石けんと水で洗って冷やします。かかないこと。
息苦しさ、顔・くちびる・のどの腫れ、めまいや意識が遠のく場合はアナフィラキシーの可能性。すぐに119番を。アドレナリン自己注射薬があれば使います。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #ハチ刺され #応急処置 #アナフィラキシー #SketchClinic
```
- Tags: `ハチ刺され, 蜂に刺された, 応急処置, アナフィラキシー, エピペン, アレルギー, 健康, sketch clinic`

### ep16-choking — English
- File: `ep16-choking/ep16-choking-en.mp4`
- Video language: English
- Subtitles file: `ep16-choking/ep16-choking-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Choking Adult? 5 Back Blows + 5 Abdominal Thrusts (Heimlich) #Shorts`
- Description:
```
If an adult is choking but can cough, encourage coughing. If they can't cough, speak or breathe: call emergency services, give up to 5 back blows, then up to 5 abdominal thrusts, and keep alternating.
If they become unresponsive, start CPR. Anyone who received abdominal thrusts should see a doctor afterwards.
For babies, children and pregnant people the technique is different — take a certified first-aid course.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #Choking #Heimlich #FirstAid #SketchClinic
```
- Tags: `choking, choking first aid, heimlich maneuver, abdominal thrusts, back blows, what to do if someone is choking, CPR, first aid, emergency, sketch clinic`

### ep16-choking — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep16-choking/ep16-choking-es.mp4`
- Video language: Spanish
- Subtitles file: `ep16-choking/ep16-choking-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Un adulto se atraganta? 5 golpes + 5 compresiones (Heimlich) #Shorts`
- Description:
```
Si un adulto se atraganta pero puede toser, anímale a toser. Si no puede toser, hablar ni respirar: llama a emergencias, da hasta 5 golpes en la espalda y luego hasta 5 compresiones abdominales, y alterna.
Si deja de responder, empieza la RCP. Quien recibió compresiones abdominales debe ver a un médico después.
En bebés, niños y embarazadas la técnica es distinta: haz un curso de primeros auxilios.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #Atragantamiento #Heimlich #PrimerosAuxilios #SketchClinic
```
- Tags: `atragantamiento, maniobra de Heimlich, compresiones abdominales, golpes en la espalda, primeros auxilios, RCP, emergencia, sketch clinic`

### ep16-choking — French  *(Phase 2 — only if the user asks)*
- File: `ep16-choking/ep16-choking-fr.mp4`
- Video language: French
- Subtitles file: `ep16-choking/ep16-choking-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Adulte qui s’étouffe : 5 tapes + 5 compressions (Heimlich) #Shorts`
- Description:
```
Si un adulte s'étouffe mais peut tousser, encourage-le à tousser. S'il ne peut ni tousser, ni parler, ni respirer : appelle les secours, donne jusqu'à 5 tapes dans le dos puis jusqu'à 5 compressions abdominales, et alterne.
S'il ne réagit plus, commence la RCP. Toute personne ayant reçu des compressions abdominales doit voir un médecin ensuite.
Pour les bébés, les enfants et les femmes enceintes, la technique est différente : suis une formation aux premiers secours.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #Étouffement #Heimlich #PremiersSecours #SketchClinic
```
- Tags: `étouffement, manœuvre de Heimlich, compressions abdominales, tapes dans le dos, premiers secours, RCP, urgence, sketch clinic`

### ep16-choking — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep16-choking/ep16-choking-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep16-choking/ep16-choking-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `大人の窒息：背部叩打と腹部突き上げ（ハイムリック法）#Shorts`
- Description:
```
大人がのどを詰まらせても、せきができるならせきを続けてもらいます。せき・声・呼吸ができなければ119番し、背部叩打を最大5回、続けて腹部突き上げを最大5回、交互にくり返します。
反応がなくなったら心肺蘇生を。腹部突き上げを受けた人は必ず受診してください。
乳児・子ども・妊婦では方法が異なります。救命講習の受講をおすすめします。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #窒息 #ハイムリック法 #応急処置 #SketchClinic
```
- Tags: `窒息, ハイムリック法, 腹部突き上げ法, 背部叩打法, のどに詰まった, 応急処置, 心肺蘇生, 救急, sketch clinic`

### ep17-heat-illness — English
- File: `ep17-heat-illness/ep17-heat-illness-en.mp4`
- Video language: English
- Subtitles file: `ep17-heat-illness/ep17-heat-illness-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Heat Exhaustion vs Heatstroke: Know the Difference #Shorts`
- Description:
```
Heat exhaustion: heavy sweating, headache, dizziness, nausea, cramps, weakness and thirst. Move to a cool place, lie down with feet raised, drink water and cool the skin. They should feel better within 30 minutes.
Heatstroke is an emergency: call emergency services for confusion, fainting, seizures, no sweating, a temperature of 40 °C or more, or no improvement after 30 minutes. Keep cooling them while you wait.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #Heatstroke #HeatExhaustion #FirstAid #SketchClinic
```
- Tags: `heatstroke, heat exhaustion, heat stroke symptoms, heat illness, first aid, summer safety, dehydration, emergency, health tips, sketch clinic`

### ep17-heat-illness — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep17-heat-illness/ep17-heat-illness-es.mp4`
- Video language: Spanish
- Subtitles file: `ep17-heat-illness/ep17-heat-illness-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `Agotamiento por calor vs golpe de calor: la diferencia #Shorts`
- Description:
```
Agotamiento por calor: mucho sudor, dolor de cabeza, mareo, náuseas, calambres, debilidad y sed. Lugar fresco, acostado con los pies elevados, agua y enfriar la piel. Debería mejorar en 30 minutos.
El golpe de calor es una emergencia: llama si hay confusión, desmayo, convulsiones, no suda, temperatura de 40 °C o más o no mejora en 30 minutos. Sigue enfriándole mientras esperas.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #GolpeDeCalor #Verano #PrimerosAuxilios #SketchClinic
```
- Tags: `golpe de calor, agotamiento por calor, insolación, ola de calor, primeros auxilios, deshidratación, emergencia, sketch clinic`

### ep17-heat-illness — French  *(Phase 2 — only if the user asks)*
- File: `ep17-heat-illness/ep17-heat-illness-fr.mp4`
- Video language: French
- Subtitles file: `ep17-heat-illness/ep17-heat-illness-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Épuisement dû à la chaleur ou coup de chaleur ? La différence #Shorts`
- Description:
```
Épuisement dû à la chaleur : forte sueur, mal de tête, vertiges, nausées, crampes, faiblesse, soif. Au frais, allongé pieds surélevés, faire boire et refroidir la peau. Ça doit aller mieux en 30 minutes.
Le coup de chaleur est une urgence : appelle en cas de confusion, malaise, convulsions, absence de sueur, température de 40 °C ou plus, ou pas d'amélioration en 30 minutes. Continue de refroidir en attendant.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #CoupDeChaleur #Canicule #PremiersSecours #SketchClinic
```
- Tags: `coup de chaleur, épuisement dû à la chaleur, insolation, canicule, premiers secours, déshydratation, urgence, sketch clinic`

### ep17-heat-illness — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep17-heat-illness/ep17-heat-illness-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep17-heat-illness/ep17-heat-illness-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `熱疲労と熱射病のちがい｜熱中症の応急処置 #Shorts`
- Description:
```
熱疲労：大量の汗、頭痛、めまい、吐き気、けいれん、だるさ、のどの渇き。涼しい場所で足を高くして寝かせ、水分補給と体の冷却を。30分ほどで回復するはずです。
熱射病は緊急事態。意識の異常、失神、けいれん、汗が出ない、40℃以上の体温、30分たっても回復しない場合はすぐ119番。待つ間も冷やし続けてください。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #熱中症 #熱射病 #応急処置 #SketchClinic
```
- Tags: `熱中症, 熱射病, 熱疲労, 熱中症 応急処置, 脱水, 夏, 救急, sketch clinic`

### ep18-button-battery — English
- File: `ep18-button-battery/ep18-button-battery-en.mp4`
- Video language: English
- Subtitles file: `ep18-button-battery/ep18-button-battery-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Child Swallowed a Button Battery? Go to the ER NOW #Shorts`
- Description:
```
A swallowed button battery is an emergency: stuck in the food pipe it can cause serious burns within about 2 hours.
Go to the emergency room immediately or call emergency services — even if there are no symptoms. Don't make the child vomit and don't give food or drink unless a medical professional tells you to. Bring the packaging if you can.
Keep batteries and devices out of reach and tape battery covers shut.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #ButtonBattery #ChildSafety #FirstAid #SketchClinic
```
- Tags: `button battery, swallowed battery, child swallowed battery, coin battery, child safety, poisoning, first aid, emergency, parenting, sketch clinic`

### ep18-button-battery — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep18-button-battery/ep18-button-battery-es.mp4`
- Video language: Spanish
- Subtitles file: `ep18-button-battery/ep18-button-battery-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Un niño tragó una pila de botón? A urgencias YA #Shorts`
- Description:
```
Tragarse una pila de botón es una emergencia: atascada en el esófago puede causar quemaduras graves en unas 2 horas.
Ve a urgencias de inmediato o llama a emergencias, aunque no haya síntomas. No provoques el vómito ni des comida o bebida salvo indicación de un profesional sanitario. Lleva el envase si puedes.
Guarda pilas y aparatos fuera de su alcance y asegura las tapas con cinta.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #PilaDeBotón #SeguridadInfantil #PrimerosAuxilios #SketchClinic
```
- Tags: `pila de botón, tragó una pila, seguridad infantil, ingesta de cuerpo extraño, primeros auxilios, emergencia, sketch clinic`

### ep18-button-battery — French  *(Phase 2 — only if the user asks)*
- File: `ep18-button-battery/ep18-button-battery-fr.mp4`
- Video language: French
- Subtitles file: `ep18-button-battery/ep18-button-battery-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pile bouton avalée par un enfant : urgences tout de suite #Shorts`
- Description:
```
Une pile bouton avalée est une urgence : coincée dans l'œsophage, elle peut provoquer de graves brûlures en 2 heures environ.
Va aux urgences tout de suite ou appelle les secours, même sans symptômes. Ne fais pas vomir, ne donne ni à manger ni à boire sauf avis d'un soignant. Apporte l'emballage si possible.
Range piles et appareils hors de portée et ferme les compartiments avec du ruban adhésif.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #PileBouton #SécuritéEnfant #PremiersSecours #SketchClinic
```
- Tags: `pile bouton, pile avalée, sécurité enfant, ingestion, premiers secours, urgence, sketch clinic`

### ep18-button-battery — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep18-button-battery/ep18-button-battery-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep18-button-battery/ep18-button-battery-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `子どもがボタン電池を誤飲したら今すぐ救急へ #Shorts`
- Description:
```
ボタン電池の誤飲は緊急事態。食道にはさまると、約2時間で重い損傷を起こすことがあります。
症状がなくても、すぐ救急外来へ、または119番を。医療者の指示がない限り、吐かせたり飲食させたりしないでください。可能ならパッケージを持参。
電池や機器は子どもの手の届かない所に置き、電池のふたはテープで固定しましょう。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #ボタン電池 #誤飲 #子どもの安全 #SketchClinic
```
- Tags: `ボタン電池, 誤飲, 子ども 誤飲, コイン電池, 子どもの安全, 応急処置, 救急, sketch clinic`

### ep19-ear-popping — English
- File: `ep19-ear-popping/ep19-ear-popping-en.mp4`
- Video language: English
- Subtitles file: `ep19-ear-popping/ep19-ear-popping-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Your Ears Pop on Planes (and How to Unblock Them) #Shorts`
- Description:
```
A tiny tube (the Eustachian tube) balances air pressure behind your eardrum. When cabin pressure changes fast on take-off and landing, it can't keep up and your ears feel blocked.
Swallow, yawn, chew gum, or gently pinch your nose and blow with your mouth closed — never force it. Babies can feed or use a pacifier.
See a doctor if pain, muffled hearing or ringing lasts several days, or there's fluid or blood from the ear. If you have a bad cold or ear infection, ask a doctor before flying.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #EarPopping #AirplaneEar #TravelTips #SketchClinic
```
- Tags: `ear popping, airplane ear, ears blocked on plane, eustachian tube, how to pop your ears, valsalva, travel tips, ear pain, health tips, sketch clinic`

### ep19-ear-popping — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep19-ear-popping/ep19-ear-popping-es.mp4`
- Video language: Spanish
- Subtitles file: `ep19-ear-popping/ep19-ear-popping-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `Oídos tapados en el avión: por qué y cómo destaparlos #Shorts`
- Description:
```
Un tubito (la trompa de Eustaquio) equilibra la presión detrás del tímpano. Al despegar y aterrizar la presión cambia rápido y los oídos se tapan.
Traga, bosteza, mastica chicle o tápate la nariz y sopla suavemente con la boca cerrada, sin forzar. Los bebés pueden comer o usar chupete.
Ve al médico si el dolor, la sordera o el zumbido duran varios días, o sale líquido o sangre del oído. Con un resfriado fuerte u otitis, consulta antes de volar.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #OídosTapados #Viajes #Salud #SketchClinic
```
- Tags: `oídos tapados, oídos en el avión, trompa de Eustaquio, destapar oídos, viajes, dolor de oído, salud, sketch clinic`

### ep19-ear-popping — French  *(Phase 2 — only if the user asks)*
- File: `ep19-ear-popping/ep19-ear-popping-fr.mp4`
- Video language: French
- Subtitles file: `ep19-ear-popping/ep19-ear-popping-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Oreilles bouchées en avion : pourquoi et comment les déboucher #Shorts`
- Description:
```
Un petit tube (la trompe d'Eustache) équilibre la pression derrière le tympan. Au décollage et à l'atterrissage, la pression change vite et l'oreille se bouche.
Avale, bâille, mâche un chewing-gum, ou pince le nez et souffle doucement bouche fermée, sans forcer. Les bébés peuvent boire ou prendre une tétine.
Consulte si la douleur, l'audition étouffée ou les sifflements durent plusieurs jours, ou en cas d'écoulement ou de sang. En cas de gros rhume ou d'otite, demande un avis avant de voler.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #OreillesBouchées #Avion #Santé #SketchClinic
```
- Tags: `oreilles bouchées, oreilles avion, trompe d'Eustache, déboucher les oreilles, voyage, douleur oreille, santé, sketch clinic`

### ep19-ear-popping — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep19-ear-popping/ep19-ear-popping-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep19-ear-popping/ep19-ear-popping-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `飛行機で耳が詰まる理由と治し方 #Shorts`
- Description:
```
鼓膜の奥の気圧は、耳管という細い管で調整されています。離着陸で気圧が急に変わると調整が追いつかず、耳が詰まった感じになります。
つばを飲む、あくび、ガム、または鼻をつまんで口を閉じ、やさしく息を送る（強くいきまない）。赤ちゃんは授乳やおしゃぶりで。
痛み・聞こえにくさ・耳鳴りが数日続く、耳から液や血が出る場合は受診を。ひどい鼻かぜや中耳炎のときは、搭乗前に医師に相談しましょう。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #耳抜き #飛行機 #耳 #SketchClinic
```
- Tags: `耳抜き, 飛行機 耳, 耳が詰まる, 耳管, 航空性中耳炎, 旅行, 健康, sketch clinic`

### ep20-contagious-yawn — English
- File: `ep20-contagious-yawn/ep20-contagious-yawn-en.mp4`
- Video language: English
- Subtitles file: `ep20-contagious-yawn/ep20-contagious-yawn-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Are Yawns Contagious? (Are You Yawning Yet?) #Shorts`
- Description:
```
Seeing, hearing or even reading about a yawn can make you yawn. Scientists think contagious yawning is linked to brain networks for mirroring and connecting with others — it's still being studied.
It spreads more easily between people who are close, usually develops around age 4–5, and some animals catch yawns too. Not catching yawns is normal.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #Yawning #Brain #FunFacts #SketchClinic
```
- Tags: `contagious yawning, why do we yawn, yawning, yawn, empathy, brain facts, body facts, fun facts, health tips, sketch clinic`

### ep20-contagious-yawn — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep20-contagious-yawn/ep20-contagious-yawn-es.mp4`
- Video language: Spanish
- Subtitles file: `ep20-contagious-yawn/ep20-contagious-yawn-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué se contagian los bostezos? #Shorts`
- Description:
```
Ver, oír o incluso leer sobre un bostezo puede hacerte bostezar. Se cree que el bostezo contagioso se relaciona con redes cerebrales para imitar y conectar con otros; aún se investiga.
Se contagia más entre personas cercanas, suele aparecer hacia los 4–5 años y algunos animales también se contagian. No contagiarse es normal.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #Bostezo #Cerebro #Curiosidades #SketchClinic
```
- Tags: `bostezo contagioso, por qué bostezamos, bostezo, empatía, cerebro, curiosidades, salud, sketch clinic`

### ep20-contagious-yawn — French  *(Phase 2 — only if the user asks)*
- File: `ep20-contagious-yawn/ep20-contagious-yawn-fr.mp4`
- Video language: French
- Subtitles file: `ep20-contagious-yawn/ep20-contagious-yawn-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi le bâillement est contagieux ? #Shorts`
- Description:
```
Voir, entendre ou même lire le mot « bâiller » peut te faire bâiller. On pense que le bâillement contagieux est lié aux réseaux cérébraux de l'imitation et du lien aux autres ; c'est encore étudié.
Il se transmet plus entre proches, apparaît vers 4–5 ans, et certains animaux l'attrapent aussi. Ne pas l'attraper est normal.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #Bâillement #Cerveau #LeSaviezVous #SketchClinic
```
- Tags: `bâillement contagieux, pourquoi on bâille, bâillement, empathie, cerveau, le saviez-vous, santé, sketch clinic`

### ep20-contagious-yawn — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep20-contagious-yawn/ep20-contagious-yawn-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep20-contagious-yawn/ep20-contagious-yawn-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `あくびがうつるのはなぜ？ #Shorts`
- Description:
```
あくびを見る・聞く・読むだけでも、あくびが出ることがあります。他人をまねたり共感したりする脳のしくみが関係すると考えられていますが、まだ研究中です。
親しい人どうしでうつりやすく、4〜5歳ごろから見られ、動物にもうつります。うつらなくても正常です。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #あくび #脳 #雑学 #SketchClinic
```
- Tags: `あくび, あくび うつる, あくび なぜ, 共感, 脳, 雑学, 健康, sketch clinic`

### ep21-minor-burn — English
- File: `ep21-minor-burn/ep21-minor-burn-en.mp4`
- Video language: English
- Subtitles file: `ep21-minor-burn/ep21-minor-burn-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Burned Your Skin? Minor Burn First Aid (Do THIS, Not Ice) #Shorts`
- Description:
```
Cool the burn under cool running water for 10 to 20 minutes, take off rings and watches before swelling, then cover loosely with cling film or a clean non-stick dressing.
Don't use ice, butter, oil or toothpaste, and don't pop blisters.
Get medical help for burns bigger than the person's hand, deep or white/charred, on the face, hands, feet, genitals or over a joint, chemical or electrical burns, or any burn in a baby or young child. Call emergency services if there is trouble breathing or a large burn.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #Burn #FirstAid #SketchClinic
```
- Tags: `burn first aid, minor burn, how to treat a burn, cool running water, first aid, kitchen burn, scald, blister, what not to put on a burn, sketch clinic`

### ep21-minor-burn — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep21-minor-burn/ep21-minor-burn-es.mp4`
- Video language: Spanish
- Subtitles file: `ep21-minor-burn/ep21-minor-burn-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Te quemaste? Primeros auxilios para una quemadura leve #Shorts`
- Description:
```
Enfría la quemadura con agua corriente fresca durante 10 a 20 minutos, quita anillos y relojes antes de que se hinche y cubre sin apretar con film transparente o un apósito limpio no adherente.
No uses hielo, mantequilla, aceite ni pasta de dientes, y no revientes las ampollas.
Busca atención médica si la quemadura es mayor que la mano, profunda o blanca/carbonizada, en cara, manos, pies, genitales o articulaciones, si es química o eléctrica, o si es de un bebé o niño pequeño. Llama a emergencias si hay dificultad para respirar o la quemadura es extensa.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #Quemadura #PrimerosAuxilios #SketchClinic
```
- Tags: `quemadura, primeros auxilios, quemadura leve, agua fría, qué hacer si te quemas, ampollas, cocina, salud, sketch clinic`

### ep21-minor-burn — French  *(Phase 2 — only if the user asks)*
- File: `ep21-minor-burn/ep21-minor-burn-fr.mp4`
- Video language: French
- Subtitles file: `ep21-minor-burn/ep21-minor-burn-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Brûlure légère : les bons gestes (sans glace !) #Shorts`
- Description:
```
Refroidis la brûlure sous l'eau fraîche du robinet pendant 10 à 20 minutes, retire bagues et montre avant le gonflement, puis couvre sans serrer avec du film alimentaire ou un pansement propre non adhérent.
Pas de glace, de beurre, d'huile ni de dentifrice, et ne perce pas les cloques.
Consulte pour une brûlure plus grande que la main, profonde ou blanche/noircie, au visage, aux mains, aux pieds, aux parties génitales ou sur une articulation, chimique ou électrique, ou chez un bébé ou un jeune enfant. Appelle les urgences en cas de difficulté à respirer ou de brûlure étendue.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #Brûlure #PremiersSecours #SketchClinic
```
- Tags: `brûlure, premiers secours, brûlure légère, eau fraîche, que faire en cas de brûlure, cloques, cuisine, santé, sketch clinic`

### ep21-minor-burn — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep21-minor-burn/ep21-minor-burn-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep21-minor-burn/ep21-minor-burn-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `やけどしたら？軽いやけどの応急手当（氷はNG） #Shorts`
- Description:
```
やけどは流れる冷たい水で10〜20分冷やします。腫れる前に指輪や時計を外し、ラップか清潔な非固着性ガーゼでゆるく覆いましょう。
氷・バター・油・歯みがき粉は使わず、水ぶくれはつぶさないでください。
手のひらより大きい、深い・白っぽい、顔・手足・陰部・関節、薬品や電気によるやけど、赤ちゃんや小さな子のやけどは受診を。息苦しさがある、または範囲が広い場合は救急車を呼んでください。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #やけど #応急手当 #SketchClinic
```
- Tags: `やけど, 応急手当, 軽いやけど, 冷やす, 水ぶくれ, 台所, 健康, sketch clinic`

### ep22-fainting — English
- File: `ep22-fainting/ep22-fainting-en.mp4`
- Video language: English
- Subtitles file: `ep22-fainting/ep22-fainting-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Someone Fainted? What to Do (First Aid Steps) #Shorts`
- Description:
```
If someone faints, check they respond and are breathing, lay them flat on their back and raise their legs about 30 cm (1 foot), loosen tight clothing and give fresh air. Most people wake within a minute. Let them sit up slowly, and give water or food only when fully alert.
Don't sit them up quickly, slap them, leave them alone, or give anything by mouth to someone unconscious.
Call emergency services if they don't wake within a minute, aren't breathing, are injured or have chest pain. See a doctor after a first faint, repeated faints, or if pregnant or with heart problems.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #Fainting #FirstAid #SketchClinic
```
- Tags: `fainting, what to do if someone faints, first aid, syncope, passed out, legs up, unconscious, dizzy, health, sketch clinic`

### ep22-fainting — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep22-fainting/ep22-fainting-es.mp4`
- Video language: Spanish
- Subtitles file: `ep22-fainting/ep22-fainting-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Alguien se desmayó? Qué hacer (primeros auxilios) #Shorts`
- Description:
```
Si alguien se desmaya, comprueba que responde y respira, acuéstalo boca arriba, levanta sus piernas unos 30 cm, afloja la ropa ajustada y dale aire fresco. La mayoría despierta en un minuto. Que se incorpore despacio y dale agua o comida solo cuando esté del todo alerta.
No lo incorpores rápido, no le des bofetadas, no lo dejes solo ni le des nada por la boca si está inconsciente.
Llama a emergencias si no despierta en un minuto, no respira, está herido o tiene dolor de pecho. Consulta al médico tras un primer desmayo, si se repiten, o si hay embarazo o problemas del corazón.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #Desmayo #PrimerosAuxilios #SketchClinic
```
- Tags: `desmayo, qué hacer si alguien se desmaya, primeros auxilios, síncope, pérdida de conocimiento, piernas elevadas, mareo, salud, sketch clinic`

### ep22-fainting — French  *(Phase 2 — only if the user asks)*
- File: `ep22-fainting/ep22-fainting-fr.mp4`
- Video language: French
- Subtitles file: `ep22-fainting/ep22-fainting-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Quelqu'un s'est évanoui ? Les bons gestes #Shorts`
- Description:
```
Si quelqu'un s'évanouit, vérifie qu'il réagit et respire, allonge-le sur le dos, surélève ses jambes d'environ 30 cm, desserre les vêtements et fais circuler l'air frais. La plupart se réveillent en une minute. Laisse-le se redresser lentement et ne donne à boire ou à manger qu'une fois bien réveillé.
Ne le redresse pas vite, ne le gifle pas, ne le laisse pas seul et ne donne rien par la bouche à une personne inconsciente.
Appelle les urgences s'il ne se réveille pas en une minute, ne respire pas, est blessé ou a une douleur à la poitrine. Consulte après un premier malaise, s'ils se répètent, ou en cas de grossesse ou de problème cardiaque.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #Malaise #PremiersSecours #SketchClinic
```
- Tags: `évanouissement, malaise, premiers secours, que faire si quelqu'un s'évanouit, perte de connaissance, jambes surélevées, vertiges, santé, sketch clinic`

### ep22-fainting — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep22-fainting/ep22-fainting-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep22-fainting/ep22-fainting-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `人が失神したら？応急手当の手順 #Shorts`
- Description:
```
人が失神したら、反応と呼吸を確認し、あお向けに寝かせて足を30cmほど高くし、きつい服をゆるめて新鮮な空気を送ります。多くは1分以内に意識が戻ります。ゆっくり起き上がらせ、飲食はしっかり目覚めてから。
急に起こす、たたく、一人にする、意識のない人に飲食物を与えることは避けてください。
1分たっても目覚めない、呼吸がない、けが、胸の痛みがある場合は救急車を。初めての失神、くり返す場合、妊娠中や心臓の病気がある場合は受診してください。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #失神 #応急手当 #SketchClinic
```
- Tags: `失神, 応急手当, 意識を失う, 足を上げる, めまい, 健康, sketch clinic`

### ep23-severe-bleeding — English
- File: `ep23-severe-bleeding/ep23-severe-bleeding-en.mp4`
- Video language: English
- Subtitles file: `ep23-severe-bleeding/ep23-severe-bleeding-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Severe Bleeding? What to Do (First Aid Steps) #Shorts`
- Description:
```
For heavy bleeding, call emergency services, press hard and firmly on the wound with a clean cloth or gauze, and keep pressing. If blood soaks through, add more cloth on top instead of removing it. Lay the person down and raise the injured limb if you can.
Don't pull out objects stuck in the wound, peek, or stop pressing.
Get medical help for any wound that bleeds heavily, spurts, or won't stop after 10 minutes of pressure.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #FirstAid #Bleeding #SketchClinic
```
- Tags: `severe bleeding, first aid, how to stop bleeding, direct pressure, bleeding wound, emergency, wound care, cut, health, sketch clinic`

### ep23-severe-bleeding — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep23-severe-bleeding/ep23-severe-bleeding-es.mp4`
- Video language: Spanish
- Subtitles file: `ep23-severe-bleeding/ep23-severe-bleeding-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Sangrado grave? Qué hacer (primeros auxilios) #Shorts`
- Description:
```
Ante un sangrado abundante, llama a emergencias, presiona fuerte y sin soltar la herida con un paño limpio o gasa y sigue presionando. Si la sangre empapa el paño, añade más encima en lugar de quitarlo. Acuesta a la persona y eleva la extremidad herida si puedes.
No saques objetos clavados en la herida, no mires ni dejes de presionar.
Busca atención médica si una herida sangra mucho, sale a chorros o no para tras 10 minutos de presión.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #PrimerosAuxilios #Sangrado #SketchClinic
```
- Tags: `sangrado grave, primeros auxilios, cómo detener una hemorragia, presión directa, herida, emergencia, corte, salud, sketch clinic`

### ep23-severe-bleeding — French  *(Phase 2 — only if the user asks)*
- File: `ep23-severe-bleeding/ep23-severe-bleeding-fr.mp4`
- Video language: French
- Subtitles file: `ep23-severe-bleeding/ep23-severe-bleeding-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Saignement grave ? Les bons gestes (premiers secours) #Shorts`
- Description:
```
En cas de saignement important, appelle les urgences, appuie fort et sans relâcher sur la plaie avec un linge propre ou une compresse, et continue. Si le sang traverse, ajoute un linge par-dessus au lieu de l'enlever. Allonge la personne et surélève le membre blessé si possible.
Ne retire pas un objet planté dans la plaie, ne regarde pas sous le linge et n'arrête pas d'appuyer.
Cherche une aide médicale si une plaie saigne beaucoup, gicle ou ne s'arrête pas après 10 minutes de pression.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #PremiersSecours #Saignement #SketchClinic
```
- Tags: `saignement grave, premiers secours, arrêter une hémorragie, compression directe, plaie, urgence, coupure, santé, sketch clinic`

### ep23-severe-bleeding — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep23-severe-bleeding/ep23-severe-bleeding-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep23-severe-bleeding/ep23-severe-bleeding-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `ひどい出血のときは？応急手当の手順 #Shorts`
- Description:
```
大量に出血しているときは、救急車を呼び、清潔な布やガーゼで傷を強く押さえ続けます。血がしみても布ははがさず、上から重ねます。できれば横にして、けがをした手足を高くします。
傷に刺さった物は抜かず、のぞいたり押さえるのをやめたりしないでください。
大量に出る、噴き出す、10分押さえても止まらない出血は医療機関を受診してください。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #応急手当 #出血 #SketchClinic
```
- Tags: `出血, 応急手当, 止血, 圧迫, けが, 健康, sketch clinic`

### ep24-goosebumps — English
- File: `ep24-goosebumps/ep24-goosebumps-en.mp4`
- Video language: English
- Subtitles file: `ep24-goosebumps/ep24-goosebumps-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Do We Get Goosebumps? #Shorts`
- Description:
```
Goosebumps happen when a tiny muscle at the base of each hair (the arrector pili) contracts, pulling the hair upright and bunching the skin into a bump. Cold, fear or strong emotions like music or awe can trigger it. In furry animals it traps warm air or makes them look bigger; in humans it's a leftover reflex.
Goosebumps are harmless and fade on their own. See a doctor if you often get chills with fever or feel unwell.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #Goosebumps #HowTheBodyWorks #SketchClinic
```
- Tags: `goosebumps, why do we get goosebumps, arrector pili, skin, cold, fear, reflex, how the body works, health, sketch clinic`

### ep24-goosebumps — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep24-goosebumps/ep24-goosebumps-es.mp4`
- Video language: Spanish
- Subtitles file: `ep24-goosebumps/ep24-goosebumps-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué nos sale piel de gallina? #Shorts`
- Description:
```
La piel de gallina aparece cuando un diminuto músculo en la base de cada vello (el músculo erector del pelo) se contrae, levanta el vello y arruga la piel formando un bulto. El frío, el miedo o emociones intensas como la música o el asombro pueden provocarla. En animales con pelaje atrapa aire caliente o los hace parecer más grandes; en las personas es un reflejo heredado.
Es inofensiva y se quita sola. Consulta al médico si tienes escalofríos con fiebre o te sientes mal.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #PielDeGallina #CuerpoHumano #SketchClinic
```
- Tags: `piel de gallina, por qué nos sale piel de gallina, músculo erector del pelo, piel, frío, miedo, reflejo, cuerpo humano, salud, sketch clinic`

### ep24-goosebumps — French  *(Phase 2 — only if the user asks)*
- File: `ep24-goosebumps/ep24-goosebumps-fr.mp4`
- Video language: French
- Subtitles file: `ep24-goosebumps/ep24-goosebumps-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi a-t-on la chair de poule ? #Shorts`
- Description:
```
La chair de poule apparaît quand un minuscule muscle à la base de chaque poil (le muscle horripilateur) se contracte, redresse le poil et plisse la peau en petite bosse. Le froid, la peur ou de fortes émotions comme la musique ou l'émerveillement peuvent la déclencher. Chez les animaux à fourrure, elle retient l'air chaud ou fait paraître plus gros ; chez l'humain, c'est un vieux réflexe.
Elle est sans danger et passe seule. Consulte un médecin si tu as souvent des frissons avec de la fièvre ou te sens mal.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #ChairDePoule #CorpsHumain #SketchClinic
```
- Tags: `chair de poule, pourquoi la chair de poule, muscle horripilateur, peau, froid, peur, réflexe, corps humain, santé, sketch clinic`

### ep24-goosebumps — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep24-goosebumps/ep24-goosebumps-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep24-goosebumps/ep24-goosebumps-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `鳥肌はなぜ立つ？ #Shorts`
- Description:
```
鳥肌は、毛の根元にある小さな筋肉（立毛筋）が縮んで毛を立たせ、まわりの皮膚が盛り上がることで起こります。寒さや恐怖、音楽や感動などの強い感情がきっかけになります。毛の多い動物では暖かい空気をためたり体を大きく見せたりしますが、人間では名残の反射です。
鳥肌は心配なく、自然におさまります。熱を伴う悪寒がよくある、体調が悪いときは受診してください。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #鳥肌 #体のしくみ #SketchClinic
```
- Tags: `鳥肌, 鳥肌 なぜ, 立毛筋, 皮膚, 寒さ, 恐怖, 反射, 体のしくみ, 健康, sketch clinic`

### ep25-something-in-eye — English
- File: `ep25-something-in-eye/ep25-something-in-eye-en.mp4`
- Video language: English
- Subtitles file: `ep25-something-in-eye/ep25-something-in-eye-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Something in Your Eye? What to Do (First Aid) #Shorts`
- Description:
```
Don't rub your eye. Wash your hands, blink a few times, then rinse with clean lukewarm water or sterile saline, tilting your head so it runs off. For a speck under the upper lid, gently pull the upper lid over the lower one.
Don't try to remove anything stuck in the eye, and don't use tweezers or cotton swabs.
Get urgent medical care for a chemical splash (rinse for 15 minutes first), a stuck object, vision changes, or pain or redness that doesn't go away.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #FirstAid #EyeHealth #SketchClinic
```
- Tags: `something in my eye, eye first aid, foreign body in eye, how to flush eye, eye irritation, eye safety, eye emergency, first aid, health, sketch clinic`

### ep25-something-in-eye — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep25-something-in-eye/ep25-something-in-eye-es.mp4`
- Video language: Spanish
- Subtitles file: `ep25-something-in-eye/ep25-something-in-eye-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Algo en el ojo? Qué hacer (primeros auxilios) #Shorts`
- Description:
```
No te frotes el ojo. Lávate las manos, parpadea varias veces y luego enjuaga con agua limpia tibia o suero salino estéril, inclinando la cabeza. Si la partícula está bajo el párpado superior, tira suavemente de él sobre el inferior.
No intentes sacar nada clavado en el ojo ni uses pinzas o bastoncillos.
Busca atención médica urgente si es un químico (enjuaga 15 minutos antes), un objeto clavado, cambios en la vista o dolor o enrojecimiento que no desaparece.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #PrimerosAuxilios #SaludOcular #SketchClinic
```
- Tags: `algo en el ojo, primeros auxilios ojo, cuerpo extraño en el ojo, lavar el ojo, irritación ocular, salud, sketch clinic`

### ep25-something-in-eye — French  *(Phase 2 — only if the user asks)*
- File: `ep25-something-in-eye/ep25-something-in-eye-fr.mp4`
- Video language: French
- Subtitles file: `ep25-something-in-eye/ep25-something-in-eye-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Quelque chose dans l'œil ? Que faire (premiers secours) #Shorts`
- Description:
```
Ne te frotte pas l'œil. Lave-toi les mains, cligne des yeux plusieurs fois, puis rince à l'eau propre tiède ou au sérum physiologique stérile, tête penchée. Pour un grain sous la paupière supérieure, tire-la doucement par-dessus l'inférieure.
N'essaie pas de retirer un objet planté dans l'œil, et n'utilise ni pince ni coton-tige.
Consulte en urgence en cas de projection chimique (rince 15 minutes d'abord), d'objet planté, de changement de vision ou de douleur ou rougeur persistante.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #PremiersSecours #SantéOculaire #SketchClinic
```
- Tags: `quelque chose dans l'œil, premiers secours œil, corps étranger œil, rincer l'œil, irritation de l'œil, santé, sketch clinic`

### ep25-something-in-eye — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep25-something-in-eye/ep25-something-in-eye-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep25-something-in-eye/ep25-something-in-eye-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `目に何か入ったら？応急手当の手順 #Shorts`
- Description:
```
目をこすらないでください。手を洗い、何度かまばたきをして、それでも残っていればきれいなぬるま湯か滅菌した生理食塩水で、頭を傾けて洗い流します。上まぶたの裏にあるときは、上まぶたをそっと下まぶたにかぶせます。
目に刺さった物は取ろうとせず、ピンセットや綿棒も使わないでください。
薬品が入った場合（先に15分洗う）、物が刺さった、見えにくい、痛みや赤みが続くときはすぐに受診してください。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #応急手当 #目の健康 #SketchClinic
```
- Tags: `目に異物, 応急手当, 目を洗う, 目の異物, 目の痛み, 健康, sketch clinic`

### ep26-sprained-ankle — English
- File: `ep26-sprained-ankle/ep26-sprained-ankle-en.mp4`
- Video language: English
- Subtitles file: `ep26-sprained-ankle/ep26-sprained-ankle-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Sprained Ankle? First Aid Steps (Rest, Ice, Compress, Elevate) #Shorts`
- Description:
```
Rolled your ankle? Rest it and take weight off. Ice for 15–20 minutes every 2–3 hours, wrapped in a cloth. Compress with a firm but not-too-tight elastic bandage. Elevate the foot above hip level.
Get medical care if you can't put weight on it, have severe pain, a misshapen joint or numbness, or if it isn't improving after a few days.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #FirstAid #SprainedAnkle #SketchClinic
```
- Tags: `sprained ankle, ankle sprain first aid, rolled ankle, RICE, ice and compression, swollen ankle, injury first aid, first aid, health, sketch clinic`

### ep26-sprained-ankle — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep26-sprained-ankle/ep26-sprained-ankle-es.mp4`
- Video language: Spanish
- Subtitles file: `ep26-sprained-ankle/ep26-sprained-ankle-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Esguince de tobillo? Primeros auxilios #Shorts`
- Description:
```
¿Te torciste el tobillo? Reposo y sin apoyar peso. Hielo 15–20 minutos cada 2–3 horas, envuelto en un paño. Compresión con una venda elástica firme pero sin apretar demasiado. Eleva el pie por encima de la cadera.
Busca atención médica si no puedes apoyar el pie, hay dolor intenso, deformidad o entumecimiento, o si no mejora en unos días.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #PrimerosAuxilios #Esguince #SketchClinic
```
- Tags: `esguince de tobillo, tobillo torcido, primeros auxilios, hielo y compresión, tobillo hinchado, salud, sketch clinic`

### ep26-sprained-ankle — French  *(Phase 2 — only if the user asks)*
- File: `ep26-sprained-ankle/ep26-sprained-ankle-fr.mp4`
- Video language: French
- Subtitles file: `ep26-sprained-ankle/ep26-sprained-ankle-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Entorse de cheville ? Premiers secours #Shorts`
- Description:
```
Cheville foulée ? Repos, sans appui. Glace 15 à 20 minutes toutes les 2–3 heures, dans un linge. Compression avec une bande élastique ferme mais pas trop serrée. Élève le pied au-dessus de la hanche.
Consulte si tu ne peux pas appuyer, en cas de douleur intense, de déformation ou d'engourdissement, ou si ça ne s'améliore pas en quelques jours.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #PremiersSecours #Entorse #SketchClinic
```
- Tags: `entorse de cheville, cheville foulée, premiers secours, glace et compression, cheville gonflée, santé, sketch clinic`

### ep26-sprained-ankle — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep26-sprained-ankle/ep26-sprained-ankle-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep26-sprained-ankle/ep26-sprained-ankle-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `足首の捻挫の応急手当（安静・冷却・圧迫・挙上）#Shorts`
- Description:
```
足首をひねったら、まず安静にして体重をかけないようにします。2〜3時間おきに15〜20分、布で包んだ氷で冷やし、弾性包帯をきつすぎない程度に巻き、足を腰より高く上げます。
体重をかけられない、強い痛み、関節の変形やしびれがある、数日たっても良くならない場合は受診してください。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #応急手当 #捻挫 #SketchClinic
```
- Tags: `足首 捻挫, 捻挫 応急手当, 足首をひねった, 冷やす 圧迫, 腫れ, 健康, sketch clinic`

### ep27-sunburn — English
- File: `ep27-sunburn/ep27-sunburn-en.mp4`
- Video language: English
- Subtitles file: `ep27-sunburn/ep27-sunburn-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Sunburn? What to Do (Cool, Soothe, Hydrate) #Shorts`
- Description:
```
Too much sun? Cool the skin with cool water (no ice directly), soothe with moisturiser or aloe vera, drink extra water, and cover up until it heals. Don't pop blisters.
Get medical care for blisters over a large area, fever or chills, dizziness, a sunburned baby, or if it's severe or not improving.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #FirstAid #Sunburn #SketchClinic
```
- Tags: `sunburn, sunburn treatment, sunburn first aid, aloe vera, after sun, skin care, first aid, health, sketch clinic, sun safety`

### ep27-sunburn — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep27-sunburn/ep27-sunburn-es.mp4`
- Video language: Spanish
- Subtitles file: `ep27-sunburn/ep27-sunburn-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Quemadura solar? Qué hacer #Shorts`
- Description:
```
¿Demasiado sol? Enfría la piel con agua fresca (sin hielo directo), calma con crema hidratante o aloe vera, bebe más agua y cúbrete hasta que sane. No revientes las ampollas.
Busca atención médica si hay ampollas extensas, fiebre o escalofríos, mareo, si es un bebé, o si es grave o no mejora.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #PrimerosAuxilios #QuemaduraSolar #SketchClinic
```
- Tags: `quemadura solar, tratamiento quemadura solar, primeros auxilios, aloe vera, after sun, cuidado de la piel, salud, sketch clinic`

### ep27-sunburn — French  *(Phase 2 — only if the user asks)*
- File: `ep27-sunburn/ep27-sunburn-fr.mp4`
- Video language: French
- Subtitles file: `ep27-sunburn/ep27-sunburn-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Coup de soleil ? Que faire #Shorts`
- Description:
```
Trop de soleil ? Rafraîchis la peau à l'eau fraîche (sans glace directe), apaise avec une crème hydratante ou de l'aloe vera, bois plus d'eau et couvre-toi jusqu'à la guérison. Ne perce pas les cloques.
Consulte en cas de cloques étendues, fièvre ou frissons, vertiges, bébé brûlé, ou si c'est sévère ou ne s'améliore pas.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #PremiersSecours #CoupDeSoleil #SketchClinic
```
- Tags: `coup de soleil, soigner un coup de soleil, premiers secours, aloe vera, après-soleil, soin de la peau, santé, sketch clinic`

### ep27-sunburn — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep27-sunburn/ep27-sunburn-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep27-sunburn/ep27-sunburn-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `日焼けのケア（冷やす・保湿・水分補給）#Shorts`
- Description:
```
日差しを浴びすぎたら、冷たい水で冷やし（氷は直接当てない）、保湿剤やアロエで整え、水分をしっかりとり、治るまで日差しを避けます。水ぶくれはつぶさないでください。
広範囲の水ぶくれ、発熱や悪寒、めまい、赤ちゃんの日焼け、ひどい場合や治らない場合は受診してください。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #応急手当 #日焼け #SketchClinic
```
- Tags: `日焼け, 日焼け ケア, 日焼け 応急手当, アロエ, アフターサン, スキンケア, 健康, sketch clinic`

### ep28-blisters — English
- File: `ep28-blisters/ep28-blisters-en.mp4`
- Video language: English
- Subtitles file: `ep28-blisters/ep28-blisters-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Blisters: Pop or Not? What to Do #Shorts`
- Description:
```
Got a blister? Usually leave it alone, cover it with a loose dressing or padded plaster, and cut the rubbing. If it bursts, wash with clean water, leave the skin flap and cover it.
See a doctor for pus, spreading redness, increasing pain or swelling, fever, diabetes, or a large blister or one from a burn.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #FirstAid #Blisters #SketchClinic
```
- Tags: `blister, should you pop a blister, blister treatment, friction blister, first aid, foot care, skin care, health, sketch clinic, shorts`

### ep28-blisters — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep28-blisters/ep28-blisters-es.mp4`
- Video language: Spanish
- Subtitles file: `ep28-blisters/ep28-blisters-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `Ampollas: ¿reventar o no? #Shorts`
- Description:
```
¿Tienes una ampolla? Normalmente déjala, cúbrela con un apósito suelto o tirita acolchada y evita el roce. Si se revienta, lávala con agua limpia, deja la piel y cúbrela.
Ve al médico si hay pus, enrojecimiento que se extiende, más dolor o hinchazón, fiebre, diabetes, o una ampolla grande o por quemadura.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #PrimerosAuxilios #Ampollas #SketchClinic
```
- Tags: `ampolla, reventar una ampolla, tratamiento ampolla, ampolla por fricción, primeros auxilios, cuidado de los pies, salud, sketch clinic`

### ep28-blisters — French  *(Phase 2 — only if the user asks)*
- File: `ep28-blisters/ep28-blisters-fr.mp4`
- Video language: French
- Subtitles file: `ep28-blisters/ep28-blisters-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Cloques : percer ou non ? #Shorts`
- Description:
```
Une cloque ? En général, laisse-la, couvre-la d'un pansement lâche ou coussiné et évite les frottements. Si elle éclate, lave à l'eau propre, garde la peau et couvre.
Consulte en cas de pus, rougeur qui s'étend, douleur ou gonflement croissants, fièvre, diabète, ou cloque grande ou due à une brûlure.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #PremiersSecours #Cloque #SketchClinic
```
- Tags: `cloque, percer une cloque, soigner une cloque, cloque au pied, premiers secours, soin des pieds, santé, sketch clinic`

### ep28-blisters — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep28-blisters/ep28-blisters-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep28-blisters/ep28-blisters-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `水ぶくれ、つぶす？ 正しい対処 #Shorts`
- Description:
```
水ぶくれは基本的にそのままにし、ゆるめのガーゼやクッション付き絆創膏で覆い、摩擦を減らします。破れたら清潔な水で洗い、皮は残して覆います。
膿、広がる赤み、痛みや腫れの悪化、発熱、糖尿病がある場合、大きい水ぶくれややけどによる場合は受診してください。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #応急手当 #水ぶくれ #SketchClinic
```
- Tags: `水ぶくれ, 水ぶくれ つぶす, 水ぶくれ 応急手当, 靴擦れ, スキンケア, 足のケア, 健康, sketch clinic`

### ep29-splinter — English
- File: `ep29-splinter/ep29-splinter-en.mp4`
- Video language: English
- Subtitles file: `ep29-splinter/ep29-splinter-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `How to Remove a Splinter Safely #Shorts`
- Description:
```
Got a splinter? Wash your hands and the skin, pull it out with clean tweezers at the same angle it went in, wash again and cover. Don't dig deep with a needle.
See a doctor if it's deep, glass, in the eye, won't come out, or there's pus, spreading redness, or fever. Check your tetanus shots.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #FirstAid #Splinter #SketchClinic
```
- Tags: `splinter, how to remove a splinter, splinter removal, first aid, tweezers, skin care, tetanus, health, sketch clinic, shorts`

### ep29-splinter — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep29-splinter/ep29-splinter-es.mp4`
- Video language: Spanish
- Subtitles file: `ep29-splinter/ep29-splinter-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `Cómo sacar una astilla con seguridad #Shorts`
- Description:
```
¿Tienes una astilla? Lávate las manos y la piel, sácala con pinzas limpias en el mismo ángulo en que entró, lava de nuevo y cubre. No escarbes hondo con una aguja.
Ve al médico si es profunda, de vidrio, está en el ojo, no sale, o hay pus, enrojecimiento que se extiende o fiebre. Revisa tu vacuna del tétanos.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #PrimerosAuxilios #Astilla #SketchClinic
```
- Tags: `astilla, cómo sacar una astilla, sacar astilla, primeros auxilios, pinzas, cuidado de la piel, tétanos, salud, sketch clinic, shorts`

### ep29-splinter — French  *(Phase 2 — only if the user asks)*
- File: `ep29-splinter/ep29-splinter-fr.mp4`
- Video language: French
- Subtitles file: `ep29-splinter/ep29-splinter-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Retirer une écharde sans risque #Shorts`
- Description:
```
Une écharde ? Lave tes mains et la peau, retire-la avec une pince propre dans le même angle qu'à l'entrée, relave et couvre. Ne fouille pas profondément avec une aiguille.
Consulte si elle est profonde, en verre, dans l'œil, ne sort pas, ou en cas de pus, de rougeur qui s'étend ou de fièvre. Vérifie ton vaccin contre le tétanos.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #PremiersSecours #Écharde #SketchClinic
```
- Tags: `écharde, retirer une écharde, enlever une écharde, premiers secours, pince à épiler, soin de la peau, tétanos, santé, sketch clinic, shorts`

### ep29-splinter — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep29-splinter/ep29-splinter-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep29-splinter/ep29-splinter-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `とげの安全な抜き方 #Shorts`
- Description:
```
とげが刺さったら、手と周りの皮膚を洗い、清潔なピンセットで刺さった角度のまま抜き、もう一度洗って覆います。針で深くほじらないでください。
深い、ガラス、目の中、取れない、膿・広がる赤み・発熱がある場合は受診を。破傷風の予防接種も確認しましょう。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #応急手当 #とげ #SketchClinic
```
- Tags: `とげ, とげ 抜き方, とげ 応急手当, ピンセット, 破傷風, スキンケア, 健康, sketch clinic, shorts`

### ep30-tick-bite — English
- File: `ep30-tick-bite/ep30-tick-bite-en.mp4`
- Video language: English
- Subtitles file: `ep30-tick-bite/ep30-tick-bite-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Tick Bite: How to Remove a Tick Safely #Shorts`
- Description:
```
Found a tick? Grip it close to the skin with fine-tipped tweezers, pull straight up slowly and steadily, then clean the bite and your hands. Don't twist, squeeze, burn it, or use petroleum jelly.
Watch for weeks: a spreading rash, fever or aches means see a doctor and mention the tick bite.

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #FirstAid #TickBite #SketchClinic
```
- Tags: `tick bite, how to remove a tick, tick removal, first aid, tweezers, lyme disease, outdoor safety, health, sketch clinic, shorts`

### ep30-tick-bite — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep30-tick-bite/ep30-tick-bite-es.mp4`
- Video language: Spanish
- Subtitles file: `ep30-tick-bite/ep30-tick-bite-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `Picadura de garrapata: cómo quitarla con seguridad #Shorts`
- Description:
```
¿Encontraste una garrapata? Agárrala cerca de la piel con pinzas de punta fina, tira hacia arriba despacio y con firmeza, y limpia la picadura y tus manos. No la gires, aprietes ni quemes, ni uses vaselina.
Vigila durante semanas: si aparece un sarpullido que se extiende, fiebre o dolores, ve al médico y menciona la picadura.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #PrimerosAuxilios #Garrapata #SketchClinic
```
- Tags: `garrapata, picadura de garrapata, cómo quitar una garrapata, primeros auxilios, pinzas, enfermedad de Lyme, seguridad al aire libre, salud, sketch clinic, shorts`

### ep30-tick-bite — French  *(Phase 2 — only if the user asks)*
- File: `ep30-tick-bite/ep30-tick-bite-fr.mp4`
- Video language: French
- Subtitles file: `ep30-tick-bite/ep30-tick-bite-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Piqûre de tique : la retirer sans risque #Shorts`
- Description:
```
Une tique ? Saisis-la près de la peau avec une pince à pointes fines, tire droit vers le haut lentement et fermement, puis nettoie la piqûre et tes mains. Ne la tords pas, ne l'écrase pas, ne la brûle pas, pas de vaseline.
Surveille pendant des semaines : éruption qui s'étend, fièvre ou douleurs = consulte et mentionne la piqûre de tique.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #PremiersSecours #Tique #SketchClinic
```
- Tags: `tique, piqûre de tique, retirer une tique, premiers secours, pince à épiler, maladie de Lyme, sécurité en plein air, santé, sketch clinic, shorts`

### ep30-tick-bite — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep30-tick-bite/ep30-tick-bite-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep30-tick-bite/ep30-tick-bite-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `マダニの安全な取り方 #Shorts`
- Description:
```
マダニを見つけたら、先の細いピンセットで皮膚に近いところをつかみ、まっすぐ上にゆっくり引き抜き、刺された所と手を洗います。ひねる、つぶす、焼く、ワセリンを塗るのは避けましょう。
数週間は様子を見て、広がる発疹・発熱・体の痛みが出たら、マダニに刺されたことを伝えて受診を。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #応急手当 #マダニ #SketchClinic
```
- Tags: `マダニ, マダニ 取り方, ダニ 刺された, 応急手当, ピンセット, ライム病, アウトドア, 健康, sketch clinic, shorts`

### ep31-wrinkly-fingers — English
- File: `ep31-wrinkly-fingers/ep31-wrinkly-fingers-en.mp4`
- Video language: English
- Subtitles file: `ep31-wrinkly-fingers/ep31-wrinkly-fingers-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Do Fingers Wrinkle in Water? #Shorts`
- Description:
```
Why do your fingers get wrinkly in water? It's not skin swelling - your nerves narrow tiny blood vessels in your fingertips, pulling the skin into wrinkles. It may even improve grip on wet objects (scientists still debate this).
It's harmless and fades within minutes of drying. See a doctor if skin stays wrinkled, hurts, itches, or you notice numbness.

Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #Health #WrinklyFingers #SketchClinic
```
- Tags: `wrinkly fingers, why do fingers wrinkle in water, prune fingers, nervous system, blood vessels, body facts, skin, health, sketch clinic, shorts`

### ep31-wrinkly-fingers — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep31-wrinkly-fingers/ep31-wrinkly-fingers-es.mp4`
- Video language: Spanish
- Subtitles file: `ep31-wrinkly-fingers/ep31-wrinkly-fingers-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué se arrugan los dedos en el agua? #Shorts`
- Description:
```
¿Por qué se arrugan los dedos en el agua? No es que la piel se hinche: tus nervios estrechan vasos sanguíneos diminutos de las yemas y la piel se pliega. Quizá mejore el agarre de objetos mojados (los científicos aún lo debaten).
Es inofensivo y se quita a los pocos minutos de secarte. Ve al médico si la piel sigue arrugada, duele, pica o notas entumecimiento.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #Salud #DedosArrugados #SketchClinic
```
- Tags: `dedos arrugados, por qué se arrugan los dedos, dedos en el agua, sistema nervioso, vasos sanguíneos, curiosidades del cuerpo, piel, salud, sketch clinic, shorts`

### ep31-wrinkly-fingers — French  *(Phase 2 — only if the user asks)*
- File: `ep31-wrinkly-fingers/ep31-wrinkly-fingers-fr.mp4`
- Video language: French
- Subtitles file: `ep31-wrinkly-fingers/ep31-wrinkly-fingers-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi les doigts se plissent dans l'eau ? #Shorts`
- Description:
```
Pourquoi les doigts se plissent-ils dans l'eau ? Ce n'est pas la peau qui gonfle : tes nerfs resserrent de minuscules vaisseaux du bout des doigts et la peau se replie. Cela pourrait améliorer la prise sur les objets mouillés (les scientifiques en débattent).
C'est inoffensif et ça disparaît en quelques minutes une fois sec. Consulte si la peau reste plissée, fait mal, démange ou s'engourdit.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #Santé #DoigtsPlissés #SketchClinic
```
- Tags: `doigts plissés, pourquoi les doigts se plissent, doigts dans l'eau, système nerveux, vaisseaux sanguins, corps humain, peau, santé, sketch clinic, shorts`

### ep31-wrinkly-fingers — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep31-wrinkly-fingers/ep31-wrinkly-fingers-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep31-wrinkly-fingers/ep31-wrinkly-fingers-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `水で指がふやけるのはなぜ？ #Shorts`
- Description:
```
水につかると指がしわしわになるのはなぜ？ 皮ふが水を吸って膨らむのではなく、神経の働きで指先の細い血管が縮み、皮ふが引っ張られてしわになります。濡れた物をつかみやすくする効果があるかもしれません（科学者の間では議論中）。
無害で、乾けば数分で元に戻ります。しわが続く、痛い、かゆい、しびれがある場合は受診を。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #健康 #指のしわ #SketchClinic
```
- Tags: `指 ふやける, 指 しわしわ 水, 神経, 血管, 体の豆知識, 皮ふ, 健康, sketch clinic, shorts`

### ep32-motion-sickness — English
- File: `ep32-motion-sickness/ep32-motion-sickness-en.mp4`
- Video language: English
- Subtitles file: `ep32-motion-sickness/ep32-motion-sickness-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Do You Get Car Sick? Motion Sickness Explained #Shorts`
- Description:
```
Why do you feel sick in a car, boat or plane? Your inner ear senses movement while your eyes see a still car or a page - and those mixed signals confuse your brain, causing nausea, dizziness, sweating and headache.
What helps: look at the horizon, sit in the front seat or the middle of a boat, avoid reading or screens, get fresh air, keep still, eat light and skip alcohol. Ginger may help some people. A pharmacist can suggest motion sickness tablets to take before you travel. See a doctor if you feel this way when you're not travelling.

Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #Health #MotionSickness #SketchClinic
```
- Tags: `motion sickness, car sickness, sea sickness, why do i get car sick, inner ear, nausea, travel tips, health, sketch clinic, shorts`

### ep32-motion-sickness — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep32-motion-sickness/ep32-motion-sickness-es.mp4`
- Video language: Spanish
- Subtitles file: `ep32-motion-sickness/ep32-motion-sickness-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué te mareas en el coche? La cinetosis #Shorts`
- Description:
```
¿Por qué te mareas en coche, barco o avión? Tu oído interno nota el movimiento, pero tus ojos ven un coche quieto o una página. Esas señales opuestas confunden al cerebro y causan náuseas, mareo, sudor y dolor de cabeza.
Qué ayuda: mira al horizonte, siéntate delante o en el centro del barco, no leas ni mires pantallas, busca aire fresco, quédate quieto, come ligero y evita el alcohol. El jengibre ayuda a algunas personas. El farmacéutico puede recomendarte pastillas para tomar antes del viaje. Ve al médico si te sientes así sin estar viajando.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #Salud #Mareo #SketchClinic
```
- Tags: `cinetosis, mareo en el coche, mareo en barco, por qué me mareo, oído interno, náuseas, consejos de viaje, salud, sketch clinic, shorts`

### ep32-motion-sickness — French  *(Phase 2 — only if the user asks)*
- File: `ep32-motion-sickness/ep32-motion-sickness-fr.mp4`
- Video language: French
- Subtitles file: `ep32-motion-sickness/ep32-motion-sickness-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi a-t-on le mal des transports ? #Shorts`
- Description:
```
Pourquoi a-t-on la nausée en voiture, en bateau ou en avion ? L'oreille interne sent le mouvement, mais les yeux voient une voiture immobile ou une page. Ces signaux contraires troublent le cerveau : nausée, vertiges, sueurs, maux de tête.
Ce qui aide : regarder l'horizon, s'asseoir à l'avant ou au milieu du bateau, éviter de lire ou les écrans, prendre l'air, rester immobile, manger léger et éviter l'alcool. Le gingembre aide certaines personnes. Le pharmacien peut conseiller des comprimés à prendre avant le trajet. Consulte un médecin si ça t'arrive en dehors des trajets.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #Santé #MalDesTransports #SketchClinic
```
- Tags: `mal des transports, mal de voiture, mal de mer, pourquoi j'ai mal au cœur en voiture, oreille interne, nausée, conseils voyage, santé, sketch clinic, shorts`

### ep32-motion-sickness — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep32-motion-sickness/ep32-motion-sickness-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep32-motion-sickness/ep32-motion-sickness-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `乗り物酔いはなぜ起きる？原因と対策 #Shorts`
- Description:
```
車や船、飛行機で気分が悪くなるのはなぜ？ 内耳は揺れを感じているのに、目は止まった車内や本を見ているため、情報のズレに脳が混乱し、吐き気・めまい・冷や汗・頭痛などが起こります。
対策：遠くの景色を見る、前の席や船の中央に座る、本やスマホを見ない、新鮮な空気を吸う、なるべく動かない、食事は軽めに、お酒は控える。しょうがが効く人もいます。酔い止めは薬剤師に相談し、乗る前に飲みましょう。乗り物に乗っていない時にも症状があれば受診してください。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #健康 #乗り物酔い #SketchClinic
```
- Tags: `乗り物酔い, 車酔い, 船酔い, 酔い止め, 内耳, 吐き気, 旅行, 健康, sketch clinic, shorts`

### ep33-side-stitch — English
- File: `ep33-side-stitch/ep33-side-stitch-en.mp4`
- Video language: English
- Subtitles file: `ep33-side-stitch/ep33-side-stitch-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Do You Get a Side Stitch When Running? #Shorts`
- Description:
```
That sharp pain under your ribs when you run is a side stitch (exercise-related transient abdominal pain). The exact cause is unknown - one idea is irritation of the lining inside your belly. Big meals or sugary drinks before exercise make it more likely.
To ease it: slow down or walk, take slow deep breaths, press on the spot and stretch the opposite arm overhead. It should fade within minutes of stopping. Chest pain, breathlessness, or pain that won't go away? Get urgent medical help.

Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #Health #Running #SketchClinic
```
- Tags: `side stitch, stitch when running, side cramp, running tips, exercise, abdominal pain, fitness, health, sketch clinic, shorts`

### ep33-side-stitch — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep33-side-stitch/ep33-side-stitch-es.mp4`
- Video language: Spanish
- Subtitles file: `ep33-side-stitch/ep33-side-stitch-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué da flato al correr? #Shorts`
- Description:
```
Ese dolor agudo bajo las costillas al correr es el flato (dolor abdominal transitorio por ejercicio). La causa exacta se desconoce; una idea es que se irrita el revestimiento interno del abdomen. Comer mucho o tomar bebidas azucaradas antes del ejercicio lo hace más probable.
Para aliviarlo: baja el ritmo o camina, respira lento y hondo, presiona la zona y estira el brazo contrario hacia arriba. Debería pasar a los pocos minutos de parar. ¿Dolor en el pecho, falta de aire o dolor que no se va? Pide ayuda médica urgente.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #Salud #Correr #SketchClinic
```
- Tags: `flato, flato al correr, dolor de costado, correr, ejercicio, dolor abdominal, deporte, salud, sketch clinic, shorts`

### ep33-side-stitch — French  *(Phase 2 — only if the user asks)*
- File: `ep33-side-stitch/ep33-side-stitch-fr.mp4`
- Video language: French
- Subtitles file: `ep33-side-stitch/ep33-side-stitch-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi a-t-on un point de côté en courant ? #Shorts`
- Description:
```
Cette douleur vive sous les côtes en courant, c'est le point de côté (douleur abdominale transitoire liée à l'effort). La cause exacte est inconnue ; une piste est l'irritation de la membrane qui tapisse le ventre. Un gros repas ou des boissons sucrées avant l'effort le rendent plus probable.
Pour le soulager : ralentis ou marche, respire lentement et profondément, appuie sur la zone et étire le bras opposé au-dessus de la tête. Il doit passer quelques minutes après l'arrêt. Douleur thoracique, essoufflement ou douleur qui persiste ? Appelle les urgences.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #Santé #Course #SketchClinic
```
- Tags: `point de côté, point de côté course, douleur au côté, course à pied, sport, douleur abdominale, forme, santé, sketch clinic, shorts`

### ep33-side-stitch — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep33-side-stitch/ep33-side-stitch-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep33-side-stitch/ep33-side-stitch-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `走るとわき腹が痛くなるのはなぜ？ #Shorts`
- Description:
```
走ると肋骨の下がズキッと痛む「わき腹痛」。はっきりした原因は不明ですが、おなかの内側の膜が刺激されるという説があります。運動前の食べすぎや甘い飲み物で起こりやすくなります。
和らげるには、ペースを落とすか歩き、ゆっくり深呼吸。痛む所を押さえ、反対の腕を上に伸ばします。止まれば数分でおさまるはず。胸の痛み、息苦しさ、治まらない痛みがあれば、すぐに救急へ。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #健康 #ランニング #SketchClinic
```
- Tags: `わき腹痛, わき腹 痛い 走る, 横腹 痛い, ランニング, 運動, 腹痛, 健康, sketch clinic, shorts`

### ep34-dehydration — English
- File: `ep34-dehydration/ep34-dehydration-en.mp4`
- Video language: English
- Subtitles file: `ep34-dehydration/ep34-dehydration-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Are You Dehydrated? Signs and What to Do #Shorts`
- Description:
```
Dehydration means you're losing more fluid than you take in. Early signs: thirst, dry mouth, headache, feeling dizzy or tired, and dark yellow, strong-smelling pee or peeing less often. Pale straw-coloured pee is a good sign.
What to do: drink water through the day, in small sips if you feel sick, and more in heat or exercise. With vomiting or diarrhoea, an oral rehydration solution from a pharmacy also replaces lost salts. Babies and older people are most at risk. Get urgent help if someone is confused, very drowsy, has a racing heart, or hasn't peed all day.

Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #Health #FirstAid #SketchClinic
```
- Tags: `dehydration, dehydration signs, signs of dehydration, urine colour, drink water, oral rehydration solution, hydration, first aid, health, sketch clinic, shorts`

### ep34-dehydration — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep34-dehydration/ep34-dehydration-es.mp4`
- Video language: Spanish
- Subtitles file: `ep34-dehydration/ep34-dehydration-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Estás deshidratado? Señales y qué hacer #Shorts`
- Description:
```
La deshidratación significa que pierdes más líquido del que tomas. Primeras señales: sed, boca seca, dolor de cabeza, mareo o cansancio, y orina amarillo oscuro, con olor fuerte, o orinar menos. Una orina amarillo claro es buena señal.
Qué hacer: bebe agua a lo largo del día, a sorbos si tienes náuseas, y más con calor o ejercicio. Con vómitos o diarrea, un suero oral de farmacia repone también las sales. Bebés y personas mayores corren más riesgo. Pide ayuda urgente si alguien está confuso, muy somnoliento, tiene el corazón acelerado o no ha orinado en todo el día.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #Salud #PrimerosAuxilios #SketchClinic
```
- Tags: `deshidratación, señales de deshidratación, color de la orina, beber agua, suero oral, hidratación, primeros auxilios, salud, sketch clinic, shorts`

### ep34-dehydration — French  *(Phase 2 — only if the user asks)*
- File: `ep34-dehydration/ep34-dehydration-fr.mp4`
- Video language: French
- Subtitles file: `ep34-dehydration/ep34-dehydration-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Es-tu déshydraté ? Signes et que faire #Shorts`
- Description:
```
La déshydratation, c'est perdre plus de liquide qu'on n'en boit. Premiers signes : soif, bouche sèche, mal de tête, vertiges ou fatigue, et urine jaune foncé, à l'odeur forte, ou uriner moins souvent. Une urine jaune pâle est bon signe.
Que faire : bois de l'eau tout au long de la journée, par petites gorgées si tu as la nausée, et davantage avec la chaleur ou le sport. En cas de vomissements ou de diarrhée, une solution de réhydratation orale en pharmacie remplace aussi les sels. Bébés et personnes âgées sont les plus à risque. Appelle les urgences si la personne est confuse, très somnolente, a le cœur qui s'emballe ou n'a pas uriné de la journée.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #Santé #PremiersSecours #SketchClinic
```
- Tags: `déshydratation, signes de déshydratation, couleur de l'urine, boire de l'eau, soluté de réhydratation orale, hydratation, premiers secours, santé, sketch clinic, shorts`

### ep34-dehydration — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep34-dehydration/ep34-dehydration-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep34-dehydration/ep34-dehydration-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `それ、脱水かも？ サインと対処法 #Shorts`
- Description:
```
脱水とは、出ていく水分がとる水分より多い状態。初期のサインは、のどの渇き、口の渇き、頭痛、めまい、だるさ、そして濃い黄色やにおいの強い尿、尿の回数が減ること。薄い黄色の尿ならOKです。
対処法：1日を通して水を飲み、吐き気があれば少しずつ。暑い日や運動時は多めに。嘔吐や下痢のときは、薬局の経口補水液で失った塩分も補えます。赤ちゃんと高齢者は特に注意。意識がぼんやりする、ひどく眠そう、脈が速い、1日尿が出ないときは、すぐに救急へ。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #健康 #応急手当 #SketchClinic
```
- Tags: `脱水, 脱水症状, 脱水 サイン, 尿の色, 水分補給, 経口補水液, 熱中症対策, 応急手当, 健康, sketch clinic, shorts`

### ep35-black-eye — English
- File: `ep35-black-eye/ep35-black-eye-en.mp4`
- Video language: English
- Subtitles file: `ep35-black-eye/ep35-black-eye-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Got a Black Eye? What to Do + When to Worry #Shorts`
- Description:
```
A black eye is a bruise around the eye after a knock: blood leaking under the skin.
What to do: cool it soon with an ice pack or frozen peas wrapped in a cloth, about 20 minutes, a few times a day for the first 2 days. Don't press on the eye itself. Rest, keep your head raised, and take paracetamol for pain if needed. Swelling eases in a few days; the bruise turns purple, then green and yellow, and usually fades within 2 to 3 weeks.
Get urgent care if your vision changes (blurry, double or lost), there's blood in the coloured part of the eye, or you can't move the eye. After a head injury, call emergency services for bruising around both eyes, vomiting, a bad headache or drowsiness.

Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #Health #FirstAid #SketchClinic
```
- Tags: `black eye, black eye treatment, how to treat a black eye, bruised eye, eye injury, cold compress, head injury, first aid, health, sketch clinic, shorts`

### ep35-black-eye — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep35-black-eye/ep35-black-eye-es.mp4`
- Video language: Spanish
- Subtitles file: `ep35-black-eye/ep35-black-eye-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Ojo morado? Qué hacer y cuándo preocuparse #Shorts`
- Description:
```
Un ojo morado es un moratón alrededor del ojo tras un golpe: sangre que se filtra bajo la piel.
Qué hacer: enfríalo pronto con hielo o guisantes congelados envueltos en un paño, unos 20 minutos, varias veces al día durante los 2 primeros días. No presiones el ojo. Descansa, mantén la cabeza elevada y toma paracetamol para el dolor si hace falta. La hinchazón baja en unos días; el moratón se vuelve morado, luego verde y amarillo, y suele irse en 2 o 3 semanas.
Busca atención urgente si cambia tu visión (borrosa, doble o pérdida), hay sangre en la parte de color del ojo o no puedes moverlo. Tras un golpe en la cabeza, llama a emergencias si ambos ojos están morados, hay vómitos, dolor de cabeza fuerte o somnolencia.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #Salud #PrimerosAuxilios #SketchClinic
```
- Tags: `ojo morado, ojo morado tratamiento, golpe en el ojo, moratón, lesión ocular, compresa fría, golpe en la cabeza, primeros auxilios, salud, sketch clinic, shorts`

### ep35-black-eye — French  *(Phase 2 — only if the user asks)*
- File: `ep35-black-eye/ep35-black-eye-fr.mp4`
- Video language: French
- Subtitles file: `ep35-black-eye/ep35-black-eye-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Œil au beurre noir ? Que faire et quand s'inquiéter #Shorts`
- Description:
```
Un œil au beurre noir, c'est un bleu autour de l'œil après un coup : du sang sous la peau.
Que faire : refroidis vite avec de la glace ou des petits pois surgelés dans un linge, environ 20 minutes, plusieurs fois par jour pendant les 2 premiers jours. N'appuie pas sur l'œil. Repose-toi, garde la tête surélevée et prends du paracétamol si ça fait mal. Le gonflement diminue en quelques jours ; le bleu devient violet, puis vert et jaune, et part en général en 2 à 3 semaines.
Consulte en urgence si ta vue change (floue, double ou perdue), s'il y a du sang dans la partie colorée de l'œil ou si l'œil ne bouge plus. Après un choc à la tête, appelle les urgences en cas de bleus autour des deux yeux, vomissements, gros mal de tête ou somnolence.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #Santé #PremiersSecours #SketchClinic
```
- Tags: `œil au beurre noir, coquard, coup dans l'œil, bleu, blessure à l'œil, compresse froide, choc à la tête, premiers secours, santé, sketch clinic, shorts`

### ep35-black-eye — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep35-black-eye/ep35-black-eye-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep35-black-eye/ep35-black-eye-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `目のまわりのあざ、どうする？ 対処法と受診の目安 #Shorts`
- Description:
```
目のまわりのあざは、ぶつけたことで皮膚の下に血がにじんだ内出血です。
対処法：早めに保冷剤や冷凍の豆を布で包んで約20分冷やし、最初の2日間は1日に数回くり返します。目そのものは押さないで。安静にして頭を高くし、痛ければアセトアミノフェンなどの痛み止めを。腫れは数日でひき、あざは紫から緑、黄色へと変わって、ふつう2〜3週間で消えます。
見え方が変（ぼやける・二重に見える・見えない）、黒目に血がたまる、目が動かせないときはすぐ受診を。頭を打ったあとに両目のあざ、嘔吐、ひどい頭痛、強い眠気があれば、すぐに救急車を呼んでください。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #健康 #応急手当 #SketchClinic
```
- Tags: `目のあざ, 目の内出血, 目をぶつけた, 青あざ, 目のけが, 冷やす, 頭を打った, 応急手当, 健康, sketch clinic, shorts`

### ep36-seizure — English
- File: `ep36-seizure/ep36-seizure-en.mp4`
- Video language: English
- Subtitles file: `ep36-seizure/ep36-seizure-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Someone Having a Seizure? First Aid Steps (Do's and Don'ts) #Shorts`
- Description:
```
What to do if someone has a seizure: stay calm and stay with them. Most seizures stop on their own within a few minutes.
Keep them safe: move hard or sharp objects away, cushion their head, loosen anything tight around the neck, and note the time it started. Don't hold them down and never put anything in their mouth - they can't swallow their tongue. When the shaking stops, gently roll them onto their side (recovery position), check their breathing, and stay with them until they're fully awake.
Call emergency services if the seizure lasts more than 5 minutes, it's their first seizure, another one starts soon after, they're injured, they have trouble breathing, or it happened in water.

Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #Health #FirstAid #SketchClinic
```
- Tags: `seizure first aid, what to do during a seizure, epilepsy, seizure, convulsion, recovery position, first aid, emergency, health, sketch clinic, shorts`

### ep36-seizure — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep36-seizure/ep36-seizure-es.mp4`
- Video language: Spanish
- Subtitles file: `ep36-seizure/ep36-seizure-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Alguien tiene una convulsión? Primeros auxilios: qué hacer y qué no #Shorts`
- Description:
```
Qué hacer si alguien tiene una convulsión: mantén la calma y quédate a su lado. La mayoría paran solas en pocos minutos.
Protégela: aparta objetos duros o afilados, protege su cabeza con algo blando, afloja lo que apriete el cuello y mira la hora a la que empezó. No la sujetes y nunca le metas nada en la boca: no puede tragarse la lengua. Cuando paren las sacudidas, ponla de lado con cuidado (posición lateral de seguridad), comprueba que respira y quédate hasta que esté bien despierta.
Llama a emergencias si dura más de 5 minutos, es su primera convulsión, empieza otra poco después, se ha herido, le cuesta respirar o pasó en el agua.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #Salud #PrimerosAuxilios #SketchClinic
```
- Tags: `convulsión primeros auxilios, qué hacer en una convulsión, epilepsia, convulsión, crisis epiléptica, posición lateral de seguridad, primeros auxilios, emergencia, salud, sketch clinic, shorts`

### ep36-seizure — French  *(Phase 2 — only if the user asks)*
- File: `ep36-seizure/ep36-seizure-fr.mp4`
- Video language: French
- Subtitles file: `ep36-seizure/ep36-seizure-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Crise d'épilepsie : les bons gestes (à faire, à éviter) #Shorts`
- Description:
```
Que faire si quelqu'un fait une crise d'épilepsie : reste calme et reste avec lui. La plupart des crises s'arrêtent seules en quelques minutes.
Protège-le : éloigne les objets durs ou coupants, protège sa tête avec quelque chose de mou, desserre ce qui serre le cou et note l'heure du début. Ne le retiens pas et ne mets jamais rien dans sa bouche : il ne peut pas avaler sa langue. Quand les secousses s'arrêtent, mets-le doucement sur le côté (position latérale de sécurité), vérifie qu'il respire et reste jusqu'à ce qu'il soit bien réveillé.
Appelle les urgences si la crise dure plus de 5 minutes, si c'est sa première crise, si une autre commence peu après, s'il est blessé, s'il respire mal ou si c'est arrivé dans l'eau.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #Santé #PremiersSecours #SketchClinic
```
- Tags: `crise d'épilepsie, que faire crise épilepsie, épilepsie, convulsions, crise convulsive, position latérale de sécurité, premiers secours, urgence, santé, sketch clinic, shorts`

### ep36-seizure — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep36-seizure/ep36-seizure-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep36-seizure/ep36-seizure-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `けいれん発作を起こした人がいたら？ 応急手当とNG行動 #Shorts`
- Description:
```
けいれん発作を起こした人がいたら、落ち着いてそばにいてください。多くの発作は数分で自然に止まります。
安全を確保：硬い物やとがった物をどけ、頭の下にやわらかい物を入れ、首元をゆるめ、始まった時刻を確認します。体を押さえつけたり、口に物を入れたりしないで。舌をのみこむことはありません。けいれんが止まったら、そっと横向き（回復体位）に寝かせ、呼吸を確認し、意識がはっきりするまでそばにいてください。
発作が5分以上続く、初めての発作、すぐにくり返す、けがをした、呼吸が苦しそう、水中で起きた、といった場合は救急車（119）を呼んでください。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #健康 #応急手当 #SketchClinic
```
- Tags: `けいれん 応急手当, けいれん発作 対処, てんかん, けいれん, 発作, 回復体位, 応急手当, 救急, 健康, sketch clinic, shorts`

### ep37-concussion — English
- File: `ep37-concussion/ep37-concussion-en.mp4`
- Video language: English
- Subtitles file: `ep37-concussion/ep37-concussion-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Hit Your Head? Concussion Signs + When to Get Help #Shorts`
- Description:
```
A concussion is a brief brain injury caused by a knock or jolt to the head. You don't have to pass out to get one.
Signs to watch for: headache, dizziness, feeling sick, confusion, blurry vision or memory problems.
Call emergency services if they won't wake up, have a seizure, can't stay awake, struggle to speak, or have weak arms or legs. Go to the emergency department if they were knocked out even briefly, vomit, have a headache that keeps getting worse, act strangely, or take blood thinners.
Otherwise: rest, have an adult stay with them for the first 24 hours, use paracetamol for headaches, and avoid alcohol. No contact sport for at least 3 weeks, and don't drive until fully better. Most people recover within 2 weeks.

Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#Shorts #Health #FirstAid #SketchClinic
```
- Tags: `concussion, concussion symptoms, head injury, hit my head, head injury warning signs, when to go to the ER, brain injury, first aid, health, sketch clinic, shorts`

### ep37-concussion — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep37-concussion/ep37-concussion-es.mp4`
- Video language: Spanish
- Subtitles file: `ep37-concussion/ep37-concussion-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Golpe en la cabeza? Señales de conmoción cerebral #Shorts`
- Description:
```
Una conmoción cerebral es una lesión breve del cerebro por un golpe o sacudida en la cabeza. No hace falta desmayarse para tenerla.
Señales: dolor de cabeza, mareo, náuseas, confusión, visión borrosa o problemas de memoria.
Llama a emergencias si no despierta, tiene una convulsión, no puede mantenerse despierto, le cuesta hablar o tiene debilidad en brazos o piernas. Ve a urgencias si perdió el conocimiento aunque sea un momento, vomita, el dolor de cabeza empeora, se comporta raro o toma anticoagulantes.
Si no: descanso, que un adulto le acompañe las primeras 24 horas, paracetamol para el dolor de cabeza y nada de alcohol. Nada de deportes de contacto durante al menos 3 semanas y no conduzcas hasta estar bien. La mayoría se recupera en 2 semanas.

Solo con fines educativos; no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#Shorts #Salud #PrimerosAuxilios #SketchClinic
```
- Tags: `conmoción cerebral, síntomas de conmoción, golpe en la cabeza, traumatismo craneal, señales de alarma, cuándo ir a urgencias, lesión cerebral, primeros auxilios, salud, sketch clinic, shorts`

### ep37-concussion — French  *(Phase 2 — only if the user asks)*
- File: `ep37-concussion/ep37-concussion-fr.mp4`
- Video language: French
- Subtitles file: `ep37-concussion/ep37-concussion-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Choc à la tête ? Les signes d'une commotion #Shorts`
- Description:
```
Une commotion cérébrale est une lésion brève du cerveau causée par un coup ou une secousse à la tête. Pas besoin de perdre connaissance pour en avoir une.
Les signes : mal de tête, vertiges, nausées, confusion, vue floue ou trous de mémoire.
Appelle les urgences s'il ne se réveille pas, fait une crise convulsive, n'arrive pas à rester éveillé, a du mal à parler ou les bras ou jambes faibles. Va aux urgences s'il a perdu connaissance, même brièvement, vomit, a un mal de tête qui empire, se comporte bizarrement ou prend des anticoagulants.
Sinon : repos, un adulte reste avec lui les 24 premières heures, du paracétamol pour le mal de tête, et pas d'alcool. Pas de sport de contact pendant au moins 3 semaines, et ne conduis pas avant d'aller mieux. La plupart guérissent en 2 semaines.

À but éducatif uniquement — pas un avis médical. Si tu as des symptômes, consulte un professionnel de santé.

#Shorts #Santé #PremiersSecours #SketchClinic
```
- Tags: `commotion cérébrale, symptômes commotion, choc à la tête, traumatisme crânien, signes d'alerte, quand aller aux urgences, blessure au cerveau, premiers secours, santé, sketch clinic, shorts`

### ep37-concussion — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep37-concussion/ep37-concussion-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep37-concussion/ep37-concussion-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `頭を打った？ 脳しんとうのサインと受診の目安 #Shorts`
- Description:
```
脳しんとうは、頭への打撲や強い揺れによる一時的な脳のけがです。気を失わなくても起こります。
注意するサイン：頭痛、めまい、吐き気、混乱、かすみ目、もの忘れ。
意識が戻らない、けいれん、起きていられない、話しにくい、手足に力が入らないときはすぐ救急車を。少しでも気を失った、吐いた、頭痛が悪化する、様子がおかしい、血液をサラサラにする薬を飲んでいる場合は救急外来へ。
それ以外は安静に。最初の24時間は大人がそばにいて、頭痛にはアセトアミノフェン、お酒は控えて。接触スポーツは少なくとも3週間休み、すっかり治るまで運転しないで。多くは2週間ほどで回復します。

教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#Shorts #健康 #応急手当 #SketchClinic
```
- Tags: `脳しんとう, 脳震盪 症状, 頭を打った, 頭部外傷, 危険なサイン, 受診の目安, 脳のけが, 応急手当, 健康, sketch clinic, shorts`

### ep38-eye-floaters — English
- File: `ep38-eye-floaters/ep38-eye-floaters-en.mp4`
- Video language: English
- Subtitles file: `ep38-eye-floaters/ep38-eye-floaters-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `What Are Those Things Floating in Your Eye? (They Have a Name) #Shorts`
- Description:
```
Those specks and squiggles are floaters (muscae volitantes): tiny clumps in the eye's vitreous gel casting shadows on the retina.
Very common, more so with age, and usually harmless.
A sudden shower of new floaters, flashes of light or a dark curtain? Get eye care the same day.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#floaters #eyes #eyehealth #science #shorts
```
- Tags: `eye floaters, floaters in vision, muscae volitantes, vitreous, why do I see floaters, retinal detachment signs, flashes of light, eye health, health facts, sketch clinic`

### ep38-eye-floaters — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep38-eye-floaters/ep38-eye-floaters-es.mp4`
- Video language: Spanish
- Subtitles file: `ep38-eye-floaters/ep38-eye-floaters-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Qué son esas manchas que flotan en tus ojos? (Tienen nombre) #Shorts`
- Description:
```
Esos puntitos y hilos son moscas volantes (muscae volitantes): grumos del gel del ojo que proyectan sombras en la retina.
Son muy comunes, más con la edad, y suelen ser inofensivas.
¿Una lluvia repentina de manchas, destellos o una cortina oscura? Ve al oftalmólogo ese mismo día.
Solo con fines educativos, no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#moscasvolantes #ojos #saludvisual #ciencia #shorts
```
- Tags: `moscas volantes, manchas en la vista, muscae volitantes, humor vítreo, por qué veo manchas flotantes, desprendimiento de retina, destellos de luz, salud visual, salud, sketch clinic`

### ep38-eye-floaters — French  *(Phase 2 — only if the user asks)*
- File: `ep38-eye-floaters/ep38-eye-floaters-fr.mp4`
- Video language: French
- Subtitles file: `ep38-eye-floaters/ep38-eye-floaters-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `C'est quoi ces taches qui flottent dans tes yeux ? #Shorts`
- Description:
```
Ces points et filaments, ce sont des corps flottants (mouches volantes) : de petits amas dans le vitré qui projettent des ombres sur la rétine.
Très fréquents, surtout avec l'âge, et généralement bénins.
Une pluie soudaine de taches, des éclairs ou un rideau sombre ? Consulte un ophtalmo le jour même.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#mouchesvolantes #yeux #santé #science #shorts
```
- Tags: `mouches volantes, corps flottants, taches dans les yeux, muscae volitantes, vitré, décollement de rétine, éclairs lumineux, santé des yeux, santé, sketch clinic`

### ep38-eye-floaters — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep38-eye-floaters/ep38-eye-floaters-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep38-eye-floaters/ep38-eye-floaters-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `目の前をふわふわ漂うものの正体は？名前は「飛蚊症」 #Shorts`
- Description:
```
視界の点や糸くずは「飛蚊症」。目の中のゼリー（硝子体）の濁りが網膜に影を落としています。
とてもよくある現象で、年齢とともに増えがち。多くは無害です。
急に大量に増えた、光が走る、黒い影が覆う時はその日のうちに眼科へ。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#飛蚊症 #目の健康 #雑学 #健康 #shorts
```
- Tags: `飛蚊症, 目の前のふわふわ, 硝子体, 網膜剥離, 網膜裂孔, 光視症, 目の健康, 健康 雑学, 医療 解説, スケッチクリニック`

### ep39-funny-bone — English
- File: `ep39-funny-bone/ep39-funny-bone-en.mp4`
- Video language: English
- Subtitles file: `ep39-funny-bone/ep39-funny-bone-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Does Hitting Your Funny Bone Feel So Weird? #Shorts`
- Description:
```
Your funny bone isn't a bone: it's the ulnar nerve, sitting in a shallow groove at the elbow under just skin and fat.
A bump squeezes it against the bone, so you feel a zap in your ring and little fingers.
If those fingers often stay numb or tingly, see a doctor.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#funnybone #ulnarnerve #nerves #science #shorts
```
- Tags: `funny bone, hit funny bone, why does hitting your funny bone hurt, ulnar nerve, elbow tingling, ring and little finger, humerus, nerves, health facts, sketch clinic`

### ep39-funny-bone — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep39-funny-bone/ep39-funny-bone-es.mp4`
- Video language: Spanish
- Subtitles file: `ep39-funny-bone/ep39-funny-bone-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué duele tan raro el «hueso de la risa»? #Shorts`
- Description:
```
El “hueso de la risa” no es un hueso: es el nervio cubital, que pasa por el codo cubierto solo por piel y grasa.
Un golpe lo aprieta contra el hueso y sientes un calambrazo hasta el anular y el meñique.
Si esos dedos se quedan dormidos a menudo, consulta al médico.
Solo con fines educativos, no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#huesodelarisa #nerviocubital #codo #ciencia #shorts
```
- Tags: `hueso de la risa, golpe en el codo, calambre en el codo, nervio cubital, hormigueo en los dedos, anular y meñique, húmero, nervios, salud, sketch clinic`

### ep39-funny-bone — French  *(Phase 2 — only if the user asks)*
- File: `ep39-funny-bone/ep39-funny-bone-fr.mp4`
- Video language: French
- Subtitles file: `ep39-funny-bone/ep39-funny-bone-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi un coup au coude fait si bizarre ? (Pas un os !) #Shorts`
- Description:
```
Ce qui fait « zap » n'est pas un os : c'est le nerf ulnaire, juste sous la peau au niveau du coude.
Un choc l'écrase contre l'os et la décharge file jusqu'à l'annulaire et l'auriculaire.
Si ces doigts restent souvent engourdis, consulte un médecin.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#coude #nerfulnaire #nerfs #science #shorts
```
- Tags: `coup au coude, décharge électrique coude, nerf ulnaire, nerf cubital, funny bone, fourmillements doigts, annulaire auriculaire, nerfs, santé, sketch clinic`

### ep39-funny-bone — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep39-funny-bone/ep39-funny-bone-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep39-funny-bone/ep39-funny-bone-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `肘をぶつけるとビリッ！その正体は骨じゃない #Shorts`
- Description:
```
肘のビリッの正体は「尺骨神経」。肘では皮膚と脂肪のすぐ下を通っています。
ぶつけると神経が骨に押しつけられ、薬指と小指までジーンと響きます。
小指側のしびれが続く・よく起こる場合は受診を。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#肘 #尺骨神経 #雑学 #健康 #shorts
```
- Tags: `肘 ビリッ, 肘をぶつける, 尺骨神経, 肘 しびれ, 小指 しびれ, funny bone, 神経, 健康 雑学, 医療 解説, スケッチクリニック`

### ep40-seeing-stars — English
- File: `ep40-seeing-stars/ep40-seeing-stars-en.mp4`
- Video language: English
- Subtitles file: `ep40-seeing-stars/ep40-seeing-stars-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why You See Stars When You Rub Your Eyes (They Have a Name) #Shorts`
- Description:
```
Those sparkles when you rub your eyes have a name: phosphenes.
Pressure on the eyeball stimulates retinal cells, and your brain reads the signal as light.
Rub gently. Flashes that appear on their own, with new floaters or a shadow over your vision, need urgent care.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#phosphenes #eyes #science #health #Shorts
```
- Tags: `phosphenes, seeing stars, rubbing eyes, why do I see stars, retina, optic nerve, eye facts, flashes of light, floaters, health facts, sketch clinic`

### ep40-seeing-stars — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep40-seeing-stars/ep40-seeing-stars-es.mp4`
- Video language: Spanish
- Subtitles file: `ep40-seeing-stars/ep40-seeing-stars-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué ves estrellitas al frotarte los ojos? (Tienen nombre) #Shorts`
- Description:
```
Esos destellos al frotarte los ojos tienen nombre: fosfenos.
La presión sobre el ojo estimula las células de la retina y el cerebro lo interpreta como luz.
Frota con suavidad. Si ves destellos sin motivo, nuevas moscas volantes o una sombra en la vista, acude al médico con urgencia.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#fosfenos #ojos #ciencia #salud #Shorts
```
- Tags: `fosfenos, ver estrellitas, frotarse los ojos, por qué veo luces, retina, nervio óptico, destellos de luz, moscas volantes, salud ocular, curiosidades, sketch clinic`

### ep40-seeing-stars — French  *(Phase 2 — only if the user asks)*
- File: `ep40-seeing-stars/ep40-seeing-stars-fr.mp4`
- Video language: French
- Subtitles file: `ep40-seeing-stars/ep40-seeing-stars-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi voit-on des étoiles en se frottant les yeux ? #Shorts`
- Description:
```
Ces étincelles quand on se frotte les yeux ont un nom : les phosphènes.
La pression sur l'œil stimule les cellules de la rétine, et le cerveau lit ce signal comme de la lumière.
Frotte doucement. Des éclairs spontanés, de nouveaux corps flottants ou une ombre sur la vue imposent de consulter en urgence.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#phosphènes #yeux #science #santé #Shorts
```
- Tags: `phosphènes, voir des étoiles, se frotter les yeux, pourquoi je vois des étoiles, rétine, nerf optique, éclairs lumineux, corps flottants, santé des yeux, le saviez-vous, sketch clinic`

### ep40-seeing-stars — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep40-seeing-stars/ep40-seeing-stars-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep40-seeing-stars/ep40-seeing-stars-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `目をこすると光が見えるのはなぜ？名前があります #Shorts`
- Description:
```
目をこすると見えるキラキラには「眼内閃光（フォスフェン）」という名前があります。
眼球への圧力で網膜の細胞が刺激され、脳がそれを光と判断します。
こするならやさしく。突然光が走る・飛蚊症が急に増えた・視界に影がある時はすぐ眼科へ。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#眼内閃光 #目 #雑学 #健康 #Shorts
```
- Tags: `眼内閃光, フォスフェン, 目をこする, 目 光が見える, 網膜, 視神経, 光視症, 飛蚊症, 目の雑学, 健康 雑学, sketch clinic`

### ep41-recorded-voice — English
- File: `ep41-recorded-voice/ep41-recorded-voice-en.mp4`
- Video language: English
- Subtitles file: `ep41-recorded-voice/ep41-recorded-voice-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Does Your Voice Sound Weird on Recordings? #Shorts`
- Description:
```
When you talk, you hear your voice through the air AND through vibrations in your skull bones.
Bone conduction boosts low tones, so you sound deeper to yourself. A recording only captures the air version — the voice everyone else hears.
The more you hear it, the more normal it sounds.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#voice #hearing #science #bodyfacts #Shorts
```
- Tags: `recorded voice, why does my voice sound weird, voice on recording, bone conduction, hearing, inner ear, voice confrontation, science facts, body facts, sketch clinic`

### ep41-recorded-voice — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep41-recorded-voice/ep41-recorded-voice-es.mp4`
- Video language: Spanish
- Subtitles file: `ep41-recorded-voice/ep41-recorded-voice-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué tu voz suena rara cuando la grabas? #Shorts`
- Description:
```
Al hablar, oyes tu voz por el aire Y por las vibraciones de los huesos del cráneo.
Los huesos transmiten bien los tonos graves, así que te oyes más grave. La grabación solo capta la versión del aire: la que oyen los demás.
Cuanto más la escuchas, más normal te suena.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#voz #oído #ciencia #curiosidades #Shorts
```
- Tags: `voz grabada, por qué mi voz suena rara, escuchar mi voz, conducción ósea, oído, oído interno, curiosidades del cuerpo, ciencia, salud, sketch clinic`

### ep41-recorded-voice — French  *(Phase 2 — only if the user asks)*
- File: `ep41-recorded-voice/ep41-recorded-voice-fr.mp4`
- Video language: French
- Subtitles file: `ep41-recorded-voice/ep41-recorded-voice-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi ta voix sonne bizarre quand tu l'enregistres ? #Shorts`
- Description:
```
Quand tu parles, tu entends ta voix par l'air ET par les vibrations des os du crâne.
Les os transmettent bien les sons graves : ta voix te semble plus grave. L'enregistrement ne capte que le son transmis par l'air, celui qu'entendent les autres.
Plus tu l'écoutes, plus elle te semble normale.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#voix #audition #science #lesaviezvous #Shorts
```
- Tags: `voix enregistrée, pourquoi ma voix est bizarre, entendre sa voix, conduction osseuse, audition, oreille interne, le saviez-vous, science, corps humain, sketch clinic`

### ep41-recorded-voice — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep41-recorded-voice/ep41-recorded-voice-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep41-recorded-voice/ep41-recorded-voice-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `録音した自分の声が変に聞こえるのはなぜ？ #Shorts`
- Description:
```
話す時、自分の声は「空気」と「頭の骨の振動（骨伝導）」の2つのルートで耳に届きます。
骨伝導は低い音を伝えやすいので、自分では低く厚く聞こえます。録音は空気を伝わる声だけ、つまり周りの人が聞いている声です。
聞くうちに、だんだん慣れていきます。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#骨伝導 #声 #雑学 #科学 #Shorts
```
- Tags: `録音 自分の声, 自分の声 変, 声 違和感, 骨伝導, 聴覚, 内耳, 体の雑学, 科学, 雑学, sketch clinic`

### ep42-butterflies — English
- File: `ep42-butterflies/ep42-butterflies-en.mp4`
- Video language: English
- Subtitles file: `ep42-butterflies/ep42-butterflies-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Do You Get Butterflies When You're Nervous? #Shorts`
- Description:
```
Those butterflies are your fight-or-flight response: adrenaline rises and blood is sent away from your gut to your muscles.
Digestion slows, and your gut's own nerve network — the “second brain,” linked to the brain by the vagus nerve — feels it.
It's normal and it passes; slow, deep breaths can help. See a doctor if stomach symptoms are frequent or disrupt daily life.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#butterflies #gutbrain #stress #health #Shorts
```
- Tags: `butterflies in stomach, nervous stomach, why do I get butterflies, fight or flight, adrenaline, gut brain connection, second brain, vagus nerve, anxiety stomach, body facts, sketch clinic`

### ep42-butterflies — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep42-butterflies/ep42-butterflies-es.mp4`
- Video language: Spanish
- Subtitles file: `ep42-butterflies/ep42-butterflies-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué sientes mariposas en el estómago? #Shorts`
- Description:
```
Las mariposas son tu respuesta de lucha o huida: sube la adrenalina y la sangre se desvía del intestino a los músculos.
La digestión se frena, y la red de nervios del intestino —el “segundo cerebro”, unido al cerebro por el nervio vago— lo nota.
Es normal y se pasa; respirar lento ayuda. Consulta si las molestias son frecuentes o afectan tu vida diaria.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#mariposas #estrés #intestino #salud #Shorts
```
- Tags: `mariposas en el estómago, nervios en el estómago, por qué siento mariposas, lucha o huida, adrenalina, eje intestino cerebro, segundo cerebro, nervio vago, estrés, salud, sketch clinic`

### ep42-butterflies — French  *(Phase 2 — only if the user asks)*
- File: `ep42-butterflies/ep42-butterflies-fr.mp4`
- Video language: French
- Subtitles file: `ep42-butterflies/ep42-butterflies-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi a-t-on des papillons dans le ventre ? #Shorts`
- Description:
```
Les papillons, c'est la réaction de combat ou fuite : l'adrénaline monte et le sang quitte le ventre pour les muscles.
La digestion ralentit, et le réseau de nerfs de l'intestin, le « deuxième cerveau » relié au cerveau par le nerf vague, le ressent.
C'est normal et ça passe ; respirer lentement aide. Consulte si les troubles sont fréquents ou gênent ton quotidien.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#papillons #stress #intestin #santé #Shorts
```
- Tags: `papillons dans le ventre, ventre noué, stress ventre, combat ou fuite, adrénaline, axe intestin cerveau, deuxième cerveau, nerf vague, trac, santé, sketch clinic`

### ep42-butterflies — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep42-butterflies/ep42-butterflies-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep42-butterflies/ep42-butterflies-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `緊張するとお腹がソワソワするのはなぜ？ #Shorts`
- Description:
```
緊張でお腹がソワソワするのは「闘争・逃走反応」。アドレナリンが出て、血液が胃腸から筋肉へ回されます。
消化がゆっくりになり、腸の神経網＝「第二の脳」が迷走神経を通じて脳とやりとりします。
正常な反応で、すぐおさまります。ゆっくり深呼吸を。お腹の症状がしょっちゅう起こり生活に支障が出るなら受診を。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#緊張 #腸脳相関 #ストレス #雑学 #Shorts
```
- Tags: `緊張 お腹, お腹 ソワソワ, 緊張 腹痛, 闘争逃走反応, アドレナリン, 腸脳相関, 第二の脳, 迷走神経, ストレス, 体の雑学, sketch clinic`

### ep43-spicy-food — English
- File: `ep43-spicy-food/ep43-spicy-food-en.mp4`
- Video language: English
- Subtitles file: `ep43-spicy-food/ep43-spicy-food-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `What Really Happens When You Eat Spicy Food? #Shorts`
- Description:
```
Chili heat isn't a taste — it's a pain signal. Capsaicin latches onto TRPV1, a nerve sensor that normally detects painful heat, so your brain gets a false "HOT!" alarm.
Your body tries to cool down (sweat, red face, runny nose, watery eyes), and scientists think endorphins may be part of why some people love the burn.
Water barely helps because capsaicin is oily; milk or yogurt helps wash it away. After an extreme chili challenge, get urgent help for chest pain, trouble breathing or nonstop vomiting.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#spicyfood #capsaicin #bodyfacts #health #Shorts
```
- Tags: `spicy food, what happens when you eat spicy food, capsaicin, TRPV1, why is spicy food hot, chili pepper, milk vs water spicy, endorphins, body facts, sketch clinic`

### ep43-spicy-food — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep43-spicy-food/ep43-spicy-food-es.mp4`
- Video language: Spanish
- Subtitles file: `ep43-spicy-food/ep43-spicy-food-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Qué pasa de verdad cuando comes picante? #Shorts`
- Description:
```
El picante no es un sabor: es una señal de dolor. La capsaicina se une a un sensor de los nervios que detecta el calor que duele, y tu cerebro recibe una falsa alarma de "¡QUEMA!".
Tu cuerpo intenta enfriarse (sudor, cara roja, nariz que gotea, ojos llorosos), y se cree que las endorfinas explican en parte por qué a algunos les encanta.
El agua casi no ayuda porque la capsaicina es grasa; la leche o el yogur ayudan. Tras un reto picante extremo, busca ayuda urgente si hay dolor en el pecho, falta de aire o vómitos sin parar.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#picante #capsaicina #cuerpohumano #salud #Shorts
```
- Tags: `comida picante, qué pasa cuando comes picante, capsaicina, por qué pica el chile, chile, leche o agua picante, endorfinas, curiosidades del cuerpo, salud, sketch clinic`

### ep43-spicy-food — French  *(Phase 2 — only if the user asks)*
- File: `ep43-spicy-food/ep43-spicy-food-fr.mp4`
- Video language: French
- Subtitles file: `ep43-spicy-food/ep43-spicy-food-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Que se passe-t-il vraiment quand on mange épicé ? #Shorts`
- Description:
```
Le piquant n'est pas un goût : c'est un signal de douleur. La capsaïcine se fixe sur un capteur nerveux qui détecte la chaleur douloureuse, et ton cerveau reçoit une fausse alerte « ça brûle ! ».
Ton corps essaie de se refroidir (sueur, visage rouge, nez qui coule, yeux qui pleurent), et les scientifiques pensent que les endorphines expliquent en partie pourquoi on adore ça.
L'eau aide peu car la capsaïcine est huileuse ; le lait ou le yaourt aident. Après un défi piment extrême, appelle les urgences en cas de douleur à la poitrine, de souffle court ou de vomissements sans fin.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#piment #capsaïcine #corpshumain #santé #Shorts
```
- Tags: `nourriture épicée, que se passe-t-il quand on mange épicé, capsaïcine, pourquoi le piment brûle, piment, lait ou eau piment, endorphines, corps humain, santé, sketch clinic`

### ep43-spicy-food — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep43-spicy-food/ep43-spicy-food-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep43-spicy-food/ep43-spicy-food-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `辛いものを食べると体で何が起きてる？ #Shorts`
- Description:
```
辛さは味ではなく「痛み」の信号。カプサイシンが、本来はやけどするような熱を感じる神経のセンサー（TRPV1）にくっつき、脳に「熱い！」というニセの警報が届きます。
体は冷まそうとして汗・赤い顔・鼻水・涙が出ます。痛みでエンドルフィンが出ることが、やみつきになる理由の一つと考えられています。
カプサイシンは油に溶けるので水はあまり効かず、牛乳やヨーグルトがおすすめ。激辛チャレンジの後、胸の痛み・息苦しさ・止まらない嘔吐があればすぐに救急へ。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#辛いもの #カプサイシン #体の雑学 #健康 #Shorts
```
- Tags: `辛いもの, 辛い 理由, カプサイシン, TRPV1, 唐辛子, 辛い 牛乳, エンドルフィン, 激辛, 体の雑学, sketch clinic`

### ep44-hypnic-jerk — English
- File: `ep44-hypnic-jerk/ep44-hypnic-jerk-en.mp4`
- Video language: English
- Subtitles file: `ep44-hypnic-jerk/ep44-hypnic-jerk-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Do You Jerk Awake When Falling Asleep? (It Has a Name) #Shorts`
- Description:
```
That sudden jolt as you drift off is called a hypnic jerk, or sleep start, and most people get them now and then.
As you fall asleep your muscles relax; scientists think the brain may misread that as falling and fire a sudden jolt. Caffeine, stress, being overtired and late workouts make them more likely.
They're harmless. Less caffeine late in the day and a regular bedtime can help. See a doctor if they keep you from sleeping, happen during the day, or come with tongue biting or confusion.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#hypnicjerk #sleep #bodyfacts #health #Shorts
```
- Tags: `hypnic jerk, sleep start, why do I jerk awake, falling feeling sleep, jerking when falling asleep, sleep twitch, sleep facts, body facts, health, sketch clinic`

### ep44-hypnic-jerk — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep44-hypnic-jerk/ep44-hypnic-jerk-es.mp4`
- Video language: Spanish
- Subtitles file: `ep44-hypnic-jerk/ep44-hypnic-jerk-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué das un sacudón al dormirte? (Tiene nombre) #Shorts`
- Description:
```
Ese sacudón justo al quedarte dormido se llama sacudida hípnica o mioclonía del sueño, y a casi todos nos pasa a veces.
Al dormirte, tus músculos se relajan; los científicos creen que el cerebro puede confundirlo con una caída y lanza una sacudida. La cafeína, el estrés, el cansancio y el ejercicio por la noche las hacen más probables.
Son inofensivas. Menos cafeína por la tarde y un horario fijo para dormir pueden ayudar. Consulta al médico si no te dejan dormir, ocurren de día o vienen con mordedura de lengua o confusión.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#sueño #sacudidahipnica #cuerpohumano #salud #Shorts
```
- Tags: `sacudida hípnica, mioclonía del sueño, por qué me sacudo al dormir, sensación de caída al dormir, espasmo al dormir, sueño, curiosidades del cuerpo, salud, dormir, sketch clinic`

### ep44-hypnic-jerk — French  *(Phase 2 — only if the user asks)*
- File: `ep44-hypnic-jerk/ep44-hypnic-jerk-fr.mp4`
- Video language: French
- Subtitles file: `ep44-hypnic-jerk/ep44-hypnic-jerk-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi on sursaute en s'endormant ? (Ça a un nom) #Shorts`
- Description:
```
Ce sursaut au moment de s'endormir s'appelle une secousse hypnique, ou sursaut d'endormissement, et presque tout le monde en a parfois.
Quand tu t'endors, tes muscles se relâchent ; les scientifiques pensent que le cerveau peut prendre ça pour une chute et déclenche une secousse. La caféine, le stress, la fatigue et le sport tard le soir les rendent plus fréquentes.
C'est sans danger. Moins de caféine l'après-midi et un coucher régulier peuvent aider. Consulte un médecin si elles t'empêchent de dormir, arrivent en journée, ou avec morsure de langue ou confusion.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#sommeil #secoussehypnique #corpshumain #santé #Shorts
```
- Tags: `secousse hypnique, sursaut d'endormissement, pourquoi je sursaute en m'endormant, sensation de chute, myoclonie d'endormissement, sommeil, corps humain, santé, dormir, sketch clinic`

### ep44-hypnic-jerk — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep44-hypnic-jerk/ep44-hypnic-jerk-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep44-hypnic-jerk/ep44-hypnic-jerk-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `寝る瞬間ビクッとするのはなぜ？（名前があります） #Shorts`
- Description:
```
眠りに落ちる瞬間のビクッは「ジャーキング」（入眠時ミオクローヌス）。多くの人が経験します。
眠りに入ると筋肉がゆるみ、脳がそれを「落ちている」と勘違いして体をビクッとさせるという説があります。カフェイン、ストレス、寝不足、夜遅くの運動で起こりやすくなります。
無害なので心配はいりません。夕方からのカフェインを控え、寝る時間をそろえると良いでしょう。眠れないほど続く、日中にも起こる、舌をかむ・意識が混乱する場合は受診を。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#ジャーキング #睡眠 #体の雑学 #健康 #Shorts
```
- Tags: `ジャーキング, 入眠時ミオクローヌス, 寝る時 ビクッ, 寝る瞬間 びくっとする, 落ちる感覚, 睡眠, 体の雑学, 健康, 睡眠の豆知識, sketch clinic`

### ep45-neck-cracking — English
- File: `ep45-neck-cracking/ep45-neck-cracking-en.mp4`
- Video language: English
- Subtitles file: `ep45-neck-cracking/ep45-neck-cracking-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `What Really Happens When You Crack Your Neck? #Shorts`
- Description:
```
That crack isn't bones snapping back into place. It comes from the small facet joints between your vertebrae, which are filled with fluid.
When you stretch the joint, the pressure drops and a gas bubble forms with a pop. That's why you can't crack it again right away. Scientists think the relief comes mostly from the stretch easing tight muscles.
Gentle, occasional cracking is usually harmless, but never force or jerk your neck: rarely, that can injure an artery in the neck. Get emergency help if a neck crack is followed by a sudden severe headache, dizziness, trouble seeing or speaking, or weakness. See a doctor if cracking comes with pain, swelling or stiffness that doesn't go away.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#neckcracking #spine #bodyfacts #health #Shorts
```
- Tags: `neck cracking, crack your neck, is cracking your neck bad, why does my neck crack, back cracking, facet joints, joint popping, body facts, health, sketch clinic`

### ep45-neck-cracking — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep45-neck-cracking/ep45-neck-cracking-es.mp4`
- Video language: Spanish
- Subtitles file: `ep45-neck-cracking/ep45-neck-cracking-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Qué pasa de verdad al crujirte el cuello? #Shorts`
- Description:
```
Ese crujido no son huesos volviendo a su sitio. Viene de las pequeñas articulaciones facetarias entre tus vértebras, llenas de líquido.
Al estirar la articulación, baja la presión y se forma una burbuja de gas con un crac. Por eso no puedes volver a crujirlo enseguida. Los científicos creen que el alivio viene sobre todo del estiramiento, que relaja los músculos tensos.
Crujirlo de vez en cuando y con suavidad suele ser inofensivo, pero nunca fuerces ni sacudas el cuello: rara vez puede dañar una arteria. Pide ayuda urgente si después aparece un dolor de cabeza fuerte y repentino, mareo, problemas para ver o hablar, o debilidad. Consulta al médico si el crujido viene con dolor, hinchazón o rigidez que no se va.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#cuello #columna #cuerpohumano #salud #Shorts
```
- Tags: `crujir el cuello, tronar el cuello, es malo crujirse el cuello, por qué me cruje el cuello, crujir la espalda, articulaciones facetarias, columna vertebral, curiosidades del cuerpo, salud, sketch clinic`

### ep45-neck-cracking — French  *(Phase 2 — only if the user asks)*
- File: `ep45-neck-cracking/ep45-neck-cracking-fr.mp4`
- Video language: French
- Subtitles file: `ep45-neck-cracking/ep45-neck-cracking-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Que se passe-t-il vraiment quand on fait craquer son cou ? #Shorts`
- Description:
```
Ce craquement, ce ne sont pas des os qui se remettent en place. Il vient des petites articulations facettaires entre tes vertèbres, remplies de liquide.
Quand on étire l'articulation, la pression chute et une bulle de gaz se forme avec un crac. C'est pour ça qu'on ne peut pas recommencer tout de suite. Les scientifiques pensent que le soulagement vient surtout de l'étirement qui détend les muscles.
Craquer doucement de temps en temps est généralement sans danger, mais ne force jamais ton cou : rarement, ça peut léser une artère du cou. Appelle les secours si ça est suivi d'un mal de tête soudain et intense, de vertiges, de troubles de la vue ou de la parole, ou d'une faiblesse. Consulte un médecin si le craquement s'accompagne d'une douleur, d'un gonflement ou d'une raideur qui persiste.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#cou #colonne #corpshumain #santé #Shorts
```
- Tags: `craquer le cou, faire craquer son cou, est-ce dangereux de craquer son cou, pourquoi mon cou craque, craquer le dos, articulations facettaires, colonne vertébrale, corps humain, santé, sketch clinic`

### ep45-neck-cracking — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep45-neck-cracking/ep45-neck-cracking-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep45-neck-cracking/ep45-neck-cracking-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `首をボキッと鳴らすと本当は何が起きる？ #Shorts`
- Description:
```
あの音は、骨がもとの位置に戻る音ではありません。背骨の間にある小さな「椎間関節」から鳴っていて、関節の中は液体で満たされています。
関節を引き伸ばすと圧力が下がり、気泡ができてポキッと鳴ります。すぐにもう一度鳴らせないのはこのため。スッキリ感は、主にストレッチで筋肉がゆるむためだと考えられています。
たまにやさしく鳴らす程度なら、ふつうは無害です。でも首を強くひねるのはやめましょう。まれに首の動脈を傷つけることがあります。鳴らした後に突然の激しい頭痛、めまい、見えにくい・話しにくい、力が入らないなどがあれば、すぐに救急へ。痛みや腫れ、こわばりが続く場合も受診を。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#首ポキ #背骨 #体の雑学 #健康 #Shorts
```
- Tags: `首を鳴らす, 首ポキ, 首を鳴らすのは危険, 首が鳴る 理由, 背中を鳴らす, 椎間関節, 背骨, 体の雑学, 健康, sketch clinic`

### ep46-sun-sneeze — English
- File: `ep46-sun-sneeze/ep46-sun-sneeze-en.mp4`
- Video language: English
- Subtitles file: `ep46-sun-sneeze/ep46-sun-sneeze-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Do Some People Sneeze at the Sun? (It Has a Name) #Shorts`
- Description:
```
Sneezing when you step into bright sunlight is called the photic sneeze reflex, nicknamed ACHOO syndrome. Roughly 1 in 4 people have it, and it often runs in families.
Bright light makes the optic nerve fire a signal to the brain; scientists think that signal spills over to the nerve that senses your nose, so the brain triggers a sneeze.
It's harmless, but a surprise sneeze while driving can be risky, so sunglasses help. See a doctor if light hurts your eyes, or comes with a severe headache, eye pain or blurry vision.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#photicsneeze #sneeze #bodyfacts #health #Shorts
```
- Tags: `photic sneeze reflex, ACHOO syndrome, sneeze at the sun, why do I sneeze in sunlight, sun sneeze, sneezing, body facts, why does my body do that, health, sketch clinic`

### ep46-sun-sneeze — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep46-sun-sneeze/ep46-sun-sneeze-es.mp4`
- Video language: Spanish
- Subtitles file: `ep46-sun-sneeze/ep46-sun-sneeze-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué algunos estornudan con el sol? (Tiene nombre) #Shorts`
- Description:
```
Estornudar al salir a la luz del sol se llama reflejo de estornudo fótico, apodado síndrome ACHOO. Lo tiene más o menos 1 de cada 4 personas y suele venir de familia.
La luz intensa hace que el nervio óptico mande una señal al cerebro; los científicos creen que esa señal se cruza con el nervio que siente la nariz, y el cerebro provoca un estornudo.
Es inofensivo, pero un estornudo repentino al conducir puede ser peligroso: las gafas de sol ayudan. Consulta al médico si la luz te duele en los ojos o viene con dolor de cabeza fuerte, dolor ocular o visión borrosa.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#estornudo #reflejofotico #cuerpohumano #salud #Shorts
```
- Tags: `reflejo de estornudo fótico, síndrome ACHOO, estornudar con el sol, por qué estornudo con la luz, estornudo, curiosidades del cuerpo, cuerpo humano, salud, sol, sketch clinic`

### ep46-sun-sneeze — French  *(Phase 2 — only if the user asks)*
- File: `ep46-sun-sneeze/ep46-sun-sneeze-fr.mp4`
- Video language: French
- Subtitles file: `ep46-sun-sneeze/ep46-sun-sneeze-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi certains éternuent au soleil ? (Ça a un nom) #Shorts`
- Description:
```
Éternuer en sortant en plein soleil s'appelle le réflexe photo-sternutatoire, surnommé syndrome ACHOO. Environ 1 personne sur 4 l'a, et il est souvent familial.
La lumière vive fait envoyer un signal au cerveau par le nerf optique ; les scientifiques pensent que ce signal déborde sur le nerf qui sent ton nez, et le cerveau déclenche un éternuement.
C'est sans danger, mais un éternuement surprise en conduisant peut être risqué : les lunettes de soleil aident. Consulte un médecin si la lumière te fait mal aux yeux, ou avec un mal de tête intense, une douleur à l'œil ou une vision floue.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#éternuement #soleil #corpshumain #santé #Shorts
```
- Tags: `réflexe photo-sternutatoire, syndrome ACHOO, éternuer au soleil, pourquoi j'éternue au soleil, éternuement, corps humain, curiosités du corps, santé, soleil, sketch clinic`

### ep46-sun-sneeze — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep46-sun-sneeze/ep46-sun-sneeze-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep46-sun-sneeze/ep46-sun-sneeze-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `太陽を見るとくしゃみが出るのはなぜ？（名前があります） #Shorts`
- Description:
```
まぶしい日ざしでくしゃみが出るのは「光くしゃみ反射」。あだ名はACHOO症候群で、およそ4人に1人が持ち、家族で受け継がれることが多いといわれます。
強い光で視神経が脳へ信号を送ると、その信号が鼻の感覚を伝える神経に混線し、脳がくしゃみを起こすと考えられています。
害はありませんが、運転中の急なくしゃみは危険なことも。サングラスが役立ちます。光で目が痛む、激しい頭痛や目の痛み、かすみ目をともなう場合は受診を。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#光くしゃみ反射 #くしゃみ #体の雑学 #健康 #Shorts
```
- Tags: `光くしゃみ反射, ACHOO症候群, 太陽 くしゃみ, まぶしいと くしゃみ, くしゃみ, 体の雑学, 人体の不思議, 健康, 豆知識, sketch clinic`

### ep47-throat-lump — English
- File: `ep47-throat-lump/ep47-throat-lump-en.mp4`
- Video language: English
- Subtitles file: `ep47-throat-lump/ep47-throat-lump-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Do You Get a Lump in Your Throat When You Cry? (It Has a Name) #Shorts`
- Description:
```
That lump-in-your-throat feeling when you're about to cry has a name: the globus sensation. Nothing is actually stuck there.
When you're upset, your nervous system switches into fight-or-flight mode. Scientists think it holds your glottis, the gap between your vocal cords, open to pull in more air, while swallowing needs it to close; muscles pulling both ways may feel like a lump.
It's usually harmless and fades as you calm down; slow breaths and sips of water can help. See a doctor if it won't go away, or comes with trouble or pain swallowing, weight loss, or a hoarse voice lasting 3 weeks or more.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#globus #lumpinthroat #bodyfacts #health #Shorts
```
- Tags: `lump in throat, globus sensation, why do I get a lump in my throat when I cry, throat lump crying, glottis, fight or flight, body facts, why does my body do that, health, sketch clinic`

### ep47-throat-lump — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep47-throat-lump/ep47-throat-lump-es.mp4`
- Video language: Spanish
- Subtitles file: `ep47-throat-lump/ep47-throat-lump-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué sientes un nudo en la garganta al llorar? (Tiene nombre) #Shorts`
- Description:
```
Ese nudo en la garganta cuando estás a punto de llorar tiene nombre: sensación de globo o globo faríngeo. En realidad no hay nada atascado.
Cuando te angustias, tu sistema nervioso entra en modo lucha o huida. Los científicos creen que mantiene abierta la glotis, el espacio entre las cuerdas vocales, para que entre más aire, mientras que al tragar tiene que cerrarse; los músculos tirando en dos sentidos pueden sentirse como un nudo.
Suele ser inofensivo y se va al calmarte; respirar despacio y beber sorbos de agua puede ayudar. Consulta al médico si no se va, o hay dificultad o dolor al tragar, pérdida de peso o ronquera de más de 3 semanas.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#nudoenlagarganta #globofaringeo #cuerpohumano #salud #Shorts
```
- Tags: `nudo en la garganta, sensación de globo, globo faríngeo, por qué siento un nudo en la garganta al llorar, glotis, lucha o huida, curiosidades del cuerpo, salud, llorar, sketch clinic`

### ep47-throat-lump — French  *(Phase 2 — only if the user asks)*
- File: `ep47-throat-lump/ep47-throat-lump-fr.mp4`
- Video language: French
- Subtitles file: `ep47-throat-lump/ep47-throat-lump-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi a-t-on une boule dans la gorge avant de pleurer ? (Ça a un nom) #Shorts`
- Description:
```
Cette boule dans la gorge quand on va pleurer a un nom : le globus pharyngé. En réalité, rien n'est coincé.
Quand tu es bouleversé, ton système nerveux passe en mode combat ou fuite. Les scientifiques pensent qu'il garde la glotte, l'espace entre les cordes vocales, ouverte pour faire entrer plus d'air, alors que pour avaler elle doit se fermer ; ces muscles qui tirent dans les deux sens donneraient la sensation de boule.
C'est en général sans danger et ça passe en se calmant ; respirer lentement et boire un peu d'eau peut aider. Consulte un médecin si ça ne passe pas, ou avec difficulté ou douleur à avaler, perte de poids ou voix enrouée plus de 3 semaines.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#bouledanslagorge #globus #corpshumain #santé #Shorts
```
- Tags: `boule dans la gorge, globus pharyngé, gorge serrée, pourquoi j'ai une boule dans la gorge quand je pleure, glotte, combat ou fuite, corps humain, santé, pleurer, sketch clinic`

### ep47-throat-lump — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep47-throat-lump/ep47-throat-lump-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep47-throat-lump/ep47-throat-lump-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `泣きそうになると喉がつまるのはなぜ？（名前があります） #Shorts`
- Description:
```
泣きそうなときの喉のつまり感には「ヒステリー球」（咽喉頭異常感症）という名前があります。実際には何もつまっていません。
つらい気持ちになると神経が闘争・逃走モードに切り替わり、声帯のすき間「声門」が空気を多く取り込むために開くと考えられています。一方、飲み込むときは声門を閉じる必要があり、この綱引きがつまり感の正体だという説です。
たいていは無害で、落ち着けば消えます。ゆっくり呼吸し、水を少し飲むと楽になります。ずっと治らない、飲み込みにくい・飲み込むと痛い、体重が減る、声がれが3週間以上続く場合は受診を。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#ヒステリー球 #喉のつまり #体の雑学 #健康 #Shorts
```
- Tags: `喉のつまり, ヒステリー球, 咽喉頭異常感症, 泣くと喉が痛い, 声門, 闘争逃走反応, 体の雑学, 健康, なぜ体はこうなる, sketch clinic`

### ep48-hold-breath — English
- File: `ep48-hold-breath/ep48-hold-breath-en.mp4`
- Video language: English
- Subtitles file: `ep48-hold-breath/ep48-hold-breath-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `What Really Happens When You Hold Your Breath? #Shorts`
- Description:
```
Take a deep breath and hold it… what really happens inside your body?
The urge to breathe isn't mainly from low oxygen: it's carbon dioxide building up. Sensors in your brainstem notice your blood getting more acidic and tell you to breathe. Soon your diaphragm, the breathing muscle under your lungs, starts twitching on its own. Your heart may also slow down, especially with your face in cold water: the diving reflex.
On dry land, your brain usually forces you to take a breath long before it gets dangerous. But never breathe fast (hyperventilate) to prepare, or do breath-holding games underwater: you can black out without warning and drown. If someone passes out in water, get them out safely and call emergency services. Never swim alone.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#holdingbreath #bodyfacts #watersafety #health #Shorts
```
- Tags: `holding your breath, what happens when you hold your breath, why can't I hold my breath longer, carbon dioxide, diaphragm, diving reflex, shallow water blackout, water safety, body facts, sketch clinic`

### ep48-hold-breath — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep48-hold-breath/ep48-hold-breath-es.mp4`
- Video language: Spanish
- Subtitles file: `ep48-hold-breath/ep48-hold-breath-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Qué pasa realmente cuando aguantas la respiración? #Shorts`
- Description:
```
Respira hondo y aguanta… ¿qué pasa realmente dentro de tu cuerpo?
Las ganas de respirar no vienen sobre todo de la falta de oxígeno, sino del dióxido de carbono que se acumula. Unos sensores en tu tronco encefálico notan que la sangre se vuelve más ácida y te dicen que respires. Pronto tu diafragma, el músculo bajo los pulmones, empieza a contraerse solo. Tu corazón también puede ir más lento, sobre todo con la cara en agua fría: el reflejo de inmersión.
En tierra firme, tu cerebro suele obligarte a respirar mucho antes de que sea peligroso. Pero nunca respires rápido (hiperventilar) para prepararte ni hagas juegos de aguantar la respiración bajo el agua: puedes desmayarte sin aviso y ahogarte. Si alguien se desmaya en el agua, sácalo con seguridad y llama a emergencias. Nunca nades solo.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#aguantarlarespiracion #cuerpohumano #seguridadenelagua #salud #Shorts
```
- Tags: `aguantar la respiración, qué pasa si aguantas la respiración, apnea, dióxido de carbono, diafragma, reflejo de inmersión, desmayo en el agua, seguridad en el agua, curiosidades del cuerpo, sketch clinic`

### ep48-hold-breath — French  *(Phase 2 — only if the user asks)*
- File: `ep48-hold-breath/ep48-hold-breath-fr.mp4`
- Video language: French
- Subtitles file: `ep48-hold-breath/ep48-hold-breath-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Que se passe-t-il vraiment quand tu retiens ton souffle ? #Shorts`
- Description:
```
Inspire à fond et retiens ton souffle… que se passe-t-il vraiment dans ton corps ?
L'envie de respirer ne vient pas surtout du manque d'oxygène, mais du dioxyde de carbone qui s'accumule. Des capteurs dans ton tronc cérébral sentent que ton sang devient plus acide et te disent de respirer. Bientôt, ton diaphragme, le muscle sous les poumons, se contracte tout seul. Ton cœur peut aussi ralentir, surtout le visage dans l'eau froide : le réflexe d'immersion.
Sur la terre ferme, ton cerveau te force en général à respirer bien avant que ça devienne dangereux. Mais ne respire jamais vite (hyperventilation) pour te préparer, et pas de jeux d'apnée sous l'eau : tu peux perdre connaissance sans prévenir et te noyer. Si quelqu'un perd connaissance dans l'eau, sors-le en sécurité et appelle les secours. Ne nage jamais seul.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#apnée #corpshumain #sécuritéaquatique #santé #Shorts
```
- Tags: `retenir son souffle, que se passe-t-il quand on retient sa respiration, apnée, dioxyde de carbone, diaphragme, réflexe d'immersion, syncope en apnée, sécurité aquatique, corps humain, sketch clinic`

### ep48-hold-breath — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep48-hold-breath/ep48-hold-breath-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep48-hold-breath/ep48-hold-breath-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `息を止めると体で本当に起きていること #Shorts`
- Description:
```
大きく息を吸って止めて…そのとき体の中では何が起きているのでしょう？
息苦しさの主な原因は酸素不足ではなく、たまっていく二酸化炭素です。脳幹のセンサーが血液が酸性に傾くのを感じとり、息をするよう命令します。やがて肺の下の呼吸筋「横隔膜」が勝手にピクピク動き始めます。特に冷たい水に顔をつけると心臓の鼓動がゆっくりになる「潜水反射」も起きます。
陸の上なら、危険になるずっと前に脳がふつう強制的に息をさせます。でも、息を止める前に速く呼吸する（過換気）のは絶対ダメ。水中での息止めゲームも危険で、前ぶれなく気を失い、おぼれることがあります。水中で誰かが気を失ったら、安全に引き上げて救急車を呼んでください。一人で泳がないこと。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#息止め #体の雑学 #水の事故防止 #健康 #Shorts
```
- Tags: `息を止める, 息を止めるとどうなる, 二酸化炭素, 横隔膜, 潜水反射, ブラックアウト, 水の事故, 体の雑学, 健康, sketch clinic`

### ep49-no-sleep — English
- File: `ep49-no-sleep/ep49-no-sleep-en.mp4`
- Video language: English
- Subtitles file: `ep49-no-sleep/ep49-no-sleep-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `What Really Happens When You Don't Sleep for a Night? #Shorts`
- Description:
```
Up all night? Here's what really happens to your body after one sleepless night.
Sleep is when your brain stores memories, and scientists think it also clears out waste, so skipping it hurts focus and memory. After about 17 hours awake, studies show your reactions can be about as slow as after drinking alcohol. Your brain may slip into microsleeps, a few seconds of sleep you don't even notice, which is why drowsy driving is so dangerous. Your hunger hormones shift, so you crave sugary, fatty snacks, and emotions get harder to control.
Good news: for most people, one bad night isn't harmful long term, and a good night's sleep helps you bounce back. Don't drive if you feel drowsy. Adults need about 7 to 9 hours. If you often can't sleep or feel exhausted for weeks, talk to a doctor.
Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#sleep #allnighter #bodyfacts #health #Shorts
```
- Tags: `sleep deprivation, what happens when you don't sleep, all nighter, no sleep, microsleep, drowsy driving, how much sleep do I need, sleep and memory, body facts, sketch clinic`

### ep49-no-sleep — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep49-no-sleep/ep49-no-sleep-es.mp4`
- Video language: Spanish
- Subtitles file: `ep49-no-sleep/ep49-no-sleep-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Qué pasa realmente si no duermes en toda la noche? #Shorts`
- Description:
```
¿Toda la noche sin dormir? Esto es lo que pasa realmente en tu cuerpo tras una noche en vela.
Al dormir, el cerebro guarda recuerdos, y los científicos creen que también limpia desechos, así que sin sueño fallan la concentración y la memoria. Tras unas 17 horas despierto, los estudios muestran que tus reflejos pueden ser tan lentos como tras beber alcohol. Tu cerebro puede caer en microsueños, segundos de sueño que ni notas: por eso conducir con sueño es tan peligroso. Tus hormonas del hambre cambian, así que quieres dulces y comida grasa, y las emociones cuestan más de controlar.
Buena noticia: para la mayoría, una mala noche no hace daño a largo plazo, y dormir bien después te ayuda a recuperarte. No conduzcas si tienes sueño. Los adultos necesitan unas 7 a 9 horas. Si a menudo no puedes dormir o estás agotado durante semanas, consulta a un médico.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#sueño #nocheenvela #cuerpohumano #salud #Shorts
```
- Tags: `falta de sueño, qué pasa si no duermes, noche en vela, no dormir, microsueño, conducir con sueño, cuántas horas dormir, sueño y memoria, curiosidades del cuerpo, sketch clinic`

### ep49-no-sleep — French  *(Phase 2 — only if the user asks)*
- File: `ep49-no-sleep/ep49-no-sleep-fr.mp4`
- Video language: French
- Subtitles file: `ep49-no-sleep/ep49-no-sleep-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Que se passe-t-il vraiment après une nuit blanche ? #Shorts`
- Description:
```
Une nuit blanche ? Voici ce qui se passe vraiment dans ton corps après une nuit sans dormir.
Pendant le sommeil, le cerveau range les souvenirs, et les scientifiques pensent qu'il élimine aussi des déchets : sans sommeil, concentration et mémoire flanchent. Après environ 17 heures éveillé, des études montrent que tes réflexes peuvent être aussi lents qu'après avoir bu de l'alcool. Ton cerveau peut tomber en micro-sommeil, quelques secondes de sommeil sans t'en rendre compte : d'où le danger de conduire fatigué. Tes hormones de la faim changent, tu as envie de sucré et de gras, et les émotions sont plus dures à gérer.
Bonne nouvelle : pour la plupart des gens, une mauvaise nuit n'est pas grave à long terme, et bien dormir ensuite aide à récupérer. Ne conduis pas si tu as sommeil. Un adulte a besoin d'environ 7 à 9 heures. Si tu dors mal souvent ou es épuisé depuis des semaines, parles-en à un médecin.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#sommeil #nuitblanche #corpshumain #santé #Shorts
```
- Tags: `manque de sommeil, nuit blanche, que se passe-t-il si on ne dort pas, ne pas dormir, micro-sommeil, somnolence au volant, combien d'heures dormir, sommeil et mémoire, corps humain, sketch clinic`

### ep49-no-sleep — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep49-no-sleep/ep49-no-sleep-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep49-no-sleep/ep49-no-sleep-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `一晩寝ないと体で本当に起きていること #Shorts`
- Description:
```
徹夜をすると、体の中では本当に何が起きているのでしょう？
睡眠中、脳は記憶を整理し、老廃物を掃除しているとも考えられています。寝ないと集中力や記憶力が落ちます。17時間ほど起きていると、反応はお酒を飲んだときと同じくらい遅くなることが研究でわかっています。脳が数秒だけ眠る「マイクロスリープ」が気づかないうちに起きることもあり、眠気運転はとても危険です。食欲ホルモンも乱れて甘いものや脂っこいものが欲しくなり、感情のコントロールも難しくなります。
安心して：多くの人にとって一晩の徹夜が長く害を残すことはなく、しっかり眠れば回復します。眠いときは運転しないで。大人に必要な睡眠は7〜9時間ほど。眠れない日が多い、何週間も疲れが取れないときは医師に相談してください。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#睡眠 #徹夜 #体の雑学 #健康 #Shorts
```
- Tags: `徹夜, 寝ないとどうなる, 睡眠不足, マイクロスリープ, 居眠り運転, 睡眠時間, 睡眠と記憶, 体の雑学, 健康, sketch clinic`

### ep50-nail-spots — English
- File: `ep50-nail-spots/ep50-nail-spots-en.mp4`
- Video language: English
- Subtitles file: `ep50-nail-spots/ep50-nail-spots-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Do You Get White Spots on Your Nails? (It Has a Name) #Shorts`
- Description:
```
Those tiny white spots on your nails have a name: leukonychia, Greek for "white nail".
Many people blame a lack of calcium, but that's usually a myth. The usual cause is a small knock to the base of the nail, often one you don't even remember. The bump disturbs the nail root, so a few new nail cells form unevenly and look white.
They're harmless and grow out with the nail; a fingernail takes around 6 months to fully regrow. See a doctor if a whole nail turns white, white bands cross several nails, or nails get thick or crumbly.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#leukonychia #nails #bodyfacts #health #Shorts
```
- Tags: `leukonychia, white spots on nails, white spots on fingernails, calcium deficiency myth, nail health, nails, body facts, why does my body do that, health, sketch clinic`

### ep50-nail-spots — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep50-nail-spots/ep50-nail-spots-es.mp4`
- Video language: Spanish
- Subtitles file: `ep50-nail-spots/ep50-nail-spots-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué salen manchas blancas en las uñas? (Tienen nombre) #Shorts`
- Description:
```
Esas manchitas blancas en las uñas tienen nombre: leuconiquia, que en griego significa "uña blanca".
Mucha gente culpa a la falta de calcio, pero casi siempre es un mito. La causa habitual es un pequeño golpe en la base de la uña, muchas veces uno que ni recuerdas. El golpe altera la raíz de la uña: algunas células nuevas se forman irregulares y se ven blancas.
Son inofensivas y se van al crecer la uña; una uña de la mano tarda unos 6 meses en renovarse. Consulta al médico si toda la uña se pone blanca, salen franjas blancas en varias uñas, o se vuelven gruesas o quebradizas.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#leuconiquia #uñas #cuerpohumano #salud #Shorts
```
- Tags: `leuconiquia, manchas blancas en las uñas, puntos blancos en las uñas, falta de calcio mito, salud de las uñas, uñas, curiosidades del cuerpo, cuerpo humano, salud, sketch clinic`

### ep50-nail-spots — French  *(Phase 2 — only if the user asks)*
- File: `ep50-nail-spots/ep50-nail-spots-fr.mp4`
- Video language: French
- Subtitles file: `ep50-nail-spots/ep50-nail-spots-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi des taches blanches sur les ongles ? (Ça a un nom) #Shorts`
- Description:
```
Ces petites taches blanches sur les ongles ont un nom : la leuconychie, qui veut dire « ongle blanc » en grec.
Beaucoup accusent un manque de calcium, mais c'est le plus souvent un mythe. La cause habituelle : un petit choc à la base de l'ongle, souvent un choc dont tu ne te souviens même pas. Le choc perturbe la racine de l'ongle : quelques nouvelles cellules se forment de travers et paraissent blanches.
Elles sont sans danger et partent avec la pousse de l'ongle ; un ongle de main met environ 6 mois à se renouveler. Consulte un médecin si tout l'ongle blanchit, si des bandes blanches traversent plusieurs ongles, ou s'ils deviennent épais ou friables.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#leuconychie #ongles #corpshumain #santé #Shorts
```
- Tags: `leuconychie, taches blanches ongles, points blancs sur les ongles, manque de calcium mythe, santé des ongles, ongles, curiosités du corps, corps humain, santé, sketch clinic`

### ep50-nail-spots — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep50-nail-spots/ep50-nail-spots-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep50-nail-spots/ep50-nail-spots-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `爪にできる白い点の正体は？（名前があります） #Shorts`
- Description:
```
爪にできる小さな白い点には名前があります。「爪甲白斑」、英語名ロイコニキアは、ギリシャ語で「白い爪」という意味です。
カルシウム不足のせいとよく言われますが、たいていは誤解。よくある原因は、爪の根もとへの小さなぶつけで、覚えていないほど軽いものがほとんどです。衝撃で爪の根もとが乱れ、新しい爪の細胞の一部が不ぞろいにでき、白く見えるのです。
害はなく、爪がのびると消えていきます。手の爪が生えかわるのは約6か月。爪全体が白くなる、何本もの爪に白い帯が出る、爪が厚くもろくなるときは受診を。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#爪甲白斑 #爪 #体の雑学 #健康 #Shorts
```
- Tags: `爪甲白斑, 爪 白い点, 爪 白い斑点, カルシウム不足 誤解, 爪の健康, 爪, 体の雑学, 人体の不思議, 健康, sketch clinic`

### ep51-burp — English
- File: `ep51-burp/ep51-burp-en.mp4`
- Video language: English
- Subtitles file: `ep51-burp/ep51-burp-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `What Really Happens When You Burp? #Shorts`
- Description:
```
You gulp down a fizzy drink and then… BURP! What really happens inside you?
Every time you eat, drink or talk, you swallow a little air, and fizzy drinks add carbon dioxide gas. The gas floats to the top of your stomach and stretches it. That stretch makes the valve between your food pipe (oesophagus) and stomach relax for a moment, so the gas rushes back up, and a ring of muscle in your throat vibrates: that's the sound.
Burping after meals is normal. To burp less, eat slowly and cut down on fizzy drinks, chewing gum and straws. Some people can't burp at all and get bloating and gurgling instead: it's called retrograde cricopharyngeal dysfunction (R-CPD), and an ENT doctor can treat it.
See a doctor if burping comes with heartburn, trouble swallowing, vomiting or weight loss you can't explain. Chest pain? Get urgent help.
Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#burping #bodyfacts #digestion #health #Shorts
```
- Tags: `burping, why do we burp, what happens when you burp, belching, fizzy drinks, swallowed air, can't burp, R-CPD, digestion, sketch clinic`

### ep51-burp — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep51-burp/ep51-burp-es.mp4`
- Video language: Spanish
- Subtitles file: `ep51-burp/ep51-burp-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Qué pasa realmente cuando eructas? #Shorts`
- Description:
```
Te bebes un refresco con gas y luego… ¡BURP! ¿Qué pasa realmente dentro de ti?
Cada vez que comes, bebes o hablas, tragas un poco de aire, y las bebidas con gas añaden dióxido de carbono. El gas sube a la parte de arriba del estómago y lo estira. Ese estiramiento hace que la válvula entre el esófago y el estómago se relaje un momento, así que el gas sube de golpe y un anillo de músculo en la garganta vibra: ese es el sonido.
Eructar después de comer es normal. Para eructar menos, come despacio y reduce las bebidas con gas, el chicle y las pajitas. Algunas personas no pueden eructar y sienten hinchazón y gorgoteos: se llama disfunción cricofaríngea retrógrada (R-CPD) y un otorrinolaringólogo puede tratarla.
Ve al médico si los eructos vienen con acidez, dificultad para tragar, vómitos o pérdida de peso sin explicación. ¿Dolor en el pecho? Pide ayuda urgente.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#eructar #cuerpohumano #digestion #salud #Shorts
```
- Tags: `eructar, por qué eructamos, qué pasa cuando eructas, eructos, bebidas con gas, aire tragado, no puedo eructar, R-CPD, digestión, sketch clinic`

### ep51-burp — French  *(Phase 2 — only if the user asks)*
- File: `ep51-burp/ep51-burp-fr.mp4`
- Video language: French
- Subtitles file: `ep51-burp/ep51-burp-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Que se passe-t-il vraiment quand tu rotes ? #Shorts`
- Description:
```
Tu avales une boisson gazeuse et puis… BURP ! Que se passe-t-il vraiment en toi ?
Chaque fois que tu manges, bois ou parles, tu avales un peu d'air, et les boissons gazeuses ajoutent du dioxyde de carbone. Le gaz monte en haut de l'estomac et l'étire. Cet étirement fait se relâcher un instant la valve entre l'œsophage et l'estomac : le gaz remonte vite, et un anneau de muscle dans la gorge vibre. C'est ça, le bruit.
Roter après les repas, c'est normal. Pour roter moins, mange lentement et limite les boissons gazeuses, le chewing-gum et les pailles. Certaines personnes ne peuvent pas roter du tout et ont des ballonnements et des gargouillis : c'est le dysfonctionnement cricopharyngé rétrograde (R-CPD), qu'un médecin ORL peut traiter.
Consulte si les rots s'accompagnent de brûlures d'estomac, de difficulté à avaler, de vomissements ou d'une perte de poids inexpliquée. Douleur à la poitrine ? Appelle les urgences.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#roter #corpshumain #digestion #santé #Shorts
```
- Tags: `roter, pourquoi on rote, que se passe-t-il quand on rote, éructation, boissons gazeuses, air avalé, impossible de roter, R-CPD, digestion, sketch clinic`

### ep51-burp — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep51-burp/ep51-burp-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep51-burp/ep51-burp-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `げっぷはなぜ出る？体で本当に起きていること #Shorts`
- Description:
```
炭酸飲料をゴクゴク…ゲップ！そのとき体の中では何が起きているのでしょう？
食べる・飲む・話すたびに少しずつ空気を飲み込み、炭酸飲料は二酸化炭素も加えます。ガスは胃の上の方にたまり、胃をふくらませます。その刺激で食道と胃の間の弁が一瞬ゆるみ、ガスが一気に上がってきて、のどの筋肉の輪が震えます。それがあの音です。
食後のげっぷはふつうのこと。減らしたいなら、ゆっくり食べ、炭酸・ガム・ストローを控えめに。げっぷがまったく出せず、お腹の張りやゴロゴロ音に悩む人もいます。「逆行性輪状咽頭筋機能不全（R-CPD）」という名前があり、耳鼻咽喉科で治療できます。
胸やけ、飲み込みにくさ、嘔吐、原因のわからない体重減少を伴うなら受診を。胸の痛みがあればすぐに救急へ。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#げっぷ #体の雑学 #消化 #健康 #Shorts
```
- Tags: `げっぷ, げっぷはなぜ出る, げっぷの仕組み, 炭酸飲料, 空気嚥下, げっぷが出ない, R-CPD, 消化, 体の雑学, sketch clinic`

### ep52-bruise — English
- File: `ep52-bruise/ep52-bruise-en.mp4`
- Video language: English
- Subtitles file: `ep52-bruise/ep52-bruise-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `What Really Happens When You Get a Bruise? #Shorts`
- Description:
```
You bump your leg, and days later it turns purple, then green, then yellow. What really happens?
The knock breaks tiny blood vessels called capillaries under your skin. Blood leaks into the tissue but the skin stays unbroken, so it shows through as a red or blue-purple patch. Then clean-up cells (macrophages) break down hemoglobin, the red pigment in blood, into green biliverdin, then into yellow-brown bilirubin, which is slowly cleared away. Most bruises fade in about two weeks.
To help: hold an ice pack wrapped in a towel on it for up to 20 minutes, a few times a day for the first day or two, and rest and raise the area if you can.
See a doctor if you bruise easily for no clear reason, a bruise is very painful or swollen, or it isn't getting better after two weeks. If you take blood thinners and hit your head, or you think a bone might be broken, get urgent help.
Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#bruise #bodyfacts #howthebodyworks #health #Shorts
```
- Tags: `bruise, why do bruises change colour, what happens when you get a bruise, bruise colors, capillaries, hemoglobin, bilirubin, how to heal a bruise, body facts, sketch clinic`

### ep52-bruise — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep52-bruise/ep52-bruise-es.mp4`
- Video language: Spanish
- Subtitles file: `ep52-bruise/ep52-bruise-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Qué pasa realmente cuando te sale un moratón? #Shorts`
- Description:
```
Te das un golpe en la pierna y días después se pone morada, luego verde y luego amarilla. ¿Qué pasa realmente?
El golpe rompe vasitos sanguíneos llamados capilares bajo la piel. La sangre se escapa al tejido pero la piel no se rompe, así que se ve como una mancha roja o morada. Luego células limpiadoras (macrófagos) descomponen la hemoglobina, el pigmento rojo de la sangre, en biliverdina verde y después en bilirrubina amarillo-marrón, que se elimina poco a poco. La mayoría de los moratones desaparecen en unas dos semanas.
Para ayudar: pon una bolsa de hielo envuelta en un paño hasta 20 minutos, varias veces al día durante el primer día o dos, y descansa y eleva la zona si puedes.
Ve al médico si te salen moratones con facilidad sin motivo, si uno está muy dolorido o hinchado, o si no mejora en dos semanas. Si tomas anticoagulantes y te golpeas la cabeza, o crees que hay un hueso roto, busca ayuda urgente.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#moraton #cuerpohumano #salud #curiosidades #Shorts
```
- Tags: `moratón, hematoma, por qué cambian de color los moratones, qué pasa cuando te sale un moratón, capilares, hemoglobina, bilirrubina, cómo curar un moratón, cuerpo humano, sketch clinic`

### ep52-bruise — French  *(Phase 2 — only if the user asks)*
- File: `ep52-bruise/ep52-bruise-fr.mp4`
- Video language: French
- Subtitles file: `ep52-bruise/ep52-bruise-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Que se passe-t-il vraiment quand tu as un bleu ? #Shorts`
- Description:
```
Tu te cognes la jambe, et quelques jours plus tard elle devient violette, puis verte, puis jaune. Que se passe-t-il vraiment ?
Le choc casse de minuscules vaisseaux, les capillaires, sous la peau. Le sang s'échappe dans les tissus mais la peau reste intacte : on voit une tache rouge ou bleu-violet. Puis des cellules nettoyeuses (macrophages) dégradent l'hémoglobine, le pigment rouge du sang, en biliverdine verte, puis en bilirubine jaune-brun, éliminée peu à peu. La plupart des bleus disparaissent en deux semaines environ.
Pour aider : pose une poche de glace enveloppée dans un linge jusqu'à 20 minutes, plusieurs fois par jour pendant les premiers jours, repose et surélève la zone si possible.
Consulte si tu as des bleus facilement sans raison, si un bleu est très douloureux ou gonflé, ou s'il ne va pas mieux après deux semaines. Si tu prends des anticoagulants et que tu t'es cogné la tête, ou si tu penses avoir un os cassé, va aux urgences.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#bleu #ecchymose #corpshumain #santé #Shorts
```
- Tags: `bleu, ecchymose, pourquoi un bleu change de couleur, que se passe-t-il quand on a un bleu, capillaires, hémoglobine, bilirubine, soigner un bleu, corps humain, sketch clinic`

### ep52-bruise — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep52-bruise/ep52-bruise-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep52-bruise/ep52-bruise-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `あざの色が紫→緑→黄色に変わるのはなぜ？ #Shorts`
- Description:
```
足をぶつけたあと、あざが紫→緑→黄色に。体の中では何が起きているのでしょう？
衝撃で皮膚の下の毛細血管が切れ、血が組織にもれ出します。皮膚は破れていないので、赤や青紫に透けて見えます。次におそうじ細胞（マクロファージ）が、血の赤い色素ヘモグロビンを緑色のビリベルジンに、さらに黄褐色のビリルビンに分解し、少しずつ片づけます。多くのあざは約2週間で消えます。
早く治すには、タオルで包んだ保冷剤を最大20分、最初の1〜2日は1日数回当て、できれば安静にして高く上げましょう。
理由なくあざができやすい、強い痛みや腫れがある、2週間たっても良くならないなら受診を。血液をサラサラにする薬を飲んでいて頭を打った、または骨折が疑われるなら、すぐに救急へ。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#あざ #内出血 #体の雑学 #健康 #Shorts
```
- Tags: `あざ, 青あざ, 内出血, あざの色が変わる理由, 毛細血管, ヘモグロビン, ビリルビン, あざの治し方, 体の雑学, sketch clinic`

### ep53-ear-ringing — English
- File: `ep53-ear-ringing/ep53-ear-ringing-en.mp4`
- Video language: English
- Subtitles file: `ep53-ear-ringing/ep53-ear-ringing-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Do Your Ears Ring After a Concert? (It Has a Name) #Shorts`
- Description:
```
After a loud concert your ears ring, even in a quiet room. It has a name: tinnitus.
Deep in your inner ear, the cochlea is lined with thousands of tiny hair cells that turn sound into nerve signals. Very loud sound overworks them: their tips can get bent or damaged and they misfire for a while. Scientists think the brain then turns up its own 'volume' to make up for the missing signals, and you hear that as ringing.
Usually the ringing and muffled hearing fade within a day or two, but the damage can add up. Hair cells don't grow back, so repeated loud noise can cause permanent hearing loss and tinnitus that stays.
Protect your ears: wear earplugs at gigs, stay away from the speakers, take quiet breaks, and keep headphones below 60% volume.
See a doctor if ringing lasts more than a few days, is in one ear only, or beats in time with your pulse. If you suddenly lose hearing in one or both ears, get medical help the same day.
Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#tinnitus #hearing #bodyfacts #health #Shorts
```
- Tags: `tinnitus, ringing in ears, why do my ears ring after a concert, ear ringing, hearing loss, noise induced hearing loss, hair cells, cochlea, body facts, sketch clinic`

### ep53-ear-ringing — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep53-ear-ringing/ep53-ear-ringing-es.mp4`
- Video language: Spanish
- Subtitles file: `ep53-ear-ringing/ep53-ear-ringing-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué te pitan los oídos tras un concierto? (Tiene nombre) #Shorts`
- Description:
```
Después de un concierto ruidoso te pitan los oídos, incluso en silencio. Tiene nombre: acúfeno o tinnitus.
En el oído interno, la cóclea tiene miles de diminutas células ciliadas que convierten el sonido en señales nerviosas. Un sonido muy fuerte las sobrecarga: sus puntas pueden doblarse o dañarse y fallan durante un tiempo. Los científicos creen que el cerebro sube su propio 'volumen' para compensar las señales que faltan, y eso lo oyes como un pitido.
Normalmente el pitido y la audición apagada desaparecen en uno o dos días, pero el daño puede acumularse. Las células ciliadas no vuelven a crecer, así que el ruido fuerte repetido puede causar pérdida auditiva permanente y un acúfeno que no se va.
Protege tus oídos: usa tapones en los conciertos, aléjate de los altavoces, haz pausas en silencio y pon los auriculares por debajo del 60 % del volumen.
Ve al médico si el pitido dura más de unos días, es en un solo oído o late al ritmo del pulso. Si pierdes la audición de repente en uno o ambos oídos, busca ayuda médica ese mismo día.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#acufeno #tinnitus #oido #salud #Shorts
```
- Tags: `acúfeno, tinnitus, pitido en los oídos, por qué pitan los oídos después de un concierto, zumbido de oídos, pérdida auditiva, células ciliadas, cóclea, cuerpo humano, sketch clinic`

### ep53-ear-ringing — French  *(Phase 2 — only if the user asks)*
- File: `ep53-ear-ringing/ep53-ear-ringing-fr.mp4`
- Video language: French
- Subtitles file: `ep53-ear-ringing/ep53-ear-ringing-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi tes oreilles sifflent après un concert ? (Ça a un nom) #Shorts`
- Description:
```
Après un concert bruyant, tes oreilles sifflent, même au calme. Ça a un nom : les acouphènes.
Au fond de l'oreille interne, la cochlée est tapissée de milliers de minuscules cellules ciliées qui changent le son en signaux nerveux. Un son très fort les surmène : leurs pointes peuvent se tordre ou s'abîmer, et elles dysfonctionnent un moment. Les scientifiques pensent que le cerveau monte alors son propre « volume » pour compenser les signaux manquants, et tu l'entends comme un sifflement.
En général, le sifflement et l'audition étouffée passent en un ou deux jours, mais les dégâts peuvent s'additionner. Les cellules ciliées ne repoussent pas : le bruit fort répété peut causer une perte auditive permanente et des acouphènes qui restent.
Protège tes oreilles : porte des bouchons en concert, éloigne-toi des enceintes, fais des pauses au calme et garde le casque sous 60 % du volume.
Consulte si le sifflement dure plus de quelques jours, touche une seule oreille ou bat au rythme du pouls. En cas de perte d'audition soudaine d'une ou des deux oreilles, consulte le jour même.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#acouphenes #audition #corpshumain #santé #Shorts
```
- Tags: `acouphènes, oreilles qui sifflent, sifflement après un concert, pourquoi mes oreilles sifflent, perte auditive, traumatisme sonore, cellules ciliées, cochlée, corps humain, sketch clinic`

### ep53-ear-ringing — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep53-ear-ringing/ep53-ear-ringing-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep53-ear-ringing/ep53-ear-ringing-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `ライブのあと耳がキーンとなるのはなぜ？（名前があります） #Shorts`
- Description:
```
大音量のライブのあと、静かな部屋でも耳がキーン。これには名前があります：耳鳴り。
耳の奥の蝸牛（かぎゅう）には、音を神経の信号に変える小さな有毛細胞が何千も並んでいます。大きすぎる音は細胞を酷使し、先端が曲がったり傷ついたりして、しばらく誤作動します。足りない信号を補おうと脳が「音量」を上げ、それが耳鳴りとして聞こえると考えられています。
ふつう耳鳴りやこもった聞こえは1〜2日で消えますが、ダメージは積み重なることがあります。有毛細胞は再生しないため、大きな音をくり返し聞くと、治らない難聴や消えない耳鳴りの原因になります。
耳を守るには：ライブでは耳栓をする、スピーカーから離れる、静かな休憩をとる、イヤホンは音量60%未満に。
耳鳴りが数日以上続く、片耳だけ、脈に合わせてドクドク鳴るなら受診を。片耳または両耳が急に聞こえなくなったら、その日のうちに受診してください。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#耳鳴り #難聴 #体の雑学 #健康 #Shorts
```
- Tags: `耳鳴り, ライブ 耳鳴り, 耳がキーンとする, 音響性難聴, ヘッドホン難聴, 難聴, 有毛細胞, 蝸牛, 体の雑学, sketch clinic`

### ep54-sleep-paralysis — English
- File: `ep54-sleep-paralysis/ep54-sleep-paralysis-en.mp4`
- Video language: English
- Subtitles file: `ep54-sleep-paralysis/ep54-sleep-paralysis-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Can't You Move When You Wake Up? (It Has a Name) #Shorts`
- Description:
```
You wake up with your eyes open, but you can't move or speak. It has a name: sleep paralysis.
During dream sleep (REM sleep), your brain switches off most of your muscles so you don't act out your dreams. Sometimes your mind wakes up before that switch turns back on: you're aware, but your body is still asleep. Dream images can leak into waking life, so some people sense a presence in the room, feel pressure on the chest, or hear strange sounds.
It's scary but harmless. You can still breathe, and it usually passes within seconds to a couple of minutes.
It's common. Triggers include not getting enough sleep, an irregular sleep schedule, jet lag or shift work, stress, and sleeping on your back.
What helps: keep a regular bedtime, get enough sleep, and wind down before bed. During an episode, try to stay calm and remind yourself it will pass.
See a doctor if it happens often, makes you afraid to go to sleep, or you feel very sleepy during the day - it can be a sign of a sleep condition such as narcolepsy.
Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#sleepparalysis #sleep #bodyfacts #health #Shorts
```
- Tags: `sleep paralysis, why can't I move when I wake up, REM sleep, REM atonia, sleep paralysis explained, sleep, narcolepsy, why does my body do that, body facts, sketch clinic`

### ep54-sleep-paralysis — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep54-sleep-paralysis/ep54-sleep-paralysis-es.mp4`
- Video language: Spanish
- Subtitles file: `ep54-sleep-paralysis/ep54-sleep-paralysis-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué no puedes moverte al despertar? (Tiene nombre) #Shorts`
- Description:
```
Despiertas con los ojos abiertos, pero no puedes moverte ni hablar. Tiene nombre: parálisis del sueño.
Durante el sueño REM (cuando soñamos), el cerebro desconecta casi todos los músculos para que no actúes tus sueños. A veces la mente despierta antes de que ese interruptor se reactive: estás consciente, pero el cuerpo sigue dormido. Las imágenes del sueño pueden colarse en la vigilia, y algunas personas sienten una presencia en la habitación, presión en el pecho u oyen ruidos extraños.
Da miedo, pero es inofensivo. Sigues respirando, y suele pasar en unos segundos o un par de minutos.
Es común. Influyen dormir poco, los horarios de sueño irregulares, el jet lag o los turnos, el estrés y dormir boca arriba.
Qué ayuda: acostarte a la misma hora, dormir lo suficiente y relajarte antes de dormir. Durante un episodio, intenta mantener la calma: pasará.
Ve al médico si ocurre a menudo, te da miedo dormirte o tienes mucho sueño durante el día: puede ser señal de un trastorno del sueño como la narcolepsia.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#paralisisdelsueño #sueño #cuerpohumano #salud #Shorts
```
- Tags: `parálisis del sueño, por qué no me puedo mover al despertar, sueño REM, atonía REM, parálisis del sueño explicada, sueño, narcolepsia, cuerpo humano, curiosidades del cuerpo, sketch clinic`

### ep54-sleep-paralysis — French  *(Phase 2 — only if the user asks)*
- File: `ep54-sleep-paralysis/ep54-sleep-paralysis-fr.mp4`
- Video language: French
- Subtitles file: `ep54-sleep-paralysis/ep54-sleep-paralysis-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi tu ne peux pas bouger au réveil ? (Ça a un nom) #Shorts`
- Description:
```
Tu te réveilles les yeux ouverts, mais tu ne peux ni bouger ni parler. Ça a un nom : la paralysie du sommeil.
Pendant le sommeil paradoxal (REM), quand on rêve, le cerveau coupe la plupart des muscles pour que tu ne vives pas tes rêves. Parfois, l'esprit se réveille avant que cet interrupteur se rallume : tu es conscient, mais le corps dort encore. Des images de rêve peuvent déborder sur l'éveil : certaines personnes sentent une présence dans la pièce, une pression sur la poitrine, ou entendent des bruits bizarres.
C'est effrayant mais sans danger. Tu respires toujours, et ça passe en général en quelques secondes à deux minutes.
C'est fréquent. Facteurs : manque de sommeil, horaires irréguliers, décalage horaire ou travail de nuit, stress, et dormir sur le dos.
Ce qui aide : un coucher régulier, assez de sommeil, et se détendre avant le lit. Pendant un épisode, essaie de rester calme : ça va passer.
Consulte si ça arrive souvent, si tu as peur de t'endormir, ou si tu es très somnolent la journée : ça peut signaler un trouble du sommeil comme la narcolepsie.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#paralysiedusommeil #sommeil #corpshumain #santé #Shorts
```
- Tags: `paralysie du sommeil, pourquoi je ne peux pas bouger au réveil, sommeil paradoxal, atonie musculaire, paralysie du sommeil explication, sommeil, narcolepsie, corps humain, le saviez-vous, sketch clinic`

### ep54-sleep-paralysis — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep54-sleep-paralysis/ep54-sleep-paralysis-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep54-sleep-paralysis/ep54-sleep-paralysis-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `起きたのに体が動かないのはなぜ？（名前があります） #Shorts`
- Description:
```
目は覚めたのに、体が動かない、声も出ない。これには名前があります：睡眠麻痺（いわゆる金縛り）。
夢を見るレム睡眠中、脳はほとんどの筋肉のスイッチを切り、夢の通りに体が動かないようにしています。ときどき、そのスイッチが戻る前に意識だけが目覚めてしまうことがあります。意識はあるのに、体はまだ眠ったまま。夢の映像が現実に混ざり、部屋に誰かいる感じ、胸の圧迫感、変な音などを感じることもあります。
怖いけれど害はありません。呼吸はできていて、ふつう数秒〜数分でおさまります。
よくあることです。睡眠不足、不規則な睡眠リズム、時差ぼけや夜勤、ストレス、あおむけ寝がきっかけになります。
対策：決まった時間に寝る、十分に眠る、寝る前にリラックスする。起きたときは、落ち着いて「すぐ終わる」と思い出しましょう。
よく起こる、眠るのが怖くなる、日中ひどく眠いときは受診を。ナルコレプシーなど睡眠の病気のサインのこともあります。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#金縛り #睡眠麻痺 #体の雑学 #健康 #Shorts
```
- Tags: `金縛り, 睡眠麻痺, 起きたら体が動かない, レム睡眠, 金縛り 原因, 睡眠, ナルコレプシー, 体の不思議, 体の雑学, sketch clinic`

### ep55-deja-vu — English
- File: `ep55-deja-vu/ep55-deja-vu-en.mp4`
- Video language: English
- Subtitles file: `ep55-deja-vu/ep55-deja-vu-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `What Really Happens in Your Brain During Déjà Vu? #Shorts`
- Description:
```
You walk into a room and suddenly feel you've lived this exact moment before, even though you know you haven't. That's déjà vu, French for "already seen".
About two in three people experience it, most often in their teens and twenties.
Scientists aren't sure exactly why it happens. One idea is that the brain's "this is familiar" signal fires without a real memory behind it. Another is that the place resembles somewhere you've been but forgot, such as a room with a similar layout. Many scientists think déjà vu shows the brain checking its memory and catching the error, which is why you know the feeling isn't real.
It's harmless, lasts only a few seconds, and may happen more when you're tired or stressed.
See a doctor if it happens very often, or comes with blank spells, strange smells or tastes, confusion, or moments you can't remember afterwards. Déjà vu can sometimes be part of a focal (temporal lobe) seizure.
Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#dejavu #brain #bodyfacts #health #Shorts
```
- Tags: `deja vu, what is deja vu, why do we get deja vu, deja vu explained, brain, memory, temporal lobe, why does my body do that, brain facts, sketch clinic`

### ep55-deja-vu — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep55-deja-vu/ep55-deja-vu-es.mp4`
- Video language: Spanish
- Subtitles file: `ep55-deja-vu/ep55-deja-vu-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Qué pasa de verdad en tu cerebro con el déjà vu? #Shorts`
- Description:
```
Entras en un cuarto y de repente sientes que ya viviste ese momento exacto, aunque sabes que no. Eso es el déjà vu, que en francés significa "ya visto".
Lo experimentan dos de cada tres personas, sobre todo adolescentes y jóvenes.
Los científicos no saben exactamente por qué ocurre. Una idea es que la señal de "esto me suena" del cerebro se activa sin un recuerdo real detrás. Otra es que el lugar se parece a uno que visitaste y olvidaste, como un cuarto con una distribución similar. Muchos científicos creen que el déjà vu muestra al cerebro revisando su memoria y detectando el error: por eso sabes que la sensación no es real.
Es inofensivo, dura solo unos segundos y puede aparecer más cuando estás cansado o estresado.
Ve al médico si ocurre muy a menudo o viene con ausencias, olores o sabores extraños, confusión o momentos que no recuerdas después. A veces el déjà vu forma parte de una crisis epiléptica focal (del lóbulo temporal).
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#dejavu #cerebro #cuerpohumano #salud #Shorts
```
- Tags: `déjà vu, qué es el déjà vu, por qué ocurre el déjà vu, déjà vu explicado, cerebro, memoria, lóbulo temporal, cuerpo humano, curiosidades del cerebro, sketch clinic`

### ep55-deja-vu — French  *(Phase 2 — only if the user asks)*
- File: `ep55-deja-vu/ep55-deja-vu-fr.mp4`
- Video language: French
- Subtitles file: `ep55-deja-vu/ep55-deja-vu-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Déjà-vu : que se passe-t-il vraiment dans ton cerveau ? #Shorts`
- Description:
```
Tu entres dans une pièce et tu as soudain l'impression d'avoir déjà vécu ce moment exact, alors que tu sais que non. C'est le déjà-vu.
Environ deux personnes sur trois le vivent, surtout les ados et les jeunes adultes.
Les scientifiques ne savent pas exactement pourquoi. Une idée : le signal « ça m'est familier » du cerveau s'allume sans vrai souvenir derrière. Une autre : l'endroit ressemble à un lieu que tu as oublié, comme une pièce agencée de la même façon. Beaucoup de scientifiques pensent que le déjà-vu montre le cerveau en train de vérifier sa mémoire et de repérer l'erreur : c'est pour ça que tu sais que la sensation est fausse.
C'est sans danger, ça ne dure que quelques secondes, et ça arrive peut-être plus quand tu es fatigué ou stressé.
Consulte si ça arrive très souvent, ou avec des absences, des odeurs ou goûts bizarres, de la confusion, ou des moments dont tu ne te souviens pas. Le déjà-vu peut parfois faire partie d'une crise d'épilepsie focale (du lobe temporal).
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#dejavu #cerveau #corpshumain #santé #Shorts
```
- Tags: `déjà-vu, c'est quoi le déjà-vu, pourquoi on a des déjà-vu, déjà-vu explication, cerveau, mémoire, lobe temporal, corps humain, le saviez-vous, sketch clinic`

### ep55-deja-vu — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep55-deja-vu/ep55-deja-vu-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep55-deja-vu/ep55-deja-vu-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `デジャヴのとき脳で何が起きている？ #Shorts`
- Description:
```
初めての場所なのに「前にもこれ、あった」と感じる。でもそんなはずはない。それがデジャヴ（既視感）です。フランス語で「すでに見た」という意味。
3人に2人ほどが経験し、10〜20代に多いと言われます。
原因ははっきりしていません。一説では、脳の「見覚えがある」という信号が、本当の記憶なしに働いてしまうのだとか。別の説では、今いる場所が、忘れてしまったどこかと配置が似ているのかもしれません。脳が記憶をチェックして間違いに気づいている、と考える研究者も多く、だから「本当じゃない」とわかるのです。
害はなく、続くのは数秒だけ。疲れやストレスがあると起こりやすいとも言われます。
とても頻繁に起こる、または意識がとぶ、変なにおいや味がする、混乱する、あとで覚えていない、といった症状をともなうなら受診を。デジャヴが焦点てんかん（側頭葉てんかん）の発作の一部であることもあります。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#デジャヴ #既視感 #脳の不思議 #健康 #Shorts
```
- Tags: `デジャヴ, デジャブ, 既視感, デジャヴ 原因, 脳, 記憶, 側頭葉, 体の不思議, 脳の雑学, sketch clinic`

### ep56-stethoscope — English
- File: `ep56-stethoscope/ep56-stethoscope-en.mp4`
- Video language: English
- Subtitles file: `ep56-stethoscope/ep56-stethoscope-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `The Doctor Who Invented the Stethoscope to Avoid an Awkward Moment #Shorts`
- Description:
```
In 1816, at the Necker Hospital in Paris, Dr René Laennec was examining a young woman with heart trouble. Doctors then listened by pressing an ear directly on the patient's chest, and he felt that would be improper.
So he rolled paper into a tight tube, put one end on her chest and the other to his ear, and heard her heart more clearly than he ever had with his bare ear.
He went on to make a hollow wooden tube and named it the stethoscope, from the Greek stethos (chest) and skopein (to examine). His 1819 book, De l'auscultation médiate, taught doctors to recognise heart and lung diseases such as tuberculosis by sound.
The twist: Laennec himself died of tuberculosis in 1826, aged 45. Two-earpiece stethoscopes arrived in the 1850s.
Sources: https://www.britannica.com/biography/Rene-Laennec ; https://www.lindahall.org/rene-theophile-hyacinthe-laennec ; https://collection.sciencemuseum.org.uk/objects/co90986/laennecs-stethoscope-stethoscope-monaural-stethoscope
Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#stethoscope #medicalhistory #history #doctor #Shorts
```
- Tags: `stethoscope, history of the stethoscope, Laennec, René Laennec, medical history, history of medicine, who invented the stethoscope, tuberculosis, doctor facts, sketch clinic`

### ep56-stethoscope — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep56-stethoscope/ep56-stethoscope-es.mp4`
- Video language: Spanish
- Subtitles file: `ep56-stethoscope/ep56-stethoscope-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `El médico que inventó el estetoscopio por un momento incómodo #Shorts`
- Description:
```
En 1816, en el Hospital Necker de París, el doctor René Laennec examinaba a una joven con problemas de corazón. Entonces los médicos escuchaban apoyando la oreja directamente en el pecho, y a él le pareció indecoroso.
Así que enrolló papel en un tubo apretado, puso un extremo en su pecho y el otro en su oído, y oyó su corazón más claro que nunca.
Después hizo un tubo hueco de madera y lo llamó estetoscopio, del griego stethos (pecho) y skopein (examinar). Su libro de 1819, De l'auscultation médiate, enseñó a reconocer por el sonido enfermedades del corazón y del pulmón como la tuberculosis.
El giro: el propio Laennec murió de tuberculosis en 1826, con 45 años. Los estetoscopios de dos auriculares llegaron en la década de 1850.
Fuentes: https://www.britannica.com/biography/Rene-Laennec ; https://www.lindahall.org/rene-theophile-hyacinthe-laennec ; https://collection.sciencemuseum.org.uk/objects/co90986/laennecs-stethoscope-stethoscope-monaural-stethoscope
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#estetoscopio #historiadelamedicina #historia #medicina #Shorts
```
- Tags: `estetoscopio, historia del estetoscopio, Laennec, René Laennec, historia de la medicina, quién inventó el estetoscopio, tuberculosis, curiosidades médicas, medicina, sketch clinic`

### ep56-stethoscope — French  *(Phase 2 — only if the user asks)*
- File: `ep56-stethoscope/ep56-stethoscope-fr.mp4`
- Video language: French
- Subtitles file: `ep56-stethoscope/ep56-stethoscope-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Le médecin qui a inventé le stéthoscope par gêne #Shorts`
- Description:
```
En 1816, à l'hôpital Necker de Paris, le docteur René Laennec examine une jeune femme malade du cœur. À l'époque, on écoutait en collant l'oreille directement sur la poitrine, et il trouvait ça inconvenant.
Alors il roule du papier en tube serré, pose un bout sur sa poitrine et l'autre à son oreille, et entend son cœur plus clairement que jamais.
Il fabrique ensuite un tube creux en bois et le baptise stéthoscope, du grec stethos (poitrine) et skopein (examiner). Son livre de 1819, De l'auscultation médiate, apprend aux médecins à reconnaître au son les maladies du cœur et des poumons, comme la tuberculose.
Le plus étrange : Laennec lui-même est mort de la tuberculose en 1826, à 45 ans. Les stéthoscopes à deux embouts arrivent dans les années 1850.
Sources : https://www.britannica.com/biography/Rene-Laennec ; https://www.lindahall.org/rene-theophile-hyacinthe-laennec ; https://collection.sciencemuseum.org.uk/objects/co90986/laennecs-stethoscope-stethoscope-monaural-stethoscope
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#stéthoscope #histoiredelamédecine #histoire #médecine #Shorts
```
- Tags: `stéthoscope, histoire du stéthoscope, Laennec, René Laennec, histoire de la médecine, qui a inventé le stéthoscope, tuberculose, hôpital Necker, le saviez-vous, sketch clinic`

### ep56-stethoscope — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep56-stethoscope/ep56-stethoscope-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep56-stethoscope/ep56-stethoscope-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `聴診器を発明した医師、きっかけは「気まずさ」だった #Shorts`
- Description:
```
1816年、パリのネッケル病院。医師ルネ・ラエネックは、心臓の悪い若い女性を診察していました。当時は患者の胸に直接耳を当てて音を聴くのが普通でしたが、彼はそれを不適切だと感じました。
そこで紙を固く丸めて筒にし、片方を胸に、もう片方を耳に当てると、心臓の音がそれまでよりはっきり聞こえたのです。
その後、木製の筒に改良し、ギリシャ語の「胸（stethos）」と「調べる（skopein）」から「ステトスコープ（聴診器）」と名づけました。1819年の著書『間接聴診法』で、結核など心臓や肺の病気を音で聴き分ける方法を広めました。
皮肉なことに、ラエネック自身も1826年、45歳で結核により亡くなりました。両耳で聴く聴診器が登場したのは1850年代です。
出典: https://www.britannica.com/biography/Rene-Laennec ; https://www.lindahall.org/rene-theophile-hyacinthe-laennec ; https://collection.sciencemuseum.org.uk/objects/co90986/laennecs-stethoscope-stethoscope-monaural-stethoscope
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#聴診器 #医学の歴史 #歴史 #雑学 #Shorts
```
- Tags: `聴診器, 聴診器の歴史, ラエネック, 医学の歴史, 医療の歴史, 聴診器 発明, 結核, 雑学, 歴史, sketch clinic`

### ep57-cold-runny-nose — English
- File: `ep57-cold-runny-nose/ep57-cold-runny-nose-en.mp4`
- Video language: English
- Subtitles file: `ep57-cold-runny-nose/ep57-cold-runny-nose-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Does Your Nose Run in the Cold? (It's Not a Cold) #Shorts`
- Description:
```
Your nose runs in the cold... but you're not sick.
Your nose is an air heater: it warms and moistens every breath before it reaches your lungs. Cold, dry air makes that hard work, so nerves in the nose sense the chill and trigger glands to make extra watery mucus. There's too much to hold, so it drips. Doctors call it cold-induced rhinitis, nicknamed skier's nose.
The weird part: some of the drip isn't mucus at all. Warm, moist breath cools at the cold tip of your nose and condenses into water, like fog on a window.
It's harmless and stops soon after you warm up. Covering your nose and mouth with a scarf helps.
See a doctor if a runny nose lasts more than 3 weeks, comes with a high fever or face pain, or is bloody or only from one side. If clear fluid drips from your nose after a head injury, get urgent help.
Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#runnynose #winter #bodyfacts #howthebodyworks #Shorts
```
- Tags: `runny nose in the cold, why does my nose run when it's cold, cold-induced rhinitis, skier's nose, runny nose, winter health, condensation, mucus, body facts, sketch clinic`

### ep57-cold-runny-nose — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep57-cold-runny-nose/ep57-cold-runny-nose-es.mp4`
- Video language: Spanish
- Subtitles file: `ep57-cold-runny-nose/ep57-cold-runny-nose-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué gotea la nariz con el frío? (No es un resfriado) #Shorts`
- Description:
```
Te gotea la nariz con el frío... pero no estás enfermo.
Tu nariz es un calentador de aire: calienta y humedece cada respiración antes de llegar a los pulmones. El aire frío y seco cuesta más, así que los nervios de la nariz notan el frío y hacen que las glándulas produzcan más moco líquido. Es demasiado y gotea. Los médicos lo llaman rinitis inducida por el frío, o nariz de esquiador.
Lo curioso: parte del goteo ni siquiera es moco. El aliento cálido y húmedo se enfría en la punta de la nariz y se condensa en agua, como el vaho en una ventana.
Es inofensivo y para poco después de entrar en calor. Taparte la nariz y la boca con una bufanda ayuda.
Ve al médico si el goteo dura más de 3 semanas, viene con fiebre alta o dolor en la cara, o es con sangre o de un solo lado. Si sale líquido claro de la nariz tras un golpe en la cabeza, busca ayuda urgente.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#nariz #invierno #cuerpohumano #salud #Shorts
```
- Tags: `nariz que gotea con el frío, por qué gotea la nariz con el frío, rinitis por frío, nariz de esquiador, moco, invierno, condensación, salud, cuerpo humano, sketch clinic`

### ep57-cold-runny-nose — French  *(Phase 2 — only if the user asks)*
- File: `ep57-cold-runny-nose/ep57-cold-runny-nose-fr.mp4`
- Video language: French
- Subtitles file: `ep57-cold-runny-nose/ep57-cold-runny-nose-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi le nez coule-t-il dans le froid ? (Ce n'est pas un rhume) #Shorts`
- Description:
```
Ton nez coule dans le froid... mais tu n'es pas malade.
Ton nez est un radiateur à air : il réchauffe et humidifie chaque inspiration avant qu'elle n'atteigne tes poumons. L'air froid et sec, c'est du travail : les nerfs du nez sentent le froid et poussent les glandes à produire plus de mucus liquide. C'est trop, alors ça coule. Les médecins parlent de rhinite induite par le froid, surnommée le nez du skieur.
Le plus étrange : une partie des gouttes n'est même pas du mucus. Ton souffle chaud et humide se refroidit au bout du nez et se condense en eau, comme la buée sur une vitre.
C'est sans danger et ça s'arrête peu après que tu te réchauffes. Couvrir ton nez et ta bouche avec une écharpe aide.
Consulte si ton nez coule plus de 3 semaines, avec une forte fièvre ou une douleur au visage, ou si c'est avec du sang ou d'un seul côté. Si un liquide clair coule du nez après un coup à la tête, va aux urgences.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#nez #hiver #corpshumain #santé #Shorts
```
- Tags: `nez qui coule dans le froid, pourquoi le nez coule quand il fait froid, rhinite au froid, nez du skieur, mucus, hiver, condensation, santé, corps humain, sketch clinic`

### ep57-cold-runny-nose — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep57-cold-runny-nose/ep57-cold-runny-nose-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep57-cold-runny-nose/ep57-cold-runny-nose-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `寒いと鼻水が出るのはなぜ？かぜじゃない！ #Shorts`
- Description:
```
寒いと鼻水が出る…でも、かぜではありません。
鼻は空気のヒーター。吸った空気を温めて湿らせてから肺へ送ります。冷たく乾いた空気は大仕事なので、鼻の神経が寒さを感じ、腺にさらさらの粘液を増やすよう指令を出します。あふれた分がポタリ。医学では寒冷性鼻炎（スキーヤーの鼻）と呼ばれます。
不思議なのは、しずくの一部は鼻水ですらないこと。温かく湿った息が冷えた鼻先で冷やされ、水滴になります。窓のくもりと同じ仕組みです。
無害で、体が温まればすぐ止まります。マフラーで鼻と口を覆うのも効果的。
鼻水が3週間以上続く、高熱や顔の痛みがある、血が混じる、片側だけ出る場合は受診を。頭を打ったあとに透明な液が鼻から出るなら、すぐに救急へ。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#鼻水 #冬 #体の雑学 #健康 #Shorts
```
- Tags: `鼻水, 寒いと鼻水, 寒冷性鼻炎, スキーヤーの鼻, 冬の健康, 結露, 粘液, 体の雑学, 健康, sketch clinic`

### ep58-heart-skip — English
- File: `ep58-heart-skip/ep58-heart-skip-en.mp4`
- Video language: English
- Subtitles file: `ep58-heart-skip/ep58-heart-skip-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Your Heart Didn't Skip a Beat. It Beat Too Early. #Shorts`
- Description:
```
Your heart didn't skip a beat. It beat too early.
Normally a tiny natural pacemaker in your heart fires and sets a steady rhythm. Sometimes another spot fires early instead. It's called an ectopic beat, and almost everyone has them.
The weird part: you rarely feel the early beat itself. You feel the pause after it, and then a big thump, because the heart has filled with extra blood during the pause.
Common triggers include caffeine, alcohol, poor sleep, stress and nicotine. Most of the time ectopic beats are harmless.
See a doctor if they keep happening, get worse, last a long time, or you have a heart condition. If palpitations come with chest pain, shortness of breath, dizziness or fainting, call emergency services.
Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#heart #palpitations #bodyfacts #howthebodyworks #Shorts
```
- Tags: `heart skips a beat, why does my heart skip a beat, ectopic beats, heart palpitations, premature beats, PVC, heart rhythm, heart health, body facts, sketch clinic`

### ep58-heart-skip — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep58-heart-skip/ep58-heart-skip-es.mp4`
- Video language: Spanish
- Subtitles file: `ep58-heart-skip/ep58-heart-skip-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `Tu corazón no se saltó un latido: latió antes de tiempo #Shorts`
- Description:
```
Tu corazón no se saltó un latido. Latió antes de tiempo.
Normalmente, un pequeño marcapasos natural del corazón se activa y marca un ritmo constante. A veces, otro punto se activa antes. Se llama latido ectópico, y casi todo el mundo los tiene.
Lo curioso: casi nunca notas el latido temprano. Notas la pausa que viene después y luego un golpe fuerte, porque el corazón se llenó de más sangre durante la pausa.
Desencadenantes comunes: cafeína, alcohol, dormir mal, estrés y nicotina. Casi siempre son inofensivos.
Ve al médico si se repiten, empeoran, duran mucho o tienes una enfermedad del corazón. Si las palpitaciones vienen con dolor en el pecho, falta de aire, mareo o desmayo, llama a emergencias.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#corazón #palpitaciones #cuerpohumano #salud #Shorts
```
- Tags: `el corazón se salta un latido, latido ectópico, palpitaciones, extrasístoles, ritmo cardíaco, corazón, salud del corazón, cuerpo humano, salud, sketch clinic`

### ep58-heart-skip — French  *(Phase 2 — only if the user asks)*
- File: `ep58-heart-skip/ep58-heart-skip-fr.mp4`
- Video language: French
- Subtitles file: `ep58-heart-skip/ep58-heart-skip-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Ton cœur n'a pas sauté un battement : il a battu trop tôt #Shorts`
- Description:
```
Ton cœur n'a pas sauté un battement. Il a battu trop tôt.
Normalement, un petit stimulateur naturel dans ton cœur s'active et donne un rythme régulier. Parfois, un autre endroit s'active trop tôt. C'est une extrasystole, et presque tout le monde en a.
Le plus étrange : tu sens rarement le battement précoce lui-même. Tu sens la pause qui suit, puis un gros coup, car le cœur s'est rempli de plus de sang pendant la pause.
Déclencheurs fréquents : caféine, alcool, manque de sommeil, stress et nicotine. La plupart du temps, c'est sans danger.
Consulte si elles reviennent souvent, s'aggravent, durent longtemps ou si tu as une maladie cardiaque. Si les palpitations s'accompagnent d'une douleur thoracique, d'un essoufflement, de vertiges ou d'un malaise, appelle les urgences.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#cœur #palpitations #corpshumain #santé #Shorts
```
- Tags: `cœur qui saute un battement, extrasystole, palpitations, rythme cardiaque, cœur, santé du cœur, battement précoce, corps humain, santé, sketch clinic`

### ep58-heart-skip — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep58-heart-skip/ep58-heart-skip-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep58-heart-skip/ep58-heart-skip-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `脈がとんだ？実は「早く打った」だけ #Shorts`
- Description:
```
脈がとんだ？実は心臓は早く打っただけ。
ふだんは心臓の小さな天然のペースメーカーが電気を出し、一定のリズムをつくります。ときどき別の場所が早めに電気を出すことがあり、これを期外収縮と呼びます。ほとんどの人に起きます。
不思議なのは、早い拍動そのものはほとんど感じないこと。感じるのはそのあとの「間」と、続くドクンという強い拍動です。間のあいだに心臓へ血がたっぷりたまるためです。
よくある引き金はカフェイン、お酒、寝不足、ストレス、たばこ。たいていは心配いりません。
何度も起きる、悪化する、長く続く、心臓の持病がある場合は受診を。胸の痛み、息苦しさ、めまい、失神をともなう場合はすぐ救急車を呼んでください。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#心臓 #動悸 #体の雑学 #健康 #Shorts
```
- Tags: `脈がとぶ, 期外収縮, 動悸, 不整脈, 心臓, 心臓の健康, 脈が飛ぶ 原因, 体の雑学, 健康, sketch clinic`

### ep59-jenner-vaccine — English
- File: `ep59-jenner-vaccine/ep59-jenner-vaccine-en.mp4`
- Video language: English
- Subtitles file: `ep59-jenner-vaccine/ep59-jenner-vaccine-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `The First Vaccine Was Tested on an 8-Year-Old Boy #Shorts`
- Description:
```
On 14 May 1796, in Berkeley, England, country doctor Edward Jenner tested a farm belief: milkmaids who caught mild cowpox seemed protected from deadly smallpox.
He took fluid from a cowpox sore on the hand of milkmaid Sarah Nelmes and scratched it into the arm of 8-year-old James Phipps. James had a mild fever and recovered.
In July 1796, Jenner deliberately exposed him to smallpox material. James never developed the disease. An experiment like this on a child would never be allowed today.
The Royal Society turned down his first report, so in 1798 Jenner published it himself, and vaccination spread worldwide within a few years. Jenner was not the first to try cowpox (farmer Benjamin Jesty did in 1774), but he was the first to test it and publish the evidence.
The word vaccine comes from Latin vacca, cow. In 1980, the World Health Assembly declared smallpox eradicated.
Sources: https://www.nlm.nih.gov/exhibition/smallpox/sp_vaccination.html ; https://historyofvaccines.org/history/edward-jenner-frs-frcpe/timeline/ ; https://www.who.int/health-topics/smallpox
Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#vaccine #medicalhistory #history #smallpox #Shorts
```
- Tags: `first vaccine, Edward Jenner, smallpox, cowpox, history of vaccines, medical history, history of medicine, James Phipps, vaccine history, sketch clinic`

### ep59-jenner-vaccine — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep59-jenner-vaccine/ep59-jenner-vaccine-es.mp4`
- Video language: Spanish
- Subtitles file: `ep59-jenner-vaccine/ep59-jenner-vaccine-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `La primera vacuna se probó en un niño de 8 años #Shorts`
- Description:
```
El 14 de mayo de 1796, en Berkeley (Inglaterra), el médico rural Edward Jenner puso a prueba una creencia de los granjeros: las lecheras que pillaban la leve viruela bovina parecían protegidas de la mortal viruela.
Tomó líquido de una llaga en la mano de la lechera Sarah Nelmes y lo raspó en el brazo de James Phipps, de 8 años. James tuvo algo de fiebre y se recuperó.
En julio de 1796, Jenner lo expuso a propósito a material de viruela. James nunca enfermó. Hoy un experimento así con un niño no estaría permitido.
La Royal Society rechazó su primer informe, así que en 1798 Jenner lo publicó por su cuenta, y la vacunación se extendió por el mundo en pocos años. No fue el primero en usar la viruela bovina (el granjero Benjamin Jesty lo hizo en 1774), pero sí el primero en probarlo y publicar las pruebas.
La palabra vacuna viene del latín vacca, vaca. En 1980, la Asamblea Mundial de la Salud declaró erradicada la viruela.
Fuentes: https://www.nlm.nih.gov/exhibition/smallpox/sp_vaccination.html ; https://historyofvaccines.org/history/edward-jenner-frs-frcpe/timeline/ ; https://www.who.int/health-topics/smallpox
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#vacuna #historiadelamedicina #historia #viruela #Shorts
```
- Tags: `primera vacuna, Edward Jenner, viruela, viruela bovina, historia de las vacunas, historia de la medicina, James Phipps, curiosidades médicas, medicina, sketch clinic`

### ep59-jenner-vaccine — French  *(Phase 2 — only if the user asks)*
- File: `ep59-jenner-vaccine/ep59-jenner-vaccine-fr.mp4`
- Video language: French
- Subtitles file: `ep59-jenner-vaccine/ep59-jenner-vaccine-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Le premier vaccin a été testé sur un garçon de 8 ans #Shorts`
- Description:
```
Le 14 mai 1796, à Berkeley (Angleterre), le médecin de campagne Edward Jenner teste une croyance de fermiers : les trayeuses qui attrapaient la vaccine (variole de la vache), bénigne, semblaient protégées de la terrible variole.
Il prélève le liquide d'une pustule sur la main de la trayeuse Sarah Nelmes et l'insère par une égratignure dans le bras de James Phipps, 8 ans. James a un peu de fièvre, puis se rétablit.
En juillet 1796, Jenner l'expose volontairement à de la matière variolique. James ne tombe jamais malade. Une telle expérience sur un enfant serait interdite aujourd'hui.
La Royal Society refuse son premier rapport : Jenner le publie lui-même en 1798, et la vaccination se répand dans le monde en quelques années. Il n'était pas le premier à utiliser la vaccine (le fermier Benjamin Jesty l'avait fait en 1774), mais le premier à la tester et à publier les preuves.
Le mot vaccin vient du latin vacca, vache. En 1980, l'Assemblée mondiale de la santé a déclaré la variole éradiquée.
Sources : https://www.nlm.nih.gov/exhibition/smallpox/sp_vaccination.html ; https://historyofvaccines.org/history/edward-jenner-frs-frcpe/timeline/ ; https://www.who.int/health-topics/smallpox
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#vaccin #histoiredelamédecine #histoire #variole #Shorts
```
- Tags: `premier vaccin, Edward Jenner, variole, vaccine, histoire des vaccins, histoire de la médecine, James Phipps, le saviez-vous, médecine, sketch clinic`

### ep59-jenner-vaccine — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep59-jenner-vaccine/ep59-jenner-vaccine-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep59-jenner-vaccine/ep59-jenner-vaccine-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `世界初のワクチンは8歳の少年で試された #Shorts`
- Description:
```
1796年5月14日、イギリスのバークレー。田舎の医師エドワード・ジェンナーは、農民の言い伝えを確かめようとしました。「牛から軽い牛痘にかかった乳しぼりの女性は、恐ろしい天然痘にかからない」。
彼は乳しぼりのサラ・ネルムズの手の水ぶくれから液をとり、8歳のジェームズ・フィップスの腕に小さな傷をつけて入れました。少年は少し熱が出ましたが回復しました。
同じ年の7月、ジェンナーはわざと天然痘の膿を接種しましたが、少年は発病しませんでした。子どもでのこうした実験は、今なら決して許されません。
王立協会は最初の報告を受け入れなかったため、ジェンナーは1798年に自費で出版。種痘は数年のうちに世界へ広まりました。牛痘を最初に試したのは彼ではありません（1774年に農夫ベンジャミン・ジェスティが実施）が、実験で確かめて証拠を発表したのはジェンナーが最初です。
「ワクチン」はラテン語の vacca（牛）が語源。1980年、世界保健総会は天然痘の根絶を宣言しました。
出典: https://www.nlm.nih.gov/exhibition/smallpox/sp_vaccination.html ; https://historyofvaccines.org/history/edward-jenner-frs-frcpe/timeline/ ; https://www.who.int/health-topics/smallpox
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#ワクチン #医学の歴史 #歴史 #天然痘 #Shorts
```
- Tags: `ワクチン, ジェンナー, 天然痘, 牛痘, 種痘, ワクチンの歴史, 医学の歴史, 雑学, 歴史, sketch clinic`

### ep60-fever-chills — English
- File: `ep60-fever-chills/ep60-fever-chills-en.mp4`
- Video language: English
- Subtitles file: `ep60-fever-chills/ep60-fever-chills-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Do You Shiver With a Fever? (Your Brain Did It) #Shorts`
- Description:
```
You're burning up with fever... so why are you freezing?
Your brain has a thermostat, the hypothalamus, that keeps you near 37°C (98.6°F). When you're fighting an infection, immune signals tell it to turn the setting up, for example to 39°C (102°F).
The weird part: your body is still at 37°C, so your brain thinks you're too cold. It makes heat: your muscles shiver, you get goosebumps, and blood vessels in your skin tighten, so your hands feel cold. That's the chills.
When the fever breaks, the setting drops. Now you feel hot and start to sweat to cool down.
Fever is part of how your body fights infection. Rest and drink plenty of fluids; paracetamol or ibuprofen can help if you feel unwell (follow the label).
See a doctor quickly if a baby under 3 months has a temperature of 38°C (100.4°F) or higher, or if a fever lasts more than 3 days. Call emergency services for a stiff neck, confusion, trouble breathing, a rash that doesn't fade when you press a glass on it, or uncontrollable shaking with feeling very unwell.
Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#fever #chills #bodyfacts #howthebodyworks #Shorts
```
- Tags: `why do you shiver with a fever, fever chills, chills, fever, hypothalamus, body temperature, why am i cold with a fever, how the body works, body facts, sketch clinic`

### ep60-fever-chills — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep60-fever-chills/ep60-fever-chills-es.mp4`
- Video language: Spanish
- Subtitles file: `ep60-fever-chills/ep60-fever-chills-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué tiemblas con fiebre? (Tu cerebro lo hizo) #Shorts`
- Description:
```
Ardes de fiebre... ¿por qué estás temblando de frío?
Tu cerebro tiene un termostato, el hipotálamo, que te mantiene cerca de 37 °C. Cuando combates una infección, las señales del sistema inmune le ordenan subir el ajuste, por ejemplo a 39 °C.
Lo curioso: tu cuerpo sigue a 37 °C, así que el cerebro cree que tienes demasiado frío. Fabrica calor: los músculos tiemblan, se te pone la piel de gallina y los vasos de la piel se cierran, por eso tienes las manos frías. Eso son los escalofríos.
Cuando la fiebre baja, el ajuste desciende. Ahora sientes calor y sudas para enfriarte.
La fiebre es parte de cómo el cuerpo combate la infección. Descansa y bebe muchos líquidos; el paracetamol o el ibuprofeno pueden ayudar si te encuentras mal (sigue el prospecto).
Ve al médico pronto si un bebé de menos de 3 meses tiene 38 °C o más, o si la fiebre dura más de 3 días. Llama a emergencias si hay rigidez de cuello, confusión, dificultad para respirar, una mancha que no desaparece al presionar un vaso o temblores incontrolables con gran malestar.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#fiebre #escalofríos #cuerpohumano #salud #Shorts
```
- Tags: `por qué tiemblo con fiebre, escalofríos, fiebre, fiebre y frío, hipotálamo, temperatura corporal, cuerpo humano, datos del cuerpo, salud, sketch clinic`

### ep60-fever-chills — French  *(Phase 2 — only if the user asks)*
- File: `ep60-fever-chills/ep60-fever-chills-fr.mp4`
- Video language: French
- Subtitles file: `ep60-fever-chills/ep60-fever-chills-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi on grelotte avec de la fièvre ? (C'est ton cerveau) #Shorts`
- Description:
```
Tu brûles de fièvre… alors pourquoi tu grelottes ?
Ton cerveau a un thermostat, l'hypothalamus, qui te garde vers 37 °C. Face à une infection, des signaux du système immunitaire lui demandent de monter le réglage, disons à 39 °C.
Le plus étrange : ton corps est encore à 37 °C, donc ton cerveau croit que tu as trop froid. Il fabrique de la chaleur : tes muscles grelottent, tu as la chair de poule et les vaisseaux de la peau se serrent, d'où les mains froides. Ce sont les frissons.
Quand la fièvre tombe, le réglage redescend. Là, tu as chaud et tu transpires pour te rafraîchir.
La fièvre fait partie de la défense contre l'infection. Repose-toi et bois beaucoup ; le paracétamol ou l'ibuprofène peuvent soulager si tu te sens mal (respecte la notice).
Consulte vite si un bébé de moins de 3 mois a 38 °C ou plus, ou si une fièvre dure plus de 3 jours. Appelle les urgences en cas de nuque raide, de confusion, de difficulté à respirer, de taches qui ne s'effacent pas sous la pression d'un verre, ou de tremblements incontrôlables avec un grand malaise.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#fièvre #frissons #corpshumain #santé #Shorts
```
- Tags: `pourquoi on grelotte avec de la fièvre, frissons, fièvre, fièvre et froid, hypothalamus, température corporelle, corps humain, comment marche le corps, santé, sketch clinic`

### ep60-fever-chills — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep60-fever-chills/ep60-fever-chills-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep60-fever-chills/ep60-fever-chills-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `熱なのに寒気がするワケ（犯人は脳）#Shorts`
- Description:
```
熱があるのに、なぜ寒くてふるえるの？
脳には体温の調節役「視床下部」があり、体温を37℃前後に保っています。感染と戦うとき、免疫のシグナルがこの設定温度を、たとえば39℃へ引き上げます。
不思議なのは、体はまだ37℃のままなので、脳が「寒すぎる」と判断すること。そこで熱をつくります。筋肉がふるえ、鳥肌が立ち、皮膚の血管が縮んで手が冷たくなる。これが寒気（悪寒）です。
熱が下がり始めると設定も下がり、今度は暑くなって汗をかき、体を冷やします。
発熱は体が感染と戦うしくみの一部です。休んで水分をしっかりとりましょう。つらいときは解熱鎮痛薬（用法を守って）も役立ちます。
生後3か月未満の赤ちゃんが38℃以上ある場合や、熱が3日以上続く場合は早めに受診を。首のこわばり、意識の混乱、息苦しさ、押しても消えない発疹、強いふるえと激しいだるさがある場合はすぐ救急車を呼んでください。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#発熱 #寒気 #体の雑学 #健康 #Shorts
```
- Tags: `熱なのに寒気, 悪寒, 寒気, 発熱, 視床下部, 体温, 熱 ふるえ 原因, 体の雑学, 健康, sketch clinic`

### ep61-penicillin — English
- File: `ep61-penicillin/ep61-penicillin-en.mp4`
- Video language: English
- Subtitles file: `ep61-penicillin/ep61-penicillin-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `How Penicillin Was Discovered by Accident (A Mold Ruined His Experiment) #Shorts`
- Description:
```
In September 1928, Alexander Fleming came back from a summer break to his lab at St Mary's Hospital in London. One culture dish of Staphylococcus bacteria had been contaminated by a Penicillium mold, and around the mold the bacteria had died away.
The mold was releasing a substance that killed bacteria. Fleming called it penicillin and published his findings in 1929, but he could not purify it in useful amounts, and for about a decade it was barely used as a medicine.
From 1939, Howard Florey, Ernst Chain and their team in Oxford purified it; in 1940 it cured infected mice. On 12 February 1941 their first patient, police officer Albert Alexander, began to improve, but the tiny supply ran out and he died. Mass production during World War II then saved countless lives, and Fleming, Florey and Chain shared the 1945 Nobel Prize.
The famous "spore blew in through an open window" story is unproven; historians think the mold may have come from a mycology lab one floor below.
Antibiotics treat bacterial infections, not viruses like colds or flu. Only take them as prescribed.
Sources: https://www.britannica.com/question/How-did-Alexander-Fleming-discover-penicillin ; https://www.ox.ac.uk/node/213547 ; https://www.mja.com.au/journal/2002/176/4/howard-florey-alexander-fleming-and-fairy-tale-penicillin
Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#penicillin #medicalhistory #history #antibiotics #Shorts
```
- Tags: `penicillin, Alexander Fleming, discovered by accident, first antibiotic, antibiotics, medical history, history of medicine, Howard Florey, science history, sketch clinic`

### ep61-penicillin — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep61-penicillin/ep61-penicillin-es.mp4`
- Video language: Spanish
- Subtitles file: `ep61-penicillin/ep61-penicillin-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `Cómo se descubrió la penicilina por accidente #Shorts`
- Description:
```
En septiembre de 1928, Alexander Fleming volvió de vacaciones a su laboratorio del Hospital St Mary's de Londres. Una placa con bacterias Staphylococcus se había contaminado con un moho Penicillium, y alrededor del moho las bacterias habían muerto.
El moho liberaba una sustancia que mataba bacterias. Fleming la llamó penicilina y publicó el hallazgo en 1929, pero no logró purificarla en cantidad útil y durante casi una década apenas se usó como medicamento.
Desde 1939, Howard Florey, Ernst Chain y su equipo en Oxford la purificaron; en 1940 curó a ratones infectados. El 12 de febrero de 1941, su primer paciente, el policía Albert Alexander, empezó a mejorar, pero la poca penicilina se acabó y murió. La producción masiva en la Segunda Guerra Mundial salvó después innumerables vidas, y Fleming, Florey y Chain compartieron el Nobel de 1945.
La famosa historia de la espora que entró por una ventana abierta no está probada; los historiadores creen que el moho pudo venir de un laboratorio de hongos del piso de abajo.
Los antibióticos tratan infecciones bacterianas, no virus como el resfriado o la gripe. Tómalos solo como te los receten.
Fuentes: https://www.britannica.com/question/How-did-Alexander-Fleming-discover-penicillin ; https://www.ox.ac.uk/node/213547 ; https://www.mja.com.au/journal/2002/176/4/howard-florey-alexander-fleming-and-fairy-tale-penicillin
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#penicilina #historiadelamedicina #historia #antibioticos #Shorts
```
- Tags: `penicilina, Alexander Fleming, descubrimiento accidental, primer antibiótico, antibióticos, historia de la medicina, Howard Florey, curiosidades médicas, ciencia, sketch clinic`

### ep61-penicillin — French  *(Phase 2 — only if the user asks)*
- File: `ep61-penicillin/ep61-penicillin-fr.mp4`
- Video language: French
- Subtitles file: `ep61-penicillin/ep61-penicillin-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Comment la pénicilline a été découverte par hasard #Shorts`
- Description:
```
En septembre 1928, Alexander Fleming rentre de vacances dans son laboratoire de l'hôpital St Mary's, à Londres. Une boîte de culture de staphylocoques a été contaminée par une moisissure Penicillium, et autour d'elle les bactéries ont disparu.
La moisissure libérait une substance qui tuait les bactéries. Fleming l'appelle pénicilline et publie en 1929, mais il ne parvient pas à la purifier en quantité utile : pendant près de dix ans, elle n'est presque pas utilisée comme médicament.
À partir de 1939, Howard Florey, Ernst Chain et leur équipe à Oxford la purifient ; en 1940, elle guérit des souris infectées. Le 12 février 1941, leur premier patient, le policier Albert Alexander, commence à aller mieux, mais le petit stock s'épuise et il meurt. La production de masse pendant la Seconde Guerre mondiale sauve ensuite d'innombrables vies, et Fleming, Florey et Chain partagent le prix Nobel 1945.
La célèbre histoire de la spore entrée par une fenêtre ouverte n'est pas prouvée ; les historiens pensent que la moisissure venait peut-être d'un labo de mycologie à l'étage du dessous.
Les antibiotiques traitent les infections bactériennes, pas les virus comme le rhume ou la grippe. À prendre uniquement sur prescription.
Sources : https://www.britannica.com/question/How-did-Alexander-Fleming-discover-penicillin ; https://www.ox.ac.uk/node/213547 ; https://www.mja.com.au/journal/2002/176/4/howard-florey-alexander-fleming-and-fairy-tale-penicillin
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#pénicilline #histoiredelamédecine #histoire #antibiotiques #Shorts
```
- Tags: `pénicilline, Alexander Fleming, découverte par hasard, premier antibiotique, antibiotiques, histoire de la médecine, Howard Florey, le saviez-vous, science, sketch clinic`

### ep61-penicillin — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep61-penicillin/ep61-penicillin-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep61-penicillin/ep61-penicillin-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `ペニシリンは偶然の発見だった（カビで実験が台無しに） #Shorts`
- Description:
```
1928年9月、アレクサンダー・フレミングは休暇からロンドンのセント・メアリー病院の研究室に戻りました。ブドウ球菌を培養していた皿の1枚にアオカビ（ペニシリウム）が生え、その周りだけ細菌が消えていました。
カビが細菌を殺す物質を出していたのです。フレミングはそれをペニシリンと名付け1929年に発表しましたが、役に立つ量を精製できず、約10年ほとんど薬として使われませんでした。
1939年からオックスフォードのフローリー、チェーンらのチームが精製に取り組み、1940年に感染したマウスを治療。1941年2月12日、最初の患者の警察官アルバート・アレクサンダーは回復しかけましたが、わずかな薬が尽きて亡くなりました。その後、第二次世界大戦中の大量生産で無数の命が救われ、1945年に3人はノーベル賞を共同受賞しました。
「開いた窓から胞子が飛び込んだ」という有名な話は確認されておらず、下の階のカビ研究室から来たという説があります。
抗生物質が効くのは細菌感染で、かぜやインフルエンザなどのウイルスには効きません。処方どおりに使いましょう。
出典: https://www.britannica.com/question/How-did-Alexander-Fleming-discover-penicillin ; https://www.ox.ac.uk/node/213547 ; https://www.mja.com.au/journal/2002/176/4/howard-florey-alexander-fleming-and-fairy-tale-penicillin
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#ペニシリン #医学の歴史 #歴史 #抗生物質 #Shorts
```
- Tags: `ペニシリン, フレミング, 偶然の発見, 抗生物質, 最初の抗生物質, 医学の歴史, アオカビ, 雑学, 歴史, sketch clinic`

### ep62-onion-tears — English
- File: `ep62-onion-tears/ep62-onion-tears-en.mp4`
- Video language: English
- Subtitles file: `ep62-onion-tears/ep62-onion-tears-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `What Really Happens When You Cut an Onion? (It's a Gas) #Shorts`
- Description:
```
Onions don't make you sad. They gas your eyes.
Each onion cell stores sulfur compounds and an enzyme, kept apart. When your knife bursts the cells, they mix and a chemical reaction starts. A second enzyme then makes syn-propanethial-S-oxide, an irritant gas that drifts up to your eyes.
The weird part: the sting isn't damage, it's an alarm. Nerves in the surface of your eye detect the gas, and a reflex floods your eye with tears to wash it away.
Fewer tears: chill the onion before cutting, use a sharp knife (it crushes fewer cells), and cut near a fan, extractor hood or open window.
If your eyes sting, rinse them with clean, cool water and don't rub. If pain, redness or blurry vision doesn't settle, get your eyes checked.
Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#onion #whydoonionsmakeyoucry #bodyfacts #howthebodyworks #Shorts
```
- Tags: `why do onions make you cry, cutting onions, onion tears, syn-propanethial-S-oxide, tears, eyes, kitchen science, how the body works, body facts, sketch clinic`

### ep62-onion-tears — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep62-onion-tears/ep62-onion-tears-es.mp4`
- Video language: Spanish
- Subtitles file: `ep62-onion-tears/ep62-onion-tears-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Qué pasa realmente al cortar una cebolla? (Es un gas) #Shorts`
- Description:
```
La cebolla no te pone triste. Te lanza un gas a los ojos.
Cada célula de cebolla guarda compuestos de azufre y una enzima, separados. Cuando el cuchillo rompe las células, se mezclan y empieza una reacción química. Otra enzima forma entonces el S-óxido de sin-propanotial, un gas irritante que sube hasta tus ojos.
Lo curioso: el ardor no es un daño, es una alarma. Los nervios de la superficie del ojo detectan el gas y un reflejo inunda el ojo de lágrimas para lavarlo.
Para llorar menos: enfría la cebolla antes de cortarla, usa un cuchillo afilado (rompe menos células) y corta cerca de un ventilador, una campana extractora o una ventana abierta.
Si te arden los ojos, enjuágalos con agua limpia y fresca y no los frotes. Si el dolor, el enrojecimiento o la visión borrosa no pasan, consulta.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#cebolla #lágrimas #cuerpohumano #ciencia #Shorts
```
- Tags: `por qué la cebolla hace llorar, cortar cebolla, lágrimas cebolla, gas de la cebolla, lágrimas, ojos, ciencia en la cocina, cuerpo humano, datos curiosos, sketch clinic`

### ep62-onion-tears — French  *(Phase 2 — only if the user asks)*
- File: `ep62-onion-tears/ep62-onion-tears-fr.mp4`
- Video language: French
- Subtitles file: `ep62-onion-tears/ep62-onion-tears-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Que se passe-t-il vraiment quand on coupe un oignon ? (C'est un gaz) #Shorts`
- Description:
```
L'oignon ne te rend pas triste. Il t'envoie un gaz dans les yeux.
Chaque cellule d'oignon garde des composés soufrés et une enzyme, bien séparés. Quand ton couteau éclate les cellules, tout se mélange et une réaction chimique démarre. Une seconde enzyme fabrique alors le S-oxyde de syn-propanethial, un gaz irritant qui monte vers tes yeux.
Le plus étrange : ça pique, mais ce n'est pas une blessure, c'est une alarme. Les nerfs à la surface de l'œil détectent le gaz, et un réflexe inonde l'œil de larmes pour le rincer.
Pour moins pleurer : mets l'oignon au frais avant de le couper, prends un couteau bien aiguisé (il écrase moins de cellules) et coupe près d'un ventilateur, d'une hotte ou d'une fenêtre ouverte.
Si tes yeux piquent, rince-les à l'eau propre et fraîche, sans frotter. Si la douleur, la rougeur ou la vision floue persistent, consulte.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#oignon #larmes #corpshumain #science #Shorts
```
- Tags: `pourquoi l'oignon fait pleurer, couper un oignon, larmes oignon, gaz de l'oignon, larmes, yeux, science en cuisine, corps humain, le saviez-vous, sketch clinic`

### ep62-onion-tears — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep62-onion-tears/ep62-onion-tears-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep62-onion-tears/ep62-onion-tears-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `玉ねぎで涙が出る本当の理由（正体はガス）#Shorts`
- Description:
```
玉ねぎで泣くのは悲しいからじゃない。目にガスが来ているんです。
玉ねぎの細胞には硫黄化合物と酵素が、別々にしまわれています。包丁で細胞がこわれると2つが混ざって化学反応が始まり、さらに別の酵素が「プロパンチアール-S-オキシド」という刺激性のガスをつくり、目まで立ちのぼります。
不思議なのは、このしみる感じはケガではなく「警報」だということ。目の表面の神経がガスを感知し、反射で涙があふれて洗い流します。
涙を減らすには：切る前に玉ねぎを冷やす、よく切れる包丁を使う（つぶれる細胞が減る）、換気扇や窓の近くで切る。
目がしみたら、こすらずにきれいな水で洗いましょう。痛み・充血・かすみが治まらなければ眼科を受診してください。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#玉ねぎ #涙 #体の雑学 #料理の科学 #Shorts
```
- Tags: `玉ねぎ 涙 理由, 玉ねぎ 目が痛い, 玉ねぎ 切る 涙, 催涙成分, 涙, 目, 料理の科学, 体の雑学, 雑学, sketch clinic`

### ep63-pee-color — English
- File: `ep63-pee-color/ep63-pee-color-en.mp4`
- Video language: English
- Subtitles file: `ep63-pee-color/ep63-pee-color-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Is Your Pee Yellow? (It's Old Blood Cells) #Shorts`
- Description:
```
Your pee is yellow because of old red blood cells.
Red blood cells wear out after about 120 days, and your body breaks down millions of them every second. Their red pigment (haem) is turned into a yellow one, bilirubin, which the liver sends into your gut in bile. Gut bacteria convert it into urobilinogen; scientists only identified the bacterial enzyme that does this (bilirubin reductase) in 2024. Some is absorbed back into your blood, filtered out by your kidneys, and becomes urobilin: the yellow in pee.
The weird part: the shade is a message about your water. Pale straw usually means you're well hydrated; dark yellow, strong-smelling pee is a sign to drink more.
Beets or blackberries can turn pee pink or red, and some B vitamins (riboflavin) make it bright neon yellow. Usually harmless.
See a doctor if you have red, pink or brown pee you can't explain by food (it could be blood), or dark pee with yellow skin or eyes or pale poo. Get urgent help if you also have severe pain, fever or can't pee.
Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#pee #urine #bodyfacts #howthebodyworks #Shorts
```
- Tags: `why is pee yellow, urine color, pee color, urobilin, bilirubin, dehydration, red blood cells, how the body works, body facts, sketch clinic`

### ep63-pee-color — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep63-pee-color/ep63-pee-color-es.mp4`
- Video language: Spanish
- Subtitles file: `ep63-pee-color/ep63-pee-color-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Por qué el pis es amarillo? (Son glóbulos rojos viejos) #Shorts`
- Description:
```
Tu pis es amarillo por culpa de glóbulos rojos viejos.
Los glóbulos rojos se gastan a los 120 días y tu cuerpo descompone millones cada segundo. Su pigmento rojo (hemo) se convierte en uno amarillo, la bilirrubina, que el hígado envía al intestino con la bilis. Las bacterias intestinales la transforman en urobilinógeno; la enzima bacteriana responsable (bilirrubina reductasa) no se identificó hasta 2024. Una parte vuelve a la sangre, los riñones la filtran y se vuelve urobilina: el amarillo del pis.
Lo curioso: el tono te habla de tu hidratación. Amarillo pálido suele significar que estás bien hidratado; amarillo oscuro y olor fuerte, que debes beber más.
La remolacha o las moras pueden volverlo rosa o rojo, y algunas vitaminas B (riboflavina), amarillo neón. Suele ser inofensivo.
Ve al médico si tienes pis rojo, rosa o marrón sin explicación por la comida (podría ser sangre), o pis oscuro con piel u ojos amarillos o heces pálidas. Busca ayuda urgente si además hay dolor fuerte, fiebre o no puedes orinar.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#orina #pis #cuerpohumano #ciencia #Shorts
```
- Tags: `por qué la orina es amarilla, color de la orina, pis amarillo, urobilina, bilirrubina, deshidratación, glóbulos rojos, cuerpo humano, datos curiosos, sketch clinic`

### ep63-pee-color — French  *(Phase 2 — only if the user asks)*
- File: `ep63-pee-color/ep63-pee-color-fr.mp4`
- Video language: French
- Subtitles file: `ep63-pee-color/ep63-pee-color-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Pourquoi le pipi est jaune ? (Ce sont de vieux globules rouges) #Shorts`
- Description:
```
Ton pipi est jaune à cause de vieux globules rouges.
Les globules rouges s'usent au bout d'environ 120 jours, et ton corps en détruit des millions chaque seconde. Leur pigment rouge (l'hème) devient un pigment jaune, la bilirubine, que le foie envoie dans l'intestin avec la bile. Les bactéries intestinales la transforment en urobilinogène ; l'enzyme bactérienne responsable (la bilirubine réductase) n'a été identifiée qu'en 2024. Une partie repasse dans le sang, les reins la filtrent et elle devient urobiline : le jaune du pipi.
Le plus étrange : la teinte parle de ton hydratation. Jaune paille, tu es en général bien hydraté ; jaune foncé à l'odeur forte, il faut boire plus.
La betterave ou les mûres peuvent le rendre rose ou rouge, et certaines vitamines B (riboflavine) jaune fluo. Souvent sans danger.
Consulte si ton pipi est rouge, rose ou brun sans explication alimentaire (ce peut être du sang), ou foncé avec une peau ou des yeux jaunes ou des selles pâles. Demande une aide urgente en cas de forte douleur, de fièvre ou si tu ne peux pas uriner.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#urine #pipi #corpshumain #science #Shorts
```
- Tags: `pourquoi l'urine est jaune, couleur de l'urine, pipi jaune, urobiline, bilirubine, déshydratation, globules rouges, corps humain, le saviez-vous, sketch clinic`

### ep63-pee-color — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep63-pee-color/ep63-pee-color-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep63-pee-color/ep63-pee-color-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `おしっこが黄色い本当の理由（正体は古い赤血球）#Shorts`
- Description:
```
おしっこが黄色いのは、古い赤血球のせいなんです。
赤血球の寿命は約120日。体は毎秒何百万個もの赤血球を分解しています。その赤い色素（ヘム）は黄色いビリルビンに変えられ、肝臓から胆汁と一緒に腸へ送られます。腸内細菌がこれをウロビリノーゲンに変えます。その細菌の酵素（ビリルビン還元酵素）が特定されたのは2024年のことです。一部は血液に戻り、腎臓でこし出されてウロビリンに。これがおしっこの黄色です。
面白いのは、色の濃さが水分のサインだということ。薄い黄色ならたいてい水分は十分、濃い黄色でにおいが強いなら水分補給を。
ビーツやブラックベリーでピンクや赤に、ビタミンB2（リボフラビン）で蛍光の黄色になることもあり、たいてい心配いりません。
食べ物で説明できない赤・ピンク・茶色のおしっこ（血尿の可能性）や、濃い尿に加えて肌や白目が黄色い・便が白っぽい時は受診を。強い痛み、発熱、尿が出ない時はすぐに医療機関へ。
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#おしっこ #尿の色 #体の雑学 #健康 #Shorts
```
- Tags: `おしっこ 黄色 理由, 尿の色, おしっこの色, ウロビリン, ビリルビン, 脱水, 赤血球, 体の雑学, 雑学, sketch clinic`

### ep64-xray-hand — English
- File: `ep64-xray-hand/ep64-xray-hand-en.mp4`
- Video language: English
- Subtitles file: `ep64-xray-hand/ep64-xray-hand-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `The Scientist Who Showed His Wife Her Own Skeleton (The First X-Rays) #Shorts`
- Description:
```
On the evening of 8 November 1895 in Würzburg, Germany, physicist Wilhelm Röntgen was experimenting with a glass discharge tube covered in black cardboard. In the darkened lab, a screen coated with barium platinocyanide a short distance away began to glow: invisible rays were getting out of the tube.
Not knowing what they were, he called them X-rays, X for unknown. They passed through paper, wood and skin, but were blocked by bone and metal.
On 22 December 1895 his wife, Anna Bertha Röntgen, held her hand on a photographic plate for about 15 minutes (accounts give 15 to 20). The image showed her finger bones and her wedding ring. According to the traditional account she said, "I have seen my death" - the exact words are not verified.
His report was accepted on 28 December 1895 and the news spread fast: within weeks, doctors were using X-rays to find bullets and broken bones. Röntgen received the very first Nobel Prize in Physics in 1901, refused to patent his discovery and gave the prize money to the University of Würzburg.
Early X-ray exposures were long and far stronger than today's, and many early patients and workers got radiation burns. Modern medical X-rays use much lower doses and are only done when the benefit outweighs the small risk.
Sources: https://www.nobelprize.org/prizes/physics/1901/perspectives/ ; https://www.smithsonianmag.com/smart-news/doctors-immediately-started-using-x-ray-after-its-discovery-180961566/ ; https://www.pbs.org/newshour/health/i-have-seen-my-death-how-the-world-discovered-the-x-ray
Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#xray #medicalhistory #history #science #Shorts
```
- Tags: `x-ray, Wilhelm Röntgen, first x-ray, Anna Bertha Röntgen, medical history, history of medicine, discovered by accident, radiology, science history, sketch clinic`

### ep64-xray-hand — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep64-xray-hand/ep64-xray-hand-es.mp4`
- Video language: Spanish
- Subtitles file: `ep64-xray-hand/ep64-xray-hand-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `El científico que le mostró a su esposa su propio esqueleto (los primeros rayos X) #Shorts`
- Description:
```
La noche del 8 de noviembre de 1895, en Wurzburgo (Alemania), el físico Wilhelm Röntgen experimentaba con un tubo de vidrio cubierto de cartón negro. En el laboratorio a oscuras, una pantalla recubierta de platinocianuro de bario empezó a brillar: unos rayos invisibles salían del tubo.
Como no sabía qué eran, los llamó rayos X, de «desconocido». Atravesaban papel, madera y piel, pero el hueso y el metal los bloqueaban.
El 22 de diciembre de 1895, su esposa Anna Bertha Röntgen puso la mano sobre una placa fotográfica unos 15 minutos (según las fuentes, de 15 a 20). La imagen mostraba los huesos de sus dedos y su anillo de bodas. Según el relato tradicional dijo: «He visto mi muerte»; las palabras exactas no están verificadas.
Su informe se aceptó el 28 de diciembre de 1895 y la noticia voló: en semanas, los médicos ya usaban rayos X para localizar balas y fracturas. Röntgen recibió el primer Premio Nobel de Física en 1901, se negó a patentar su descubrimiento y donó el dinero a la Universidad de Wurzburgo.
Las primeras exposiciones eran largas y mucho más intensas que las actuales, y muchos pacientes y trabajadores sufrieron quemaduras. Las radiografías actuales usan dosis mucho menores y solo se hacen cuando el beneficio supera el pequeño riesgo.
Fuentes: https://www.nobelprize.org/prizes/physics/1901/perspectives/ ; https://www.smithsonianmag.com/smart-news/doctors-immediately-started-using-x-ray-after-its-discovery-180961566/ ; https://www.pbs.org/newshour/health/i-have-seen-my-death-how-the-world-discovered-the-x-ray
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#rayosx #historiadelamedicina #historia #ciencia #Shorts
```
- Tags: `rayos X, Wilhelm Röntgen, primera radiografía, Anna Bertha Röntgen, historia de la medicina, radiología, descubrimiento accidental, curiosidades médicas, ciencia, sketch clinic`

### ep64-xray-hand — French  *(Phase 2 — only if the user asks)*
- File: `ep64-xray-hand/ep64-xray-hand-fr.mp4`
- Video language: French
- Subtitles file: `ep64-xray-hand/ep64-xray-hand-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Le savant qui a montré à sa femme son propre squelette (les premiers rayons X) #Shorts`
- Description:
```
Le soir du 8 novembre 1895, à Wurtzbourg (Allemagne), le physicien Wilhelm Röntgen expérimente avec un tube de verre recouvert de carton noir. Dans le labo plongé dans le noir, un écran enduit de platinocyanure de baryum se met à briller : des rayons invisibles sortent du tube.
Ne sachant pas ce que c'est, il les appelle rayons X, X pour « inconnu ». Ils traversent le papier, le bois et la peau, mais sont arrêtés par l'os et le métal.
Le 22 décembre 1895, sa femme Anna Bertha Röntgen pose la main sur une plaque photographique pendant environ 15 minutes (15 à 20 selon les sources). L'image montre les os de ses doigts et son alliance. Selon le récit traditionnel, elle aurait dit : « J'ai vu ma mort » ; les mots exacts ne sont pas vérifiés.
Son rapport est accepté le 28 décembre 1895 et la nouvelle se répand très vite : en quelques semaines, les médecins utilisent les rayons X pour localiser des balles et des fractures. Röntgen reçoit le tout premier prix Nobel de physique en 1901, refuse de breveter sa découverte et donne l'argent du prix à l'université de Wurtzbourg.
Les premières expositions étaient longues et bien plus fortes qu'aujourd'hui, et beaucoup de patients et d'opérateurs ont subi des brûlures. Les radiographies modernes utilisent des doses bien plus faibles et ne sont faites que si le bénéfice dépasse le petit risque.
Sources : https://www.nobelprize.org/prizes/physics/1901/perspectives/ ; https://www.smithsonianmag.com/smart-news/doctors-immediately-started-using-x-ray-after-its-discovery-180961566/ ; https://www.pbs.org/newshour/health/i-have-seen-my-death-how-the-world-discovered-the-x-ray
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#rayonsx #histoiredelamédecine #histoire #science #Shorts
```
- Tags: `rayons X, Wilhelm Röntgen, première radiographie, Anna Bertha Röntgen, histoire de la médecine, radiologie, découverte par hasard, le saviez-vous, science, sketch clinic`

### ep64-xray-hand — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep64-xray-hand/ep64-xray-hand-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep64-xray-hand/ep64-xray-hand-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `妻に自分の骨を見せた科学者（最初のX線写真） #Shorts`
- Description:
```
1895年11月8日の夜、ドイツのヴュルツブルクで、物理学者ヴィルヘルム・レントゲンは黒い厚紙で覆ったガラス管で実験していました。暗くした実験室で、少し離れたシアン化白金バリウムを塗った蛍光板が光り出しました。管から見えない光線が出ていたのです。
正体が分からないので、彼は「未知」を意味するXを使ってX線と名付けました。X線は紙や木、皮膚は通り抜けますが、骨や金属にはさえぎられます。
1895年12月22日、妻アンナ・ベルタ・レントゲンが写真乾板に手を約15分（資料により15〜20分）のせました。写っていたのは指の骨と結婚指輪。「自分の死を見た」と言ったと伝えられていますが、正確な言葉は確認されていません。
報告は1895年12月28日に受理され、ニュースは急速に広まり、数週間で医師たちは弾丸や骨折の発見にX線を使い始めました。レントゲンは1901年に第1回ノーベル物理学賞を受賞。特許は取らず、賞金はヴュルツブルク大学に寄付しました。
初期のX線は照射時間が長く、現在よりずっと強かったため、多くの患者や技術者がやけどを負いました。現在の医療用X線の線量ははるかに少なく、利益が小さなリスクを上回るときに行われます。
出典: https://www.nobelprize.org/prizes/physics/1901/perspectives/ ; https://www.smithsonianmag.com/smart-news/doctors-immediately-started-using-x-ray-after-its-discovery-180961566/ ; https://www.pbs.org/newshour/health/i-have-seen-my-death-how-the-world-discovered-the-x-ray
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#X線 #医学の歴史 #歴史 #科学 #Shorts
```
- Tags: `X線, レントゲン, 最初のX線写真, 医学の歴史, 放射線, 偶然の発見, ノーベル賞, 雑学, 歴史, sketch clinic`

### ep65-asparagus-pee — English
- File: `ep65-asparagus-pee/ep65-asparagus-pee-en.mp4`
- Video language: English
- Subtitles file: `ep65-asparagus-pee/ep65-asparagus-pee-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `What Happens When You Eat Asparagus? (Most People Can't Smell It) #Shorts`
- Description:
```
Asparagus makes pee smell. But most people can't smell it.
Asparagus contains a sulfur compound, asparagusic acid. Your body breaks it down into smelly, volatile sulfur compounds such as methanethiol and dimethyl sulfide (think rotten or cooked cabbage), and the smell can show up in your pee within about half an hour.
The weird part: not everyone can smell it. In a 2016 BMJ study of nearly 7,000 people, about 6 in 10 said they couldn't. Scientists linked this 'asparagus anosmia' to small genetic differences in a region with smell-receptor genes. Some people may also produce less of the smell in the first place.
Asparagus pee is harmless. But if your pee smells bad without an obvious reason and it burns when you pee, you need to go more often, or you have a fever or back/side pain, see a doctor: it could be a urinary tract infection.
Study: Markt SC et al., BMJ 2016;355:i6071.
Educational only - not medical advice. If you have symptoms, see a healthcare professional.

#asparagus #pee #bodyfacts #genetics #Shorts
```
- Tags: `asparagus pee, why does asparagus make pee smell, asparagus anosmia, asparagusic acid, pee smell, sense of smell, genetics, body facts, how the body works, sketch clinic`

### ep65-asparagus-pee — Spanish  *(Phase 2 — only if the user asks)*
- File: `ep65-asparagus-pee/ep65-asparagus-pee-es.mp4`
- Video language: Spanish
- Subtitles file: `ep65-asparagus-pee/ep65-asparagus-pee-es.srt` (Subtitles → Add language: Spanish → Upload file → With timing)
- Title: `¿Qué pasa cuando comes espárragos? (Casi nadie huele esto) #Shorts`
- Description:
```
El espárrago hace oler el pis. Pero la mayoría no lo huele.
El espárrago contiene un compuesto de azufre, el ácido asparagúsico. Tu cuerpo lo descompone en compuestos volátiles de azufre como el metanotiol y el sulfuro de dimetilo (olor a col podrida o cocida), y el olor puede aparecer en el pis en una media hora.
Lo raro: no todo el mundo lo huele. En un estudio del BMJ de 2016 con casi 7.000 personas, unas 6 de cada 10 dijeron no olerlo. Los científicos lo vincularon a pequeñas diferencias genéticas en una zona con genes de receptores del olfato. Además, algunas personas quizá produzcan menos olor.
El pis de espárrago es inofensivo. Pero si tu pis huele mal sin motivo claro y además arde al orinar, orinas con más frecuencia o tienes fiebre o dolor en la espalda o el costado, ve al médico: podría ser una infección urinaria.
Estudio: Markt SC et al., BMJ 2016;355:i6071.
Solo con fines educativos: no es consejo médico. Si tienes síntomas, consulta a un profesional de la salud.

#esparrago #orina #cuerpohumano #genetica #Shorts
```
- Tags: `pis de espárrago, por qué el espárrago hace oler la orina, anosmia al espárrago, ácido asparagúsico, olor de la orina, olfato, genética, cuerpo humano, datos curiosos, sketch clinic`

### ep65-asparagus-pee — French  *(Phase 2 — only if the user asks)*
- File: `ep65-asparagus-pee/ep65-asparagus-pee-fr.mp4`
- Video language: French
- Subtitles file: `ep65-asparagus-pee/ep65-asparagus-pee-fr.srt` (Subtitles → Add language: French → Upload file → With timing)
- Title: `Que se passe-t-il quand tu manges des asperges ? (Peu le sentent) #Shorts`
- Description:
```
L'asperge fait sentir le pipi. Mais la plupart des gens ne le sentent pas.
L'asperge contient un composé soufré, l'acide asparagusique. Ton corps le décompose en composés soufrés volatils comme le méthanethiol et le sulfure de diméthyle (odeur de chou pourri ou cuit), et l'odeur peut arriver dans le pipi en une demi-heure environ.
Le plus bizarre : tout le monde ne la sent pas. Dans une étude du BMJ de 2016 sur près de 7 000 personnes, environ 6 sur 10 disaient ne pas la sentir. Les chercheurs ont relié cette « anosmie à l'asperge » à de petites variations génétiques dans une région riche en gènes de récepteurs olfactifs. Certaines personnes en produisent peut-être aussi moins.
Le pipi d'asperge est sans danger. Mais si ton urine sent mauvais sans raison évidente et que ça brûle en urinant, que tu dois uriner plus souvent, ou que tu as de la fièvre ou mal au dos ou au flanc, consulte : ce peut être une infection urinaire.
Étude : Markt SC et al., BMJ 2016;355:i6071.
À but éducatif uniquement, ce n'est pas un avis médical. En cas de symptômes, consulte un professionnel de santé.

#asperge #urine #corpshumain #genetique #Shorts
```
- Tags: `pipi asperge, pourquoi l'asperge fait sentir l'urine, anosmie asperge, acide asparagusique, odeur urine, odorat, génétique, corps humain, le saviez-vous, sketch clinic`

### ep65-asparagus-pee — Japanese  *(Phase 2 — only if the user asks)*
- File: `ep65-asparagus-pee/ep65-asparagus-pee-ja.mp4`
- Video language: Japanese
- Subtitles file: `ep65-asparagus-pee/ep65-asparagus-pee-ja.srt` (Subtitles → Add language: Japanese → Upload file → With timing)
- Title: `アスパラを食べると尿が臭う？（実は多くの人は気づけない）#Shorts`
- Description:
```
アスパラを食べるとおしっこが臭う。でも多くの人はそのにおいに気づけません。
アスパラには硫黄を含むアスパラガス酸が入っています。体はこれをメタンチオールや硫化ジメチルなどの揮発性の硫黄化合物に分解し（腐った・煮たキャベツのようなにおい）、食べてから約30分でにおいが出ることもあります。
不思議なのは、誰もが嗅げるわけではないこと。2016年のBMJ誌の約7000人の研究では、約10人中6人が嗅げないと答えました。科学者はこれを、嗅覚受容体の遺伝子が集まる領域の小さな遺伝的違いと関連づけています。そもそもにおいをあまり作らない人もいるようです。
アスパラ尿は無害です。ただ、はっきりした理由なく尿が臭い上に、排尿時の痛み、頻尿、発熱、背中やわき腹の痛みがある場合は受診を。尿路感染症の可能性があります。
研究：Markt SC et al., BMJ 2016;355:i6071
教育目的の情報であり、医療アドバイスではありません。症状がある場合は医療機関を受診してください。

#アスパラガス #おしっこ #体の雑学 #遺伝子 #Shorts
```
- Tags: `アスパラ 尿 におい, アスパラガス おしっこ 臭い, アスパラガス酸, 嗅覚, 遺伝子, 尿のにおい, 体の雑学, 雑学, 健康, sketch clinic`

### h001-semmelweis — English
- File: `h001-semmelweis/h001-semmelweis-en.mp4`
- Video language: English
- Subtitles file: `h001-semmelweis/h001-semmelweis-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `He Was Locked Up For Telling Doctors To Wash Their Hands #Shorts`
- Description:
```
In 1847 Ignaz Semmelweis showed that doctors' unwashed hands were killing new mothers in Vienna — and the medical world never forgave him.

Sources: Best M, Neuhauser D. Ignaz Semmelweis and the birth of infection control. Qual Saf Health Care 2004;13:233-4 (https://doi.org/10.1136/qhc.13.3.233) · Encyclopaedia Britannica, "Ignaz Semmelweis" (https://www.britannica.com/biography/Ignaz-Semmelweis)

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#medicalhistory #semmelweis #handwashing #history #shorts
```
- Tags: `Semmelweis, medical history, history of medicine, handwashing, childbed fever, germ theory, Vienna 1847, doctor story, animated history, sketch clinic`
- Custom thumbnail: `h001-semmelweis/h001-semmelweis-en-cover.png` (Shorts accept custom thumbnails now: upload it in Studio → Details → Thumbnail)
- Playlist: **Medical History in 60 Seconds** (create it if missing; also add to **All Sketch Clinic Shorts**)

### h002-forssmann — English
- File: `h002-forssmann/h002-forssmann-en.mp4`
- Video language: English
- Subtitles file: `h002-forssmann/h002-forssmann-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `He Pushed a Tube Into His Own Heart, and Got Pushed Out #Shorts`
- Description:
```
In 1929 a 25-year-old trainee surgeon, Werner Forssmann, fed a catheter through a vein in his own arm into his heart and walked to the X-ray room to prove it. He was dismissed by the surgical elite, then shared the 1956 Nobel Prize. (Accounts of the nurse's role differ; we follow Forssmann's own later account.)

Sources: Nobel Prize, "Werner Forssmann – Biographical" (https://www.nobelprize.org/prizes/medicine/1956/forssmann/biographical/) · Humboldt-Universität zu Berlin, Nobel laureates: Werner Forssmann (https://www.hu-berlin.de/en/about/history/nobel-laureates/forssmann) · Werner Forssmann and catheterization of the heart, 1929. Ann Thorac Surg 1990;49(3):497-9 (https://doi.org/10.1016/0003-4975(90)90272-8) · Encyclopaedia Britannica, "Werner Forssmann" (https://www.britannica.com/biography/Werner-Forssmann)

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#medicalhistory #forssmann #cardiology #history #shorts
```
- Tags: `Werner Forssmann, cardiac catheterization, medical history, history of medicine, self-experiment, Nobel Prize 1956, heart catheter, 1929, animated history, sketch clinic`
- Custom thumbnail: `h002-forssmann/h002-forssmann-en-cover.png` (Shorts accept custom thumbnails now: upload it in Studio → Details → Thumbnail)
- Playlist: **Medical History in 60 Seconds** (create it if missing; also add to **All Sketch Clinic Shorts**)

### h003-gage — English
- File: `h003-gage/h003-gage-en.mp4`
- Video language: English
- Subtitles file: `h003-gage/h003-gage-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `How a Man Survived an Iron Rod Through His Skull #Shorts`
- Description:
```
In 1848 a blast sent a 13-pound iron rod through the head of Vermont railway foreman Phineas Gage, and he survived. Textbooks remember him as the man who lost his personality; historians later showed he spent about seven years driving stagecoaches in Chile, a sign of real recovery.

Sources: Encyclopaedia Britannica, "Phineas Gage" (https://www.britannica.com/print/article/1940849) · Harvard Countway Library / Warren Anatomical Museum (https://asklib.hms.harvard.edu/faq/153359) · Harlow JM 1848 case report, reprinted in J Neuropsychiatry Clin Neurosci 1999;11(2) (https://neuro.psychiatryonline.org/doi/10.1176/jnp.11.2.280) · Macmillan M, Lena ML. Rehabilitating Phineas Gage. Neuropsychol Rehabil 2010;20(5):641-58 (https://doi.org/10.1080/09602011003760527)

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#phineasgage #neuroscience #medicalhistory #brain #shorts
```
- Tags: `Phineas Gage, tamping iron, brain injury, frontal lobe, neuroscience history, strange medical cases, medical history, 1848, animated history, sketch clinic`
- Custom thumbnail: `h003-gage/h003-gage-en-cover.png` (Shorts accept custom thumbnails now: upload it in Studio → Details → Thumbnail)
- Playlist: **Strange Medical Cases** (create it if missing; also add to **All Sketch Clinic Shorts**)

### h004-tickle — English
- File: `h004-tickle/h004-tickle-en.mp4`
- Video language: English
- Subtitles file: `h004-tickle/h004-tickle-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Why Can't You Tickle Yourself? (Robots Tested It) #Shorts`
- Description:
```
Otto is the most ticklish man on his street, but his own fingers do nothing. Your cerebellum predicts the feeling of your own touch and the brain turns it down. In a 1999 UCL experiment, adding a delay of a fifth of a second to a robot-delivered self-touch made it feel more ticklish.

Sources: Blakemore SJ, Wolpert DM, Frith CD. Central cancellation of self-produced tickle sensation. Nat Neurosci 1998;1(7):635-640 (https://doi.org/10.1038/2870) · Blakemore SJ, Frith CD, Wolpert DM. Spatio-temporal prediction modulates the perception of self-produced stimuli. J Cogn Neurosci 1999;11(5):551-559 (https://doi.org/10.1162/089892999563607) · Blakemore SJ, Wolpert D, Frith C. Why can't you tickle yourself? Neuroreport 2000;11(11):R11-16 (https://pubmed.ncbi.nlm.nih.gov/10943682/) · UCL News (https://www.ucl.ac.uk/news/headlines/2016/sep/why-cant-i-tickle-myself) · NHS, Pins and needles (https://www.nhs.uk/conditions/pins-and-needles/)

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#tickle #brain #neuroscience #whydoesmybodydothat #shorts
```
- Tags: `why can't you tickle yourself, tickling, tickle, cerebellum, brain, neuroscience, body facts, why does my body do that, animated science, sketch clinic`
- Custom thumbnail: `h004-tickle/h004-tickle-en-cover.png` (Shorts accept custom thumbnails now: upload it in Studio → Details → Thumbnail)
- Playlist: **Why Does My Body Do That?** (create it if missing; also add to **All Sketch Clinic Shorts**)

### h005-marshall — English
- File: `h005-marshall/h005-marshall-en.mp4`
- Video language: English
- Subtitles file: `h005-marshall/h005-marshall-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `He Drank Bacteria to Prove Doctors Wrong #Shorts`
- Description:
```
In July 1984, Perth doctor Barry Marshall drank a broth of the spiral bacterium now called Helicobacter pylori to show it could attack a healthy stomach. Ten days later a scope found gastritis and the bacteria. He never got an ulcer, but the idea held up, and he shared the 2005 Nobel Prize with pathologist Robin Warren.

Sources: Marshall BJ, Armstrong JA, McGechie DB, Glancy RJ. Attempt to fulfil Koch's postulates for pyloric Campylobacter. Med J Aust 1985;142(8):436-439 (https://doi.org/10.5694/j.1326-5377.1985.tb113443.x) · Nobel Prize in Physiology or Medicine 2005 (https://www.nobelprize.org/prizes/medicine/2005/summary/) · Lasker Foundation, "Gut feeling" (https://laskerfoundation.org/gut-feeling/) · The Scientist, "Testing the most curious subject — oneself" (https://www.the-scientist.com/testing-the-most-curious-subject----oneself-58213) · Med J Aust 2005;183(11), "The 2005 Nobel Prize in physiology or medicine" (https://www.mja.com.au/journal/2005/183/11/2005-nobel-prize-physiology-or-medicine)

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#medicalhistory #hpylori #ulcer #nobelprize #shorts
```
- Tags: `Barry Marshall, Helicobacter pylori, H. pylori, stomach ulcer, gastritis, self-experiment, medical history, Nobel Prize 2005, Robin Warren, animated history, sketch clinic`
- Custom thumbnail: `h005-marshall/h005-marshall-en-cover.png` (Shorts accept custom thumbnails now: upload it in Studio → Details → Thumbnail)
- Playlist: **Medical History in 60 Seconds** (create it if missing; also add to **All Sketch Clinic Shorts**)

### h006-hiccups — English
- File: `h006-hiccups/h006-hiccups-en.mp4`
- Video language: English
- Subtitles file: `h006-hiccups/h006-hiccups-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `He Hiccuped for 68 Years Straight #Shorts`
- Description:
```
In 1922 Iowa farmer Charles Osborne lifted a 350-pound hog, fell, and started hiccuping — about 40 times a minute at first, later about 20. Doctors never found a cure; one thought the fall had burst a tiny blood vessel in his brain, but that was never proven.
The hiccups finally stopped in 1990 after an estimated 430 million, the longest attack Guinness World Records has recorded. Most hiccups stop on their own within minutes; see a doctor if yours last more than 48 hours.

Sources: Guinness World Records, "Longest attack of hiccups" (https://www.guinnessworldrecords.com/world-records/longest-attack-of-hiccups) · Guinness World Records news, July 2023 (https://www.guinnessworldrecords.com/news/2023/7/extreme-measures-person-with-68-year-attack-of-hiccups-took-to-try-and-stop-them-754877) · Smithsonian Magazine, "The Curious Case of Charles Osborne, Who Hiccuped for 68 Years Straight" (https://www.smithsonianmag.com/history/the-curious-case-of-charles-osborne-who-hiccuped-for-68-years-straight-180980232/) · Little Village, "Lifting a heavy hog led to 68 years of hiccups" (https://littlevillagemag.com/peak-iowa-longest-hiccups/) · NHS, Hiccups (https://www.nhs.uk/conditions/hiccups/) · Mayo Clinic, Hiccups (https://www.mayoclinic.org/diseases-conditions/hiccups/symptoms-causes/syc-20352613)

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#hiccups #strangemedicalcases #medicalhistory #guinnessworldrecords #shorts
```
- Tags: `Charles Osborne, hiccups, longest hiccups, 68 years of hiccups, Guinness World Records, diaphragm, strange medical cases, medical history, why do we hiccup, animated story, sketch clinic`
- Custom thumbnail: `h006-hiccups/h006-hiccups-en-cover.png` (Shorts accept custom thumbnails now: upload it in Studio → Details → Thumbnail)
- Playlist: **Strange Medical Cases** (create it if missing; also add to **All Sketch Clinic Shorts**)

### h007-gum — English
- File: `h007-gum/h007-gum-en.mp4`
- Video language: English
- Subtitles file: `h007-gum/h007-gum-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `What Happens If You Swallow Gum? (Not 7 Years) #Shorts`
- Description:
```
Pip swallows his gum and Grandpa says it will stay inside him for seven years. It won't: the rubbery gum base can't be digested, but your gut squeezes it along and it usually comes out within a few days. The real risk is rare: in 1998, doctors described three children whose daily swallowed gum, plus constipation, built up into a blockage.

Sources: Mayo Clinic, Swallowing gum: Is it harmful? (https://www.mayoclinic.org/digestive-system/expert-answers/faq-20058446) · Mayo Clinic Minute, Does gum get stuck in your stomach? (https://newsnetwork.mayoclinic.org/discussion/mayo-clinic-minute-does-gum-get-stuck-in-your-stomach/) · Scientific American, Fact or Fiction?: Chewing Gum Takes Seven Years to Digest (https://www.scientificamerican.com/article/fact-or-fiction-chewing-gum-takes-seven-years-to-digest/) · Milov DE et al. Chewing gum bezoars of the gastrointestinal tract. Pediatrics 1998;102(2):e22 (https://doi.org/10.1542/peds.102.2.e22) · Nemours KidsHealth, Swallowed gum (https://kidshealth.org/en/parents/swallowed-gum.html) · NHS, Bowel obstruction (https://www.nhs.uk/conditions/intestinal-obstruction/)

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#gum #digestion #mythbusting #whydoesmybodydothat #shorts
```
- Tags: `what happens if you swallow gum, swallowing gum, does gum stay 7 years, chewing gum myth, digestion, gut, body facts, why does my body do that, animated science, sketch clinic`
- Custom thumbnail: `h007-gum/h007-gum-en-cover.png` (Shorts accept custom thumbnails now: upload it in Studio → Details → Thumbnail)
- Playlist: **Why Does My Body Do That?** (create it if missing; also add to **All Sketch Clinic Shorts**)

### h008-snow — English
- File: `h008-snow/h008-snow-en.mp4`
- Video language: English
- Subtitles file: `h008-snow/h008-snow-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `How a Map Found the Pump That Was Killing Soho #Shorts`
- Description:
```
In 1854 cholera killed more than 500 people around Broad Street, Soho, in ten days. While most doctors blamed bad air, John Snow traced the deaths to one water pump, and the parish took its handle off on 8 September. The outbreak was already fading by then, as Snow himself said, and officials rejected his theory at first.

Sources: Snow J. On the Mode of Communication of Cholera, 2nd ed., 1855 (https://epi-snow.ph.ucla.edu/) · Brody H et al. Map-making and myth-making in Broad Street. Lancet 2000;356:64-68 (https://doi.org/10.1016/S0140-6736(00)02442-9) · CDC MMWR 2004;53(34), 150th anniversary of John Snow and the pump handle (https://www.cdc.gov/mmwr/preview/mmwrhtml/mm5334a1.htm) · MSU John Snow Archive, Snow & the pump handle (https://johnsnow.matrix.msu.edu/broadstpump/snow-the-pump-handle/) · Chave SPW. Henry Whitehead and cholera in Broad Street. Med Hist 1958;2:92-108 (https://doi.org/10.1017/S0025727300023504) · Paneth N. Epidemiology 2004;15:514-516 (https://doi.org/10.1097/01.ede.0000135915.94799.00)

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#medicalhistory #johnsnow #cholera #epidemiology #shorts
```
- Tags: `John Snow, Broad Street pump, cholera, 1854 cholera outbreak, epidemiology, miasma theory, Soho London, public health history, medical history, animated history, sketch clinic`
- Custom thumbnail: `h008-snow/h008-snow-en-cover.png` (Shorts accept custom thumbnails now: upload it in Studio → Details → Thumbnail)
- Playlist: **Medical History in 60 Seconds** (create it if missing; also add to **All Sketch Clinic Shorts**)

### h009-rogozov — English
- File: `h009-rogozov/h009-rogozov-en.mp4`
- Video language: English
- Subtitles file: `h009-rogozov/h009-rogozov-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `He Cut Out His Own Appendix in Antarctica #Shorts`
- Description:
```
In 1961 Leonid Rogozov, 27, was the only doctor at a new Soviet base in Antarctica when he got appendicitis. No plane could reach him, so under local anaesthetic, with two colleagues holding a mirror, a lamp and the instruments, he removed his own appendix in nearly two hours and was back at work within two weeks.

Sources: Rogozov V, Bermel N. Auto-appendectomy in the Antarctic: case report. BMJ 2009;339:b4965 (https://doi.org/10.1136/bmj.b4965) · Rogozov LI. Self-operation. Soviet Antarctic Expedition Information Bulletin 1964;4:223-224 · LITFL, Leonid Rogozov (https://litfl.com/leonid-rogozov/) · South Pole Station history, That self-appendectomy (https://www.southpolestation.com/trivia/igy1/appendix.html)

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#medicalhistory #antarctica #appendicitis #surgery #shorts
```
- Tags: `Leonid Rogozov, self surgery, appendectomy, appendicitis, Antarctica 1961, Novolazarevskaya, strange medical cases, medical history, animated history, sketch clinic`
- Custom thumbnail: `h009-rogozov/h009-rogozov-en-cover.png` (Shorts accept custom thumbnails now: upload it in Studio → Details → Thumbnail)
- Playlist: **Strange Medical Cases** (create it if missing; also add to **All Sketch Clinic Shorts**)

### h010-holdpee — English
- File: `h010-holdpee/h010-holdpee-en.mp4`
- Video language: English
- Subtitles file: `h010-holdpee/h010-holdpee-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `What Happens If You Hold Your Pee Too Long? #Shorts`
- Description:
```
In 1601 the astronomer Tycho Brahe held his urine through a banquet in Prague rather than leave the table, could barely pee afterwards, and died eleven days later. The "burst bladder" is legend; urinary retention leading to kidney failure is the likely story, and here is what holding it really does to your bladder.

Sources: Kepler's account of Tycho's illness, via LiveScience (https://www.livescience.com/24835-astronomer-tycho-brahe-death.html) and Scientific American (https://www.scientificamerican.com/blog/cocktail-party-physics/cold-case-files-tycho-brahe-not-poisoned-after-all/) · 2010 exhumation mercury results, AP/Phys.org (https://phys.org/news/2010-11-danish-astronomer.pdf) · Wyner LM. Urologic demise of astronomer Tycho Brahe: a cosmic case of urinary retention. Urology 2015 (PMID 26548950) · NIDDK, Urinary Retention (https://www.niddk.nih.gov/health-information/urologic-diseases/urinary-retention/symptoms-causes) · Healthdirect, Urinary retention (https://www.healthdirect.gov.au/urinary-retention) · Indiana University Human Physiology, Micturition (https://iu.pressbooks.pub/humanphys/chapter/micturition/)

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#bladder #health #tychobrahe #medicalhistory #shorts
```
- Tags: `holding your pee, hold urine too long, bladder, urinary retention, Tycho Brahe, Tycho Brahe death, why does my body do that, medical history, animated health, sketch clinic`
- Custom thumbnail: `h010-holdpee/h010-holdpee-en-cover.png` (Shorts accept custom thumbnails now: upload it in Studio → Details → Thumbnail)
- Playlist: **Why Does My Body Do That?** (create it if missing; also add to **All Sketch Clinic Shorts**)

### h011-ether — English
- File: `h011-ether/h011-ether-en.mp4`
- Video language: English
- Subtitles file: `h011-ether/h011-ether-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `How a Late Dentist Changed Surgery Forever #Shorts`
- Description:
```
Boston, 16 October 1846: dentist William Morton puts young printer Gilbert Abbott to sleep with ether, and surgeon John Collins Warren removes a tumour from his jaw without a scream. The famous "no humbug" line is probably legend, and Crawford Long had quietly used ether in Georgia four years earlier.

Sources: Massachusetts Historical Society (https://masshist.org/object-of-the-month/october-2016) · Mass Moments (https://massmoments.org/moment-details/boston-dentist-demonstrates-ether.html) · Harvard Gazette (https://news.harvard.edu/gazette/story/2011/10/surgical-anesthesia) · Haridas RP. "Gentlemen! This Is No Humbug". Anesthesiology 2016;124:553-560 · Hektoen International (https://hekint.org/2020/11/23/gentlemen-this-is-no-humbug/) · The Conversation, Crawford Long (https://theconversation.com/the-surprising-and-long-story-of-the-first-use-of-ether-in-surgery-113340) · Wood Library-Museum, Letheon (https://www.woodlibrarymuseum.org/wp-content/uploads/reflections/009_Letheon_Ad_by_Morton_Bause_GS.pdf) · UCL Bloomsbury Project, Robert Liston (https://www.ucl.ac.uk/bloomsbury-project/articles/individuals/liston_robert.htm)

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#medicalhistory #anesthesia #etherday #history #shorts
```
- Tags: `Ether Day, first anesthesia, history of anesthesia, William Morton, ether dome, Massachusetts General Hospital, Crawford Long, medical history, surgery history, sketch clinic`
- Custom thumbnail: `h011-ether/h011-ether-en-cover.png` (Shorts accept custom thumbnails now: upload it in Studio → Details → Thumbnail)
- Playlist: **Medical History in 60 Seconds** (create it if missing; also add to **All Sketch Clinic Shorts**)

### h012-stmartin — English
- File: `h012-stmartin/h012-stmartin-en.mp4`
- Video language: English
- Subtitles file: `h012-stmartin/h012-stmartin-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `He Lived With a Hole in His Stomach for 58 Years #Shorts`
- Description:
```
Mackinac Island, 1822: a gun goes off by accident and leaves young fur-trade worker Alexis St. Martin with an opening into his stomach that never fully closes. Army surgeon William Beaumont uses it to show that digestion is chemistry, but Alexis was more servant than patient, and his family made sure no doctor got his stomach after he died in 1880.

Sources: Britannica, William Beaumont (https://www.britannica.com/biography/William-Beaumont) · Smithsonian Magazine (https://www.smithsonianmag.com/smart-news/grisly-story-human-guinea-pig-alexis-st-martin-180963520/) · Beaumont W., Experiments and Observations on the Gastric Juice (1833), NLM (https://collections.nlm.nih.gov/ocr/nlm:nlmuid-2543009R-bk) · WashU Becker Library (https://becker.wustl.edu/news/william-beaumonts-momentous-and-unethical-experiments/) · Cal Lutheran (https://earth.callutheran.edu/Academic_Programs/Departments/Biology/Anatomy/hole_in_stomach.html) · Wikipedia, Alexis St. Martin (https://en.wikipedia.org/wiki/Alexis_St._Martin)

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#medicalhistory #digestion #strangecases #history #shorts
```
- Tags: `Alexis St. Martin, William Beaumont, hole in stomach, gastric fistula, history of digestion, Mackinac Island, stomach acid, medical ethics, strange medical cases, sketch clinic`
- Custom thumbnail: `h012-stmartin/h012-stmartin-en-cover.png` (Shorts accept custom thumbnails now: upload it in Studio → Details → Thumbnail)
- Playlist: **Strange Medical Cases** (create it if missing; also add to **All Sketch Clinic Shorts**)

### h013-knuckles — English
- File: `h013-knuckles/h013-knuckles-en.mp4`
- Video language: English
- Subtitles file: `h013-knuckles/h013-knuckles-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `He Cracked One Hand's Knuckles for 50 Years #Shorts`
- Description:
```
Does cracking your knuckles cause arthritis? Allergist Donald Unger cracked only his left hand at least twice a day for 50 years, leaving the right as a control, and found no arthritis in either hand, a result that won him a 2009 Ig Nobel Prize.
The pop is a gas cavity forming in the joint fluid (the exact sound is still debated); a 2011 study of 215 people also found no arthritis link, but see a doctor if a joint hurts, swells or gets stiff.

Sources: Unger DL, Arthritis Rheum 1998;41:949-950 (doi:10.1002/1529-0131(199805)41:5<949::AID-ART36>3.0.CO;2-3) · Kawchuk GN et al., PLoS One 2015 (doi:10.1371/journal.pone.0119470) · deWeber K et al., J Am Board Fam Med 2011 (doi:10.3122/jabfm.2011.02.100156) · Castellanos J, Axelrod D, Ann Rheum Dis 1990 (doi:10.1136/ard.49.5.308) · Harvard Health (https://www.health.harvard.edu/blog/knuckle-cracking-annoying-and-harmful-or-just-annoying-2018051413797) · Live Science (https://www.livescience.com/9729-knuckle-cracking-ig-nobel-prize.html)

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#knucklecracking #arthritis #bodyfacts #igNobel #shorts
```
- Tags: `knuckle cracking, does cracking knuckles cause arthritis, Donald Unger, Ig Nobel Prize, joint popping, why do knuckles crack, hand arthritis, joint cavitation, why does my body do that, sketch clinic`
- Custom thumbnail: `h013-knuckles/h013-knuckles-en-cover.png` (Shorts accept custom thumbnails now: upload it in Studio → Details → Thumbnail)
- Playlist: **Why Does My Body Do That?** (create it if missing; also add to **All Sketch Clinic Shorts**)

### h014-lister — English
- File: `h014-lister/h014-lister-en.mp4`
- Video language: English
- Subtitles file: `h014-lister/h014-lister-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `How a Sewage Chemical Saved a Boy's Leg #Shorts`
- Description:
```
Glasgow, August 1865: 11-year-old James Greenlees arrives with an open leg fracture, then often a death sentence. Joseph Lister, inspired by Pasteur's germ theory and by carbolic acid's use on Carlisle's sewage, dresses the wound with carbolic-soaked lint, and the boy walks out six weeks later. Lister's amputation deaths fell from about 45% to 15%, though rivals disputed his numbers.

Sources: RCPSG Lister exhibition (https://heritage.rcpsg.ac.uk/exhibits/show/lister-exhibition/lister-antiseptic-practice) · Lister J. Lancet 1867, "On the antiseptic principle" (https://sourcebooks.web.fordham.edu/mod/1867lister.asp) · Tröhler U. J R Soc Med 2015;108:280-287 (https://pmc.ncbi.nlm.nih.gov/articles/PMC4530413/) · Hektoen International (https://hekint.org/2017/01/22/joseph-lister-and-the-story-of-antiseptic-surgery/) · History Today (https://www.historytoday.com/node/53700) · RCS England, Frock coats to scrubs (https://www.rcseng.ac.uk/library-and-publications/library/blog/frock-coats-to-scrubs) · Smithsonian NMAH, Listerine (https://www.si.edu/object/listerine:nmah_1170944)

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#medicalhistory #josephlister #antiseptic #history #shorts
```
- Tags: `Joseph Lister, antiseptic surgery, carbolic acid, James Greenlees, history of surgery, germ theory, Louis Pasteur, Listerine, medical history, sketch clinic`
- Custom thumbnail: `h014-lister/h014-lister-en-cover.png` (Shorts accept custom thumbnails now: upload it in Studio → Details → Thumbnail)
- Playlist: **Medical History in 60 Seconds** (create it if missing; also add to **All Sketch Clinic Shorts**)

### h015-dancing — English
- File: `h015-dancing/h015-dancing-en.mp4`
- Video language: English
- Subtitles file: `h015-dancing/h015-dancing-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `She Danced for Days and Couldn't Stop #Shorts`
- Description:
```
Strasbourg, July 1518: a woman recorded as Frau Troffea starts dancing in the street and can't stop. Within a month about 400 people are dancing; doctors blame "hot blood", the council hires musicians, some dancers reportedly die (how many is disputed), and it ends only after a pilgrimage to a shrine of St Vitus. Historian John Waller argues it was mass psychogenic illness in a city crushed by famine and disease, not ergot poisoning.

Sources: Britannica, dancing plague of 1518 (https://www.britannica.com/event/dancing-plague-of-1518) · Waller J. "A forgotten plague: making sense of dancing mania", Lancet 2009;373:624-625 · National Geographic (https://www.nationalgeographic.com/history/article/dancing-plague-of-1518-strasbourg-choreomania) · Public Domain Review (https://publicdomainreview.org/essay/the-dancing-plague-of-1518/) · Smithsonian (https://www.smithsonianmag.com/smart-news/strange-case-dancing-mania-struck-germany-six-centuries-ago-today-180959549/)

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#dancingplague #medicalhistory #strasbourg #strangehistory #shorts
```
- Tags: `dancing plague, dancing plague of 1518, Strasbourg, Frau Troffea, dancing mania, mass psychogenic illness, John Waller, St Vitus, strange medical cases, sketch clinic`
- Custom thumbnail: `h015-dancing/h015-dancing-en-cover.png` (Shorts accept custom thumbnails now: upload it in Studio → Details → Thumbnail)
- Playlist: **Strange Medical Cases** (create it if missing; also add to **All Sketch Clinic Shorts**)

### h016-greyhair — English
- File: `h016-greyhair/h016-greyhair-en.mp4`
- Video language: English
- Subtitles file: `h016-greyhair/h016-greyhair-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `Can Stress Turn Your Hair White Overnight? #Shorts`
- Description:
```
Legend says Marie Antoinette's hair turned white from fear after the failed escape to Varennes in 1791 (her biographer thinks it was already greying). A hair can't change colour once it has grown: pigment is added at the root, by cells refilled from stem cells that run out with age.
In mice, stress nerves permanently used up those stem cells (Harvard, 2020); in people, some grey hairs regained colour when stress eased (Columbia, 2021). "Overnight whitening" is most likely sudden hair loss that takes the dark hairs first. Very early greying or patchy hair loss is worth a doctor's check.

Sources: Zhang B et al., Nature 2020;577:676-681 (doi:10.1038/s41586-020-1935-3) · Rosenberg AM et al., eLife 2021;10:e67437 (doi:10.7554/eLife.67437) · Nahm M, Navarini AA, Kelly EW, Int J Trichology 2013 (PMC3877474) · Navarini AA et al., Arch Dermatol 2009;145:656 · Harvard Health (https://www.health.harvard.edu/blog/can-stress-really-make-hair-or-fur-turn-gray-2020030619062) · Campan, Memoirs of the Court of Marie Antoinette (Project Gutenberg) · A. Fraser, Marie Antoinette: The Journey (2001)

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#greyhair #stress #MarieAntoinette #bodyfacts #shorts
```
- Tags: `grey hair, gray hair, can stress turn your hair grey, why does hair turn grey, Marie Antoinette syndrome, hair turned white overnight, canities subita, premature greying, why does my body do that, sketch clinic`
- Custom thumbnail: `h016-greyhair/h016-greyhair-en-cover.png` (Shorts accept custom thumbnails now: upload it in Studio → Details → Thumbnail)
- Playlist: **Why Does My Body Do That?** (create it if missing; also add to **All Sketch Clinic Shorts**)

### h017-insulin — English
- File: `h017-insulin/h017-insulin-en.mp4`
- Video language: English
- Subtitles file: `h017-insulin/h017-insulin-en.srt` (Subtitles → Add language: English → Upload file → With timing)
- Title: `How a Dying Boy Got the First Insulin Shot #Shorts`
- Description:
```
Toronto, January 1922: Leonard Thompson, a teenage boy weighing 65 pounds, is dying of diabetes, then a death sentence. Banting and Best's first extract barely works; twelve days later James Collip's purified insulin brings his blood sugar down, and he lives 13 more years. Banting, Best and Collip sold the patent to the University of Toronto for $1 each.

Sources: University of Toronto, The Discovery and Early Development of Insulin (https://collections.library.utoronto.ca/explore/insulin/about/patients) · PBS NewsHour (https://www.pbs.org/newshour/health/how-a-dying-boy-became-the-first-to-beat-diabetes) · Science Museum Group, Leonard Thompson 1908-1935 (https://collection.sciencemuseumgroup.org.uk/people/cp167047/leonard-thompson) · The Canadian Encyclopedia, The Discovery of Insulin (https://www.thecanadianencyclopedia.ca/en/article/the-discovery-of-insulin) · Science History Institute (https://sciencehistory.org/education/scientific-biographies/frederick-banting-charles-best-james-collip-and-john-macleod/) · NobelPrize.org (https://www.nobelprize.org/the-miracle-discovery-that-reversed-the-diabetes-death-sentence/)

Educational only — not medical advice. If you have symptoms, see a healthcare professional.

#medicalhistory #insulin #diabetes #history #shorts
```
- Tags: `insulin, discovery of insulin, Leonard Thompson, Frederick Banting, Charles Best, James Collip, type 1 diabetes, history of medicine, medical history, sketch clinic`
- Custom thumbnail: `h017-insulin/h017-insulin-en-cover.png` (Shorts accept custom thumbnails now: upload it in Studio → Details → Thumbnail)
- Playlist: **Medical History in 60 Seconds** (create it if missing; also add to **All Sketch Clinic Shorts**)

## Step 3 — Report back
Send the user: channel URL, and a table of episode → video URL (all Public).