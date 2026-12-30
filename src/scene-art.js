/* ---------- 畫圖 ---------- */
const N = '#1f3262';
const st = (w = 4) => `stroke="${N}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
function win(x, y, w, h, c) { return `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}" ${st(3)}/><path d="M${x + w / 2} ${y}v${h}M${x} ${y + h * .4}h${w}" ${st(2.5)} fill="none"/><path d="M${x + 5} ${y + h - 8}l${w * .3} ${-h * .4}" stroke="#fff" stroke-width="5" opacity=".6"/>`; }
function block(x, y, w, h, fill, dark, cols, rows, o = {}) {
  let s = `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${fill}" ${st()}/><rect x="${x + w - w * .14}" y="${y + 2}" width="${w * .14 - 2}" height="${h - 2}" fill="${dark}"/><rect x="${x - 8}" y="${y - 14}" width="${w + 16}" height="18" rx="3" fill="${dark}" ${st()}/>`;
  const cw = (w * .84) / cols, rh = (h - (o.skip || 0)) / rows;
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
    const wx = x + 14 + c * cw, wy = y + 22 + r * rh, ww = cw - 22, wh = Math.min(rh - 44, 74), k = (r * 3 + c * 5 + x) % 7;
    s += win(wx, wy, ww, wh, k < 2 ? '#ffe08a' : '#bfe6ee');
    if (k === 3) s += `<rect x="${wx + 4}" y="${wy + wh + 5}" width="${ww - 8}" height="20" rx="3" fill="#f4f4ee" ${st(3)}/><path d="M${wx + 12} ${wy + wh + 12}h${ww - 24}" ${st(2)}/>`;
    if (k === 5) s += `<path d="M${wx - 6} ${wy + wh + 8}h${ww + 12}" ${st(3)}/><path d="M${wx + 2} ${wy + wh + 8}h18v24h-18z" fill="#f06b5b" ${st(2.5)}/><path d="M${wx + 26} ${wy + wh + 8}h15v30h-15z" fill="#fff" ${st(2.5)}/>`;
  }
  return s;
}
const tree = (x, y, r, c = '#4d9c62', d = '#37794b') => `<path d="M${x - 9} ${y}q4-${r} -2-${r * 1.6}h22q-6 ${r * .6} 0 ${r * 1.6}z" fill="#8a5a3c" ${st()}/><g ${st()}><circle cx="${x - r * .6}" cy="${y - r * 1.7}" r="${r * .7}" fill="${c}"/><circle cx="${x + r * .65}" cy="${y - r * 1.65}" r="${r * .68}" fill="${d}"/><circle cx="${x}" cy="${y - r * 2.2}" r="${r * .85}" fill="${c}"/></g><circle cx="${x - r * .25}" cy="${y - r * 2.4}" r="${r * .3}" fill="#7fc48b"/>`;
const TRASH = [
  `<path d="M-17-44h34l-6 44h-22z" fill="#fff" ${st()}/><path d="M-14-28h28l-2 14h-24z" fill="#ff8a1f"/><path d="M-20-50h40v8h-40z" fill="#e9e4d8" ${st(3.5)}/><path d="M4-50l8-20" ${st(5)}/>`,
  `<path d="M-26-4q-6-18 8-20 2-14 18-8 14-8 18 6 14 6 4 22z" fill="#fff" ${st()}/><path d="M-10-14q8-6 14 2" fill="none" ${st(3)}/>`,
  `<path d="M-30-22h60l-7 22h-46z" fill="#f7f1df" ${st()}/><path d="M-30-22l10-22h50l0 22z" fill="#fffdf4" ${st()}/><path d="M-8-22q8 14 16 0" fill="#c67b2f"/>`,
  `<path d="M-26 0q-10-36 12-44l-6-16 14 8 6-10 6 10 14-8-6 16q24 10 12 44z" fill="#f06b5b" ${st()}/><path d="M-12-14q-2-16 8-20" fill="none" stroke="#fff" stroke-width="4" opacity=".7"/>`,
  `<g transform="rotate(78)"><rect x="-32" y="-14" width="24" height="42" rx="5" fill="#58b7cf" ${st()}/><path d="M-32 0h24" stroke="#fff" stroke-width="6"/></g>`];
function person(k, on) {
  const c = { home: ['#7a5bb0', '#4b3a6e', '#d9d9de'], shop: ['#ffffff', '#c44b3a', '#3a3a44'], walk: ['#2f9c95', '#33508f', '#6b4a3a'] }[k];
  return `<ellipse cx="0" cy="3" rx="40" ry="7" fill="${N}" opacity=".2"/><path d="M-22-60h44l2 60h-18l-6-36-6 36h-18z" fill="${c[1]}" ${st()}/><path d="M-26-126q26-14 52 0l5 70h-62z" fill="${c[0]}" ${st()}/>${k === 'shop' ? `<path d="M-16-122h32l6 72h-44z" fill="#f06b5b" ${st(3)}/>` : ''}
<path d="M-25-120q-20 26-8 52" fill="none" stroke="${N}" stroke-width="18" stroke-linecap="round"/><path d="M-25-120q-20 26-8 52" fill="none" stroke="${c[0]}" stroke-width="11" stroke-linecap="round"/><path d="${on ? 'M25-120q26-10 30-42' : 'M25-120q20 26 8 52'}" fill="none" stroke="${N}" stroke-width="18" stroke-linecap="round"/><path d="${on ? 'M25-120q26-10 30-42' : 'M25-120q20 26 8 52'}" fill="none" stroke="${c[0]}" stroke-width="11" stroke-linecap="round"/><circle cx="${on ? 55 : 33}" cy="${on ? -166 : -64}" r="8" fill="#f6c79c" ${st(3)}/>
<circle cx="0" cy="-154" r="29" fill="#f6c79c" ${st()}/><path d="M-30-154q-4-36 30-36t30 36q-10-20-30-18-20-2-30 18z" fill="${c[2]}" ${st(3.5)}/><circle cx="-9" cy="-150" r="3.5" fill="${N}"/><circle cx="11" cy="-150" r="3.5" fill="${N}"/><path d="${on ? 'M-9-139q10 11 20 0' : 'M-6-136h14'}" fill="none" ${st(3.5)}/>
<g transform="translate(0,-222)">${on ? `<circle r="21" fill="#2f7d4f" ${st(3.5)}/><path d="M-9 0l7 8 12-15" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>` : `<path d="M-24-20h48q8 0 8 8v22q0 8-8 8h-16l-8 12-8-12h-16q-8 0-8-8v-22q0-8 8-8z" fill="#fff" ${st(3.5)}/><circle cx="-13" cy="0" r="4" fill="${N}"/><circle cy="0" r="4" fill="${N}"/><circle cx="13" cy="0" r="4" fill="${N}"/>`}</g>`;
}
function backdrop() {
  const far = [[0, 330, 90], [80, 270, 70], [165, 350, 95], [255, 230, 60], [560, 210, 80], [650, 300, 95], [900, 180, 66], [975, 260, 100], [1090, 330, 80], [1170, 210, 74], [1260, 290, 90]];
  let s = `<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop id="s1" offset="0"/><stop id="s2" offset="1"/></linearGradient><clipPath id="wallc"><path d="M0 440H292L400 548V900H0z"/></clipPath></defs>
<rect x="-1600" y="-900" width="4800" height="1700" fill="url(#sky)" id="skyr"/><g id="sun"><circle r="105" fill="#fff3b0" opacity=".45"/><circle r="66" fill="#ffd34d"/></g>
<g class="cloud" fill="#fff" opacity=".85"><path d="M330 120q10-44 56-34 24-40 66-14 46-6 48 48z"/><path d="M1010 90q8-32 42-26 20-28 50-10 36-2 36 36z"/></g>
<path d="M-1600 560V420Q-300 420 0 330 180 210 330 250 520 130 760 260 980 170 1180 290 1400 230 1600 330H3200V560z" fill="#8fc0a5"/><path d="M-1600 600V500Q0 430 250 380 520 250 800 370 1100 300 1600 420H3200V600z" fill="#76ad93"/>`;
  s += far.map(([x, y, w], k) => `<rect x="${x}" y="${y}" width="${w}" height="620" fill="${k % 2 ? '#a9cfd6' : '#bcdbdc'}"/><path d="M${x + 14} ${y + 24}v420M${x + w / 2} ${y + 24}v420M${x + w - 14} ${y + 24}v420" stroke="#8fbac6" stroke-width="7" stroke-dasharray="12 13"/>`).join('');
  s += block(395, 210, 240, 540, '#8ed1bd', '#63ad98', 3, 4, { skip: 90 });
  s += block(655, 150, 310, 595, '#f2937c', '#d26f5a', 4, 4, { skip: 210 });
  s += block(1310, 190, 330, 555, '#f7c95c', '#dba53a', 4, 4, { skip: 170 });
  // 小食店
  s += `<rect x="668" y="560" width="284" height="184" fill="#5a3a2c" ${st()}/><rect x="682" y="600" width="180" height="84" fill="#ffe9b0"/><path d="M694 684v-30q14-20 28 0v30M740 684v-44h34v44M790 684v-26q18-22 36 0v26" fill="#d9822b" ${st(3)}/><rect x="672" y="682" width="200" height="62" fill="#f8f3e6" ${st()}/><path d="M672 702h200" stroke="#f06b5b" stroke-width="10"/>
<g ${st()}>${[0, 1, 2, 3, 4, 5].map(i => `<path d="M${655 + i * 52} 536h52l4 44q-26 22-54 0z" fill="${i % 2 ? '#fff' : '#f06b5b'}"/>`).join('')}</g><rect x="690" y="478" width="240" height="60" rx="8" fill="${N}"/><text x="810" y="521" text-anchor="middle" fill="#ffe08a" font-size="40" font-weight="800" letter-spacing="8">小食店</text>`;
  // 公園
  s += tree(1010, 742, 62) + tree(1205, 742, 70, '#5cab6e') + `<g ${st()}><path d="M978 742v-92h70v92M1182 742v-92h118v92" fill="none"/><path d="M996 742v-92M1014 742v-92M1032 742v-92M1200 742v-92M1220 742v-92M1240 742v-92M1260 742v-92M1280 742v-92" stroke-width="5"/><rect x="1046" y="600" width="24" height="142" fill="#e8dfc8"/><rect x="1162" y="600" width="24" height="142" fill="#e8dfc8"/><path d="M1034 604q82-62 164 0v-30q-82-60-164 0z" fill="#4d9c62"/></g><text x="1120" y="588" text-anchor="middle" fill="#fff" stroke="${N}" stroke-width="8" paint-order="stroke" stroke-linejoin="round" font-size="36" font-weight="800" letter-spacing="8">公園</text>
<path d="M1072 742V640q44-30 88 0v102z" fill="#cfe8c4"/><path d="M1072 742q44-46 88 0z" fill="#efe0b8"/>`;
  s += `<rect x="1330" y="610" width="270" height="134" fill="#c98f2e" ${st()}/><path d="M1330 632h270M1330 654h270M1330 676h270M1330 698h270M1330 720h270" ${st(2.5)}/>`;
  // 石牆樹、石牆、樓梯、斜路
  s += `<path d="M-1600 440H292l0 27h27v27h27v27h27v27h27L640 742H3200V1200H-1600z" fill="#ece3d0" ${st()}/><g clip-path="url(#wallc)"><rect y="462" width="400" height="440" fill="#b7ada0"/>${Array.from({ length: 6 }, (_, r) => Array.from({ length: 6 }, (_, c) => `<rect x="${c * 76 - (r % 2) * 38}" y="${466 + r * 50}" width="70" height="44" rx="11" fill="${['#cbc1b2', '#a99e91', '#beb4a5', '#d3cabc'][(r * 5 + c * 3) % 4]}"/>`).join('')).join('')}</g>
<g fill="none" stroke="#7d5a43" stroke-width="13" stroke-linecap="round"><path d="M34 452q-10 90 22 150M58 452q28 60 10 176M84 452q38 44 60 130M40 520q-40 40-34 110"/></g>${tree(58, 446, 88, '#3f8a56', '#2f6e44')}
<path d="M0 440H292M292 440v27h27v27h27v27h27v27h27L640 742" fill="none" ${st(6)}/><path d="M300 396l108 104V548M300 396v44M408 500L650 696v46M480 558v50M560 623v50" fill="none" stroke="#c0504a" stroke-width="7" stroke-linecap="round"/>
<path d="M400 548L640 742H1700v36H600L400 616z" fill="#d8cdb6"/><path d="M640 742H3200" ${st(5)}/>
<path d="M-1600 1200V840H330Q480 846 590 792H3200V1200z" fill="#5d6780" ${st(5)}/><path d="M600 822H3200M588 836H3200" stroke="#f7c95c" stroke-width="5"/><path d="M640 875h110M840 875h110M1040 875h110M1240 875h110M1440 875h110" stroke="#fff" stroke-width="7" opacity=".8"/>`;
  // 垃圾桶
  s += `<g transform="translate(1530,742)"><ellipse cx="0" cy="4" rx="58" ry="9" fill="${N}" opacity=".25"/><path d="M-44-104h88l-7 104h-74z" fill="#ff8a1f" ${st()}/><path d="M18-102h24l-6 100h-22z" fill="#d96b0c"/><path d="M-52-122h104v20h-104z" fill="#ffa64d" ${st()}/><rect x="-30" y="-84" width="60" height="18" rx="7" fill="${N}"/></g>`;
  return s;
}
