// 霞姐的一天：純規則，沒有畫面。分數是遊戲數值，不是真實統計。
const START = 10, GOAL = 6, PICK = 2;
// 每一幕兩個選擇：[體力, 街道]。help 是街坊改變習慣之後的結果
const DAY = [
  { id: 'soup',  a: [-3, 0],  b: [-2, -1], help: { a: [-1, 0], b: [-1, 0] } },
  { id: 'glass', a: [-4, 0],  b: [-1, -2], help: { a: [0, 0],  b: [0, 0] } },
  { id: 'heat',  a: [1, -1],  b: [-3, 0],  help: { a: [2, 0],  b: [-2, 0] } },
  { id: 'bin',   a: [-2, 0],  b: [0, -3],  help: { a: [0, 0],  b: [0, 0] } },
  { id: 'drain', a: [-2, 0],  b: [0, -3],  help: { a: [-1, 0], b: [0, -1] } },
];
const clamp = n => Math.max(0, Math.min(START, n));
// 走完一天：choices 是 'a'/'b' 陣列，habits 是街坊改變了的習慣
function run(choices, habits = []) {
  let power = START, street = START; const log = [];
  choices.forEach((c, i) => {
    const d = DAY[i], [p, s] = habits.includes(d.id) ? d.help[c] : d[c], was = [power, street];
    power = clamp(power + p); street = clamp(street + s);
    log.push({ id: d.id, c, p, s, was, now: [power, street], lost: Math.max(0, -p) + Math.max(0, -s) });
  });
  return { power, street, log, ok: choices.length === DAY.length && power >= GOAL && street >= GOAL };
}
