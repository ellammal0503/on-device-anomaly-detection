# On-Device Multi-Agent System for Behavior-Based Anomaly & Fraud Detection

## 📌 Problem Statement
A **multi-agent system** that runs fully on-device, continuously learning and modeling user behaviour patterns to detect anomalies or potential fraud in real-time, without sending sensitive data to external servers.  

The system monitors behaviour signals like:
- Touch patterns
- Typing rhythm
- App usage sequences
- Device motion

It builds a local model of “normal” behaviour and raises alerts when anomalies are detected (e.g., unauthorized access, bot-like behaviour, spoofing).

---

## 🎯 Objectives
- Privacy-preserving anomaly detection (local-only, no raw data exfiltration).
- Modular **multi-agent architecture** for sensing, modeling, fusion, and response.
- Real-time inference on constrained devices (smartphones).
- Continual learning to adapt to user drift while preventing attacker adaptation.
- UX-friendly: low false positives, explainable alerts.

---

## 🚀 Key Features
- On-device lightweight ML models (quantized autoencoders, one-class models).
- Sensor-specific agents (touch, typing, motion, app usage).
- Fusion agent to combine anomaly scores across modalities.
- Incremental learning agent for continual adaptation.
- Policy agent for graded responses (logging → step-up auth → blocking).

---

## 📂 Repo Structure
on-device-anomaly-detection/
│
├── docs/ # Documentation (this folder)
├── src/ # Source code (agents, models, utils)
├── models/ # Placeholder for Hugging Face links
├── datasets/ # Placeholder for dataset links
└── LICENSE


---

## 🏗️ How to Run
```bash
cd src
pip install -r requirements.txt
venv) (base) karthickkumarasamy@Karthicks-MacBook-Air on-device-anomaly-detection % cd src 
(venv) (base) karthickkumarasamy@Karthicks-MacBook-Air src % python generate_synthetic_events.py 
✅ Synthetic 50 events saved to ../data/events.json
   • Normal subsets saved for each agent.
(venv) (base) karthickkumarasamy@Karthicks-MacBook-Air src % python phase1_master.py            
📂 Loading data...
   • Touch normal: 50
   • Typing normal: 50
   • App normal: 50
   • Movement normal: 50
   • Test events: 50

✅ All agents trained successfully

Event 1 | scores = {'touch': -0.6367995315028963, 'typing': 1.1654899929257947, 'app': -1.368704870911193, 'movement': 0.6628749924907033} | fraud_labels = ['app']
Event 2 | scores = {'touch': -0.38818085910496664, 'typing': 0.09725373723386527, 'app': 0.44295743192532633, 'movement': 1.0584886769078026} | fraud_labels = []
Event 3 | scores = {'touch': 1.1606671416282364, 'typing': 0.7752408192368659, 'app': 1.3667852287360018, 'movement': 0.11853263334417813} | fraud_labels = []
Event 4 | scores = {'touch': 0.4675013502794622, 'typing': 0.07728971242126892, 'app': 0.10702005126689887, 'movement': -0.17960372210873063} | fraud_labels = []
Event 5 | scores = {'touch': -0.8175245864785875, 'typing': 1.0305393729605268, 'app': -0.9727786722780465, 'movement': -0.4451378820419906} | fraud_labels = ['touch']
Event 6 | scores = {'touch': -0.3056856349800709, 'typing': -0.33168907723045143, 'app': 0.5269417770899332, 'movement': 0.40984511542371954} | fraud_labels = []
Event 7 | scores = {'touch': 0.8613048937511406, 'typing': -0.404933672273633, 'app': 1.5227561554702715, 'movement': -0.7305408566027705} | fraud_labels = ['movement']
Event 8 | scores = {'touch': -0.20502856130336064, 'typing': 0.7421904095086076, 'app': 1.5827449734449908, 'movement': 0.9086482999453299} | fraud_labels = []
Event 9 | scores = {'touch': 1.4135616356272793, 'typing': -1.3839639129410668, 'app': -0.5048658920752368, 'movement': -0.2598974171249321} | fraud_labels = ['typing']
Event 10 | scores = {'touch': 0.6117414949324375, 'typing': 1.0371210927531593, 'app': -1.5606690884302945, 'movement': 0.755433534524474} | fraud_labels = ['app']
Event 11 | scores = {'touch': -0.6194533941035214, 'typing': -0.18607707797166578, 'app': -0.44487707410051763, 'movement': -0.8420459580823095} | fraud_labels = ['movement']
Event 12 | scores = {'touch': 0.2322846526499185, 'typing': -0.34266386246873154, 'app': -0.048950875467371, 'movement': 0.09463696152697522} | fraud_labels = []
Event 13 | scores = {'touch': 0.39687546537979657, 'typing': 0.06138959035788061, 'app': -1.0927563082274847, 'movement': 0.15918135288860455} | fraud_labels = ['app']
Event 14 | scores = {'touch': -0.6222378114662176, 'typing': 0.45923602725454793, 'app': -0.9967741994679341, 'movement': 0.45148542391631624} | fraud_labels = []
Event 15 | scores = {'touch': 0.4768930239975102, 'typing': -1.0253731726138193, 'app': -0.8887943271134395, 'movement': -0.3569451239966687} | fraud_labels = ['typing']
Event 16 | scores = {'touch': -0.034177208740176726, 'typing': 0.09507911054977397, 'app': 0.8268858669635291, 'movement': -0.4085178870208652} | fraud_labels = []
Event 17 | scores = {'touch': -0.43766303196560147, 'typing': -0.5181676148599327, 'app': 0.5869305950646524, 'movement': 0.24523220135348456} | fraud_labels = []
Event 18 | scores = {'touch': -0.11629275745384865, 'typing': -0.8326403487993614, 'app': -1.1167518354173724, 'movement': -1.0330122542689868} | fraud_labels = ['typing', 'app', 'movement']
Event 19 | scores = {'touch': -0.8558400495640699, 'typing': 0.20481293526968086, 'app': 1.1508254840270127, 'movement': -0.0660300882996087} | fraud_labels = ['touch']
Event 20 | scores = {'touch': 0.414616758905381, 'typing': -0.5245006848032957, 'app': 1.6787270822045415, 'movement': 0.37844088870959736} | fraud_labels = []
Event 21 | scores = {'touch': 0.07970985448980206, 'typing': 0.6075374387364247, 'app': 1.2588053563815071, 'movement': 0.4630980712100035} | fraud_labels = []
Event 22 | scores = {'touch': -0.5861693374483927, 'typing': -0.49281073793826013, 'app': 0.9588612665079113, 'movement': 0.0021709378570089477} | fraud_labels = []
Event 23 | scores = {'touch': -0.49467007914878264, 'typing': -1.2938509226744226, 'app': 1.5947427370399345, 'movement': -0.43897644776033334} | fraud_labels = ['typing']
Event 24 | scores = {'touch': -0.10683681442871722, 'typing': 0.5265239853058379, 'app': -0.9127898543033273, 'movement': 0.8679880014772569} | fraud_labels = []
Event 25 | scores = {'touch': -0.15714827214848795, 'typing': -0.2206122754877822, 'app': -0.03695311187242717, 'movement': -0.7372754787969967} | fraud_labels = ['movement']
Event 26 | scores = {'touch': -1.1630855632515846, 'typing': 0.3172501998755731, 'app': -0.7808144547589451, 'movement': -0.08334649042668459} | fraud_labels = ['touch']
Event 27 | scores = {'touch': -0.42339045821183535, 'typing': -0.25689666739270284, 'app': -0.6488390552145629, 'movement': -0.6140469356545943} | fraud_labels = ['movement']
Event 28 | scores = {'touch': 0.31333561624823403, 'typing': -0.21606164252536164, 'app': -0.5888502372398436, 'movement': 0.12930608628199772} | fraud_labels = []
Event 29 | scores = {'touch': -0.7653597991855231, 'typing': -0.6348123220689118, 'app': -0.3968860197207423, 'movement': 0.5593849746641296} | fraud_labels = ['touch']
Event 30 | scores = {'touch': 1.2114604961123636, 'typing': -0.877915709367382, 'app': 1.2708031199764511, 'movement': -0.3857433594678799} | fraud_labels = ['typing']
Event 31 | scores = {'touch': 0.8684700568050815, 'typing': 0.6281125186868682, 'app': -1.0927563082274847, 'movement': -0.5179951289110367} | fraud_labels = ['app']
Event 32 | scores = {'touch': -0.4433062392083979, 'typing': -0.6793838160778053, 'app': 0.4069641411404948, 'movement': 0.44399502898339227} | fraud_labels = []
Event 33 | scores = {'touch': -0.2929397756689895, 'typing': 0.23212384435196298, 'app': -1.4766847432656875, 'movement': -0.25160950612841404} | fraud_labels = ['app']
Event 34 | scores = {'touch': -0.20298232846851497, 'typing': -1.3687991709401603, 'app': -1.080758544632541, 'movement': 0.594154290979576} | fraud_labels = ['typing', 'app']
Event 35 | scores = {'touch': -0.4575633821427987, 'typing': -0.497359641811897, 'app': 0.2149999236213934, 'movement': -0.24953548509094756} | fraud_labels = []
Event 36 | scores = {'touch': -0.04393902858533621, 'typing': 1.2417199202963691, 'app': 0.2149999236213934, 'movement': -0.19881118291446911} | fraud_labels = []
Event 37 | scores = {'touch': -0.5302322642548427, 'typing': 0.23517393277484822, 'app': -1.7286377787595082, 'movement': -0.2939474017219591} | fraud_labels = ['app']
Event 38 | scores = {'touch': -0.41387973223377994, 'typing': 0.06840731193112648, 'app': -0.10893969344209019, 'movement': -0.3768725995202229} | fraud_labels = []
Event 39 | scores = {'touch': -0.17347469115804182, 'typing': 1.0059476605159074, 'app': 1.2947986471663386, 'movement': 0.4058951326354257} | fraud_labels = []
Event 40 | scores = {'touch': 1.2106914236234019, 'typing': -0.426993540011934, 'app': 0.6709149402292592, 'movement': 1.1389356519238552} | fraud_labels = []
Event 41 | scores = {'touch': -0.8022901144770961, 'typing': -0.22789786183954192, 'app': -1.3447093437213054, 'movement': 0.18774576827388276} | fraud_labels = ['touch', 'app']
Event 42 | scores = {'touch': -0.5370967115141076, 'typing': 0.21896040476669787, 'app': 0.14301334205173039, 'movement': -0.2532587483540918} | fraud_labels = []
Event 43 | scores = {'touch': -0.19062840893713504, 'typing': -0.20511837079043616, 'app': -0.06094863906231484, 'movement': -0.12628322894707225} | fraud_labels = []
Event 44 | scores = {'touch': 0.9846363100873994, 'typing': -0.8246981661435058, 'app': 1.0068523208876867, 'movement': -0.7055153257332227} | fraud_labels = ['typing', 'movement']
Event 45 | scores = {'touch': 0.14591120575233604, 'typing': 1.6558254263674352, 'app': -0.7928122183538889, 'movement': 0.4137939313154278} | fraud_labels = []
Event 46 | scores = {'touch': 0.624671264561838, 'typing': -0.46815599848693135, 'app': 0.5989283586595961, 'movement': 0.6635175128888703} | fraud_labels = []
Event 47 | scores = {'touch': -0.3286368617795236, 'typing': 1.081207585637624, 'app': 0.7429015217989222, 'movement': -0.06740157227839531} | fraud_labels = []
Event 48 | scores = {'touch': 1.5404709106527166, 'typing': 0.5996110128322464, 'app': 1.3907807559258893, 'movement': -0.6430577618437915} | fraud_labels = ['movement']
Event 49 | scores = {'touch': 0.4174441513036362, 'typing': -0.4573685651799952, 'app': 0.04703123329217969, 'movement': 0.035770301170401884} | fraud_labels = []
Event 50 | scores = {'touch': -0.279734417872765, 'typing': 0.5347007901480691, 'app': -1.5606690884302945, 'movement': -0.8831479275954441} | fraud_labels = ['app', 'movement']

📊 Total events: 50
🚨 Anomalies detected: 24
💾 Anomalies saved to ../data/anomalies.json
