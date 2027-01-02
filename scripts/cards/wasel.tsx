// Wasel's sample order 2601 before and after the customer answers, as in docs/assets/score-drop.gif:
// its own badges, chips and sections, with the chat and score markup of app/dashboard/order/page.tsx.
import { createRoot } from "react-dom/client";
import type { ReactNode } from "react";
import { Delta, RiskBadge, Section } from "@wasel/components/wasel/kit";
import { text } from "./copy";
import "./wasel.css";

const Risk = ({ children }: { children: ReactNode }) => (
  <mark className="bg-amber-200 text-amber-950 underline decoration-dotted decoration-2 underline-offset-2 decoration-amber-600 rounded-sm">{children}</mark>
);
const Good = ({ children }: { children: ReactNode }) => <span className="border-b-2 border-emerald-600">{children}</span>;
const Bubble = ({ children, mine }: { children: ReactNode; mine?: boolean }) => (
  <div className={`max-w-[88%] px-3 py-2 rounded-2xl text-gray-900 shadow-sm text-base leading-snug ${mine ? "self-end bg-wa-out rounded-ee-sm" : "self-start bg-white rounded-es-sm"}`}>{children}</div>
);
const Factor = ({ label, points }: { label: string; points: number }) => (
  <li>
    <div className="flex justify-between gap-3 text-[15px] mb-1">
      <span className="text-gray-800">{label}</span>
      <span className={`font-semibold tabular-nums ${points > 0 ? "text-red-700" : "text-emerald-700"}`}>{points > 0 ? "+" : "−"}{Math.abs(points)}</span>
    </div>
    <div className="w-full bg-gray-100 rounded-full h-1.5"><div className={`h-1.5 rounded-full ${points > 0 ? "bg-red-500" : "bg-emerald-500"}`} style={{ width: `${Math.abs(points) * 2.5}%` }} /></div>
  </li>
);

const { points } = text.wasel;
createRoot(document.getElementById("root")!).render(
  <div className="bg-surface p-5 space-y-4 text-brand-ink">
    <div className="grid gap-4 sm:grid-cols-[1.15fr_1fr]">
      <div className="flex flex-col justify-center gap-2 rounded-2xl bg-wa-bg p-4">
        <Bubble>Douar Ouled Ali, <Risk>9rib el jemaa</Risk></Bubble>
        <Bubble>ama <Risk>ghali chwaya</Risk>. <Risk>mouch dima fi dar</Risk></Bubble>
        <Bubble mine>tnajjem tb3athli el 3onwen el kamel: esm el chera3 w numéro el dar?</Bubble>
        <Bubble>ey behi. <Good>Douar Ouled Ali, triq el jemaa, dar 14</Good></Bubble>
      </div>
      <div className="grid gap-4">
        <Section title="First score" actions={<RiskBadge tier="high" score={87} size="lg" />}>
          <ul className="space-y-2"><Factor label="3 warning signs in the chat" points={17} /><Factor label="vague address" points={12} /></ul>
        </Section>
        <Section title="After one question" actions={<span className="flex items-center gap-2"><Delta delta={-71} /><RiskBadge tier="low" score={16} size="lg" /></span>}>
          <ul className="space-y-2"><Factor label="full address given" points={-20} /><Factor label="rural delivery zone" points={11} /></ul>
        </Section>
      </div>
    </div>
    <ol className="grid gap-3 rounded-2xl bg-teal-soft border border-teal/20 p-4 sm:grid-cols-3">
      {points.map((p, i) => (
        <li key={p} className="flex items-start gap-2.5">
          <span className="shrink-0 w-6 h-6 rounded-full bg-brand text-white text-xs font-bold flex items-center justify-center">{i + 1}</span>
          <span className="text-[15px] leading-snug">{p}</span>
        </li>
      ))}
    </ol>
  </div>,
);
