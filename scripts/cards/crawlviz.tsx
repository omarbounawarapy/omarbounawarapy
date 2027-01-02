// A part of CrawlViz's real crawl from "Diabetes" (names, scores and stages read from docs/assets/graph-real-crawl.jpg),
// with the page "Pancreatic" selected: as in the app, its path back to the seed stays and the rest fades. Drawn with CrawlViz's colours, page sizes, rings and link curves (drawPages.js, pageText.ts, layout.ts).
import { createRoot } from "react-dom/client";
import { RELEVANCE, STAGE_FILL, STAGE_STROKE } from "@crawlviz/features/graph/graphColors";
import { edgeCurve } from "@crawlviz/features/graph/layout";
import { radiusOf } from "@crawlviz/features/graph/pageText";
import { colorVar } from "@crawlviz/shared/theme";
import "@crawlviz/shared/theme/tokens.css";
import { text as copy } from "./copy";
import "./crawlviz.css";

const C = { x: 440, y: 152 }, ASPECT = 2.45;
type Page = { a: number; r: number; state?: string; name?: string; side?: "l" | "r" | "t" | "b"; score?: number; rel?: number; more?: string; from?: Page; depth?: number; picked?: boolean };
const E = "EXPANDED", F = "FILTERED", N = "CREATED";
const sulf: Page = { a: 191, r: 84, state: E, name: "Sulfonylurea", side: "b", score: 82, rel: 0.82 };
const t3c: Page = { a: -3, r: 84, state: E, name: "Type 3c diabetes", side: "b" };
const pages: Page[] = [
  sulf, t3c,
  { a: -128, r: 102, state: F, rel: 0.5, name: "Fetal distress", side: "l" }, { a: -117, r: 106, state: F, rel: 0.6 },
  { a: -107, r: 108, state: E, name: "Blood glucose", side: "t", rel: 0.9 }, { a: -97, r: 108, state: F, rel: 0.75 },
  { a: -87, r: 108, more: "+272 pages", side: "t" }, { a: -77, r: 108, state: N }, { a: -68, r: 108, state: F, name: "Polyuria", side: "t" },
  { a: -56, r: 104, state: E, name: "Type 2 diabetes", side: "r" }, { a: -36, r: 92, state: N, name: "Obesity", side: "r" },
  { a: 36, r: 92, state: F, name: "Insulin", side: "r" }, { a: 49, r: 98, state: F, name: "Beta cell", side: "r" }, { a: 60, r: 102, state: N }, { a: 70, r: 104, state: F },
  { a: 81, r: 104, state: F, name: "Diabetes mellitus", side: "b" }, { a: 92, r: 104, state: F, rel: 0.75, score: 75 }, { a: 102, r: 104, state: F, rel: 0.7, score: 70 },
  { a: 112, r: 104, state: F, rel: 0.65, score: 65 }, { a: 122, r: 102, state: F, rel: 0.55, score: 55 }, { a: 133, r: 98, state: E, rel: 0.88, score: 88 },
  { a: 146, r: 94, state: F, rel: 0.7, score: 70, name: "Noninvasive glucose m…", side: "l" },
  { a: -158, r: 126, state: F, rel: 0.9, name: "Secretion", side: "l", from: sulf }, { a: -171, r: 130, state: N, rel: 0.3, name: "Herbicide", side: "l", from: sulf },
  { a: 176, r: 130, state: N, rel: 0.3, name: "Amino acids", side: "l", from: sulf }, { a: 163, r: 126, state: N, rel: 0.3, from: sulf },
  { a: -24, r: 130, state: F, rel: 0.7, score: 70, name: "Pancreatic", side: "b", from: t3c, picked: true }, { a: -7, r: 130, state: N, rel: 0.55, score: 55, name: "Vitamin", side: "r", from: t3c },
  { a: 9, r: 130, state: F, rel: 0.65, score: 65, name: "Cystic fibrosis", side: "r", from: t3c }, { a: 25, r: 126, more: "+3 pages", side: "r", from: t3c },
];
const at = (p: Page) => ({ x: C.x + Math.cos((p.a * Math.PI) / 180) * p.r * ASPECT, y: C.y + Math.sin((p.a * Math.PI) / 180) * p.r });
const size = (p: Page) => radiusOf({ depth: p.depth ?? 1, state: p.state, isAggregate: !!p.more, count: p.more ? +p.more.replace(/\D/g, "") : 0 } as never);
const text = { fontFamily: '"Public Sans", "Noto Sans", sans-serif', fontSize: 19, fill: colorVar.ink2, stroke: colorVar.paper, strokeWidth: 5, paintOrder: "stroke" } as const;

const FADED = 0.16; // drawEdges.ts fades to 0.12; a little more here, for small screens
const picked = pages.find((p) => p.picked)!;
const onPath = (p: Page) => p === picked || p === picked.from;
const SCORE = { fontFamily: "JetBrains Mono", fontSize: 21, fontWeight: 600, fill: RELEVANCE, stroke: colorVar.paper, strokeWidth: 5, paintOrder: "stroke" } as const;

const Mark = ({ p }: { p: Page }) => {
  const { x, y } = at(p), r = size(p) * (onPath(p) ? 1.35 : 1);
  return (
    <g opacity={onPath(p) ? 1 : FADED}>
      {p.rel ? <circle cx={x} cy={y} r={r + 3.5} fill="none" stroke={RELEVANCE} strokeWidth={0.75 + p.rel * 3.25} strokeOpacity={0.35 + p.rel * 0.65} /> : null}
      <circle cx={x} cy={y} r={r} fill={p.more ? colorVar.paper : STAGE_FILL[p.state as never]} stroke={p.more ? colorVar.ink2 : STAGE_STROKE[p.state as never]}
        strokeWidth={p.state === E ? 2 : 1} strokeDasharray={p.more ? "3 2" : undefined} />
      {p.picked ? <circle cx={x} cy={y} r={r + 9} fill="none" stroke={colorVar.ink} strokeWidth="1.5" strokeDasharray="3 2" /> : null}
      {onPath(p) ? <text x={x} y={p.picked ? y - r - 20 : y + r + 24} textAnchor="middle" {...text}>{p.name}</text> : null}
      {p.picked ? <text x={x + r + 15} y={y + 8} {...SCORE}>{p.score}</text> : null}
    </g>
  );
};

const Graph = () => (
  <svg viewBox="60 6 800 292" className="graph">
    {pages.map((p, i) => {
      const s = p.from ? at(p.from) : C, [x0, y0, x1, y1, x2, y2, x3, y3] = edgeCurve(s, at(p), C.x, C.y, ASPECT);
      return <path key={i} d={`M${x0},${y0}C${x1},${y1} ${x2},${y2} ${x3},${y3}`} fill="none" stroke={onPath(p) ? colorVar.ink : colorVar.edge}
        strokeWidth={onPath(p) ? 2.5 : 1} strokeOpacity={onPath(p) ? 1 : 0.28} />;
    })}
    {pages.map((p, i) => <Mark key={i} p={p} />)}
    <circle cx={C.x} cy={C.y} r="15" fill={STAGE_FILL.EXPANDED} />
    <text x={C.x} y={C.y + 40} textAnchor="middle" {...text}>Diabetes</text>
  </svg>
);

// How often each method puts a best next link first; practice run "rank-1" of the French Wikipedia study (2026-12-23),
// 27 pages one step from the topic and 64 pages two or three steps away. LLM = the path wording, without embeddings.
const STUDY = [["1 click from the topic", [11, 26, 76]], ["2 or 3 clicks away", [13, 30, 53]]] as const;
const METHODS = ["Chance", "Embeddings", "LLM"];
const Study = () => (
  <section className="study">
    <div className="scale">
      <small>Study on French Wikipedia</small>
      <p><b>2,792,102</b> articles</p>
      <p><b>76,914,262</b> links</p>
    </div>
    {STUDY.map(([where, shares]) => (
      <div key={where} className="chart">
        <small>{where}</small>
        {shares.map((share, i) => (
          <p key={i}><span>{METHODS[i]}</span><i><u style={{ width: `${share}%`, background: i === 2 ? RELEVANCE : colorVar.ink2 }} /></i><b>{share}%</b></p>
        ))}
      </div>
    ))}
    <small className="note">How often each one puts the best link first. First results: 91 pages, 4 practice topics. Final topics stay unseen until the method is frozen.</small>
  </section>
);

const { points } = copy.crawlviz;
createRoot(document.getElementById("root")!).render(
  <div className="card">
    <nav><u>Graph</u><span>Run</span><span>Blueprints</span><span>Data</span><span>Config</span></nav>
    <Graph />
    <p className="path"><b>Path</b> Diabetes <i>›</i> Type 3c diabetes <i>›</i> Pancreatic <span>The LLM rated this link <strong>70</strong> of 100.</span></p>
    <Study />
    <ul>{points.map((p) => <li key={p}>{p}</li>)}</ul>
  </div>,
);
