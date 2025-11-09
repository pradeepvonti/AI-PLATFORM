import { ArrowRight } from "lucide-react";

type TaskCardProps = {
  label: string;
  duration: string;
  title: string;
  description: string;
  cta: string;
};

export function TaskCard({
  label,
  duration,
  title,
  description,
  cta
}: TaskCardProps) {
  return (
    <article className="rounded-2xl bg-white border border-slate-100 shadow-sm p-5 flex flex-col gap-3">
      <div className="text-xs uppercase tracking-wide text-slate-500 flex items-center gap-2">
        <span className="font-semibold">{label}</span>
        <span className="text-slate-400">•</span>
        <span>{duration}</span>
      </div>
      <div className="flex flex-col gap-2">
        <h3 className="text-lg font-semibold text-slate-900">{title}</h3>
        <p className="text-sm text-slate-600 leading-relaxed">{description}</p>
      </div>
      <button className="self-start inline-flex items-center gap-2 text-primary-600 text-sm font-semibold">
        {cta}
        <ArrowRight size={16} />
      </button>
    </article>
  );
}
