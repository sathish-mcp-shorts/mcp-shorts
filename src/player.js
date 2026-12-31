/*
 * File: player.js
 * Author: AI Assistant
 * Created: 2026-12-30
 * Purpose: Deterministic animation player. window.seek(t) draws the frame at t.
 *
 * Scene markup:
 *   <section data-scene="N">   visible while narration line N plays
 *   data-at="S+0.4"            appears 0.4s after sentence S of that line starts
 *                              ("S-9" is already visible when the scene opens)
 *   data-out="S+0.4"           disappears at that time
 *   data-draw                  SVG stroke draws itself in instead of fading
 */
const clamp = (x) => Math.max(0, Math.min(1, x));
const ease = (x) => 1 - Math.pow(1 - clamp(x), 3);

window.setup = (timeline) => {
  const cue = (line, spec) => {
    const m = /^(\d+)([+-][\d.]+)?$/.exec(spec);
    if (!m || line.sentences[m[1]] === undefined) throw new Error(`Bad cue: ${spec}`);
    return line.sentences[m[1]] + Number(m[2] || 0);
  };
  const scenes = [...document.querySelectorAll('[data-scene]')].map((el) => {
    const line = timeline.lines[el.dataset.scene];
    const items = [...el.querySelectorAll('[data-at]')].map((node) => ({
      node,
      at: cue(line, node.dataset.at),
      out: node.dataset.out ? cue(line, node.dataset.out) : Infinity,
      draw: 'draw' in node.dataset,
    }));
    items.filter((i) => i.draw).forEach((i) => {
      i.node.setAttribute('pathLength', 1);
      i.node.style.strokeDasharray = 1;
    });
    return { el, line, items };
  });
  const caption = document.getElementById('caption');
  const bar = document.getElementById('bar');

  window.seek = (t) => {
    for (const { el, line, items } of scenes) {
      const on = t >= line.start && t < line.end;
      el.style.display = on ? 'block' : 'none';
      if (!on) continue;
      for (const { node, at, out, draw } of items) {
        const p = ease((t - at) / 0.4);
        const gone = clamp((t - out) / 0.2);
        node.style.opacity = (draw ? (p > 0 ? 1 : 0) : p) * (1 - gone);
        if (draw) node.style.strokeDashoffset = 1 - p;
        else node.style.translate = `0 ${(1 - p) * 40}px`;
      }
    }
    const c = timeline.captions.find((x) => t >= x.start && t < x.end);
    caption.textContent = c ? c.text : '';
    bar.style.width = `${(100 * t) / timeline.duration}%`;
  };
  window.seek(0);
};
