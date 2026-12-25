// node race.mjs  —  a one-second horizontal race in simulated time
import assert from 'node:assert/strict';

const speeds = { chase: 64, flee: 84 };

// Both runners move right. Put the pointer ahead for chase and behind for flee.
// Assume no missed ticks, state changes, obstacles or screen edges.
function distance(speed, ticks, keepFraction) {
  let x = 0;
  for (let i = 0; i < ticks; i++) {
    x += speed / ticks;
    if (!keepFraction) x = Math.round(x);
  }
  return Math.round(x);
}

const rounds = [
  { ticks: 20, keepFraction: false, expected: [60, 80] },
  { ticks: 60, keepFraction: false, expected: [60, 60] },
  { ticks: 60, keepFraction: true,  expected: [64, 84] },
];

for (const { ticks, keepFraction, expected } of rounds) {
  const result = Object.values(speeds).map(v => distance(v, ticks, keepFraction));
  assert.deepEqual(result, expected);
  console.log(ticks, keepFraction ? '保留小数' : '每步取整', '追', result[0], '逃', result[1]);
}
