// Rebuild the board of a Color Wars game at any turn (browser or Node).
// const g = await (await fetch('data/boards_final/r01-s01.json')).json();
// const all = boards(g);  // all[t] = 1224-char string, row by row (36 columns, 34 rows)
function boards(g) {
  const out = [g.start], bd = g.start.split('');
  const chunks = g.last_turn ? g.changes.split(',') : [];
  for (const c of chunks) {
    for (let k = 0; k < c.length; k += 3) bd[parseInt(c[k], 36) * 36 + parseInt(c[k + 1], 36)] = c[k + 2];
    out.push(bd.join(''));
  }
  return out;
}
if (typeof module !== 'undefined') module.exports = { boards };
