type HeroRibbonProps = {
  title: string;
  dateRange: string;
  segments: string[];
};

export function HeroRibbon({ title, dateRange, segments }: HeroRibbonProps) {
  return (
    <section className="rounded-2xl bg-white shadow-sm border border-slate-200 px-6 py-5 flex flex-col gap-3">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-xs uppercase tracking-wide text-slate-500">
            Recruiting sprint
          </p>
          <h1 className="text-2xl font-semibold text-slate-900">{title}</h1>
        </div>
        <div className="text-right">
          <p className="text-sm text-slate-500">{dateRange}</p>
          <p className="text-sm text-slate-400">Week 1 of 3</p>
        </div>
      </div>
      <div className="flex gap-2 text-sm">
        {segments.map((segment) => (
          <span
            key={segment}
            className="px-3 py-1 rounded-full bg-slate-100 text-slate-700"
          >
            {segment}
          </span>
        ))}
      </div>
    </section>
  );
}
