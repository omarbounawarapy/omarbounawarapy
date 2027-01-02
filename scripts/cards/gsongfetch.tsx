// Gsongfetch's equalizer: its own EqCurve, presets, icons and button styles.
import { createRoot } from "react-dom/client";
import { EqCurve } from "@gs/components/EqCurve";
import { Icon } from "@gs/components/Icon";
import { PRESETS } from "@gs/soundPresets";
import { iconButton } from "@gs/styles";
import { text } from "./copy";
import "./gsongfetch.css";

const preset = PRESETS.find((p) => p.key === "houma")!;
const chip = (label: string, pressed: boolean) => (
  <button className={`min-h-9 rounded-full px-4 text-sm font-semibold ${pressed ? "bg-lime text-[#0a0a0d]" : "bg-white/10 text-ink"}`}>{label}</button>
);

const { points } = text.gsongfetch;
createRoot(document.getElementById("root")!).render(
  <div className="bg-base text-ink">
    <div className="space-y-4 p-6">
      <div className="grid items-center gap-5 rounded-2xl border border-line bg-panel p-5 sm:grid-cols-[215px_1fr]">
        <div className="space-y-3">
          <span className="font-display text-lg font-extrabold text-lime">Equalizer</span>
          <div className="mt-2 flex items-center rounded-xl border border-line bg-base font-display font-bold">
            <span className={iconButton}><Icon name="prev" /></span>
            <span className="flex-1 whitespace-nowrap text-center text-[15px]">{preset.name}</span>
            <span className={iconButton}><Icon name="next" /></span>
          </div>
          <div className="flex gap-2">{chip("On", true)}{chip("Auto", true)}{chip("8D", false)}</div>
        </div>
        <div className="min-w-0"><EqCurve bands={preset.eq} on set={() => {}} /></div>
      </div>
      <ul className="space-y-3">
        {points.map((p) => (
          <li key={p} className="flex items-center gap-3.5 rounded-xl border border-line bg-panel px-4 py-3 text-[17px] leading-snug">
            <span className="grid size-9 shrink-0 place-items-center rounded-full bg-lime text-[#171e10]"><Icon name="play" size={16} /></span>{p}
          </li>
        ))}
      </ul>
    </div>
  </div>,
);
