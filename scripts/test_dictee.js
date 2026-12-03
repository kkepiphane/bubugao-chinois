// Tests de la correction du pinyin de l'Atelier dictée (comparePinyin), dans Bùbùgāo ET dans Zìzì.
// Le code est lu dans chaque index.html (entre DICTEE:DEBUT et DICTEE:FIN). Usage :  node scripts/test_dictee.js
const fs = require('fs'), path = require('path'), assert = require('assert');
const root = path.join(__dirname, '..');
const bloc = f => { const h = fs.readFileSync(path.join(root, f), 'utf8'), a = h.indexOf('/* DICTEE:DEBUT'), b = h.indexOf('/* DICTEE:FIN */');
  if (a < 0 || b < 0) throw new Error(f + ' : bloc DICTEE introuvable'); return h.slice(a, b); };
const apps = { 'Bùbùgāo': bloc('index.html'), 'Zìzì': bloc('caracteres/index.html') };
const XIE = [['xie', 'xie'], [[4], [0]]], NIHAO = [['ni', 'hao'], [[3, 2], [3]]];
const tests = [
  ['chiffres collés : xie4xie', c => assert.ok(c('xie4xie', ...XIE).ok)],
  ['accents : xièxie', c => assert.ok(c('xièxie', ...XIE).ok)],
  ['ton neutre écrit 5 ou 0 : xie4 xie5 / xie4 xie0', c => { assert.ok(c('xie4 xie5', ...XIE).ok); assert.ok(c('xie4 xie0', ...XIE).ok); }],
  ['majuscules et espaces en trop : « Nǐ  Hǎo »', c => assert.ok(c(' Nǐ  Hǎo ', ...NIHAO).ok)],
  ['ton prononcé (sandhi) accepté aussi : ni2 hao3', c => assert.ok(c('ni2 hao3', ...NIHAO).ok)],
  ['mauvais ton : xie3xie → syllabe 1 lettres justes, ton faux', c => { const r = c('xie3xie', ...XIE); assert.ok(!r.ok); assert.deepStrictEqual(r.syl[0], { lettres: true, ton: false }); assert.deepStrictEqual(r.syl[1], { lettres: true, ton: true }); }],
  ['ton oublié : ni hao → les deux tons faux', c => { const r = c('ni hao', ...NIHAO); assert.ok(!r.ok); assert.ok(r.syl.every(s => s.lettres && !s.ton)); }],
  ['mauvaise syllabe : xue4xie → syllabe 1 fausse', c => { const r = c('xue4xie', ...XIE); assert.ok(!r.ok); assert.strictEqual(r.syl[0].lettres, false); }],
  ['séparées par un espace, la 2e reste corrigée même si la 1re est fausse : xue4 xie', c => { const r = c('xue4 xie', ...XIE); assert.strictEqual(r.syl[0].lettres, false); assert.deepStrictEqual(r.syl[1], { lettres: true, ton: true }); }],
  ['ü : nü3 / nv3 / nu:3 / nǚ', c => { for (const t of ['nü3', 'nv3', 'nu:3', 'nǚ']) assert.ok(c(t, ['nv'], [[3]]).ok, t); }],
  ['lettres en trop : xie4xie5a → faux', c => assert.ok(!c('xie4xie5a', ...XIE).ok)],
  ['réponse vide → faux', c => assert.ok(!c('', ...XIE).ok)],
  ['un seul caractère : hǎo, hao3', c => { assert.ok(c('hǎo', ['hao'], [[3]]).ok); assert.ok(c('hao3', ['hao'], [[3]]).ok); assert.ok(!c('hao4', ['hao'], [[3]]).ok); }],
  ['apostrophe : xi’an / xi1 an1', c => { assert.ok(c("xi1'an1", ['xi', 'an'], [[1], [1]]).ok); assert.ok(c('xī ān', ['xi', 'an'], [[1], [1]]).ok); }],
];
let ko = 0;
assert.strictEqual(apps['Bùbùgāo'], apps['Zìzì'], 'Les deux applis doivent avoir exactement le même code de dictée');
console.log('OK    même code de dictée dans Bùbùgāo et Zìzì');
for (const [nom, code] of Object.entries(apps)) {
  const c = new Function(code + '\nreturn comparePinyin;')();
  for (const [t, fn] of tests) { try { fn(c); console.log(`OK    ${nom} · ${t}`); } catch (e) { ko++; console.log(`ÉCHEC ${nom} · ${t}\n      ${e.message}`); } }
}
console.log(ko ? `\n${ko} test(s) en échec` : '\nTOUT EST BON'); process.exit(ko ? 1 : 0);
