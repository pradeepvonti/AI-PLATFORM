import { HeroRibbon } from "@/components/hero-ribbon";
import { TaskCard } from "@/components/task-card";

const tasks = [
  {
    label: "AI intake",
    duration: "10 mins",
    title: "Clarify this requirement",
    description:
      "Validate the mandate with the intake agent, confirm stack priorities and compliance constraints before sourcing kicks off.",
    cta: "Review brief"
  },
  {
    label: "Launch sourcing",
    duration: "5 mins",
    title: "Start Agentic search",
    description:
      "Trigger the sourcing workflow to query ATS, public profiles, and referrals. Results will populate your shortlist stream.",
    cta: "Start search"
  }
];

export default function Page() {
  return (
    <main className="min-h-screen bg-slate-100">
      <div className="mx-auto max-w-6xl py-10 px-6 flex flex-col gap-8">
        <HeroRibbon
          title="Backend Hiring Sprint | Atlas Commerce"
          dateRange="Nov 4–20, 2025"
          segments={["Pre-work", "Pipeline", "Interviews", "Offers"]}
        />
        <div className="grid grid-cols-12 gap-6">
          <aside className="col-span-3 flex flex-col gap-4">
            <section className="bg-white rounded-2xl border border-slate-100 p-4 h-48">
              <p className="text-sm font-semibold text-slate-900">
                Hiring Team
              </p>
              <p className="text-xs text-slate-500 mt-2">
                Connect with AEs, sourcers, and AI agents supporting this
                search.
              </p>
            </section>
            <section className="bg-white rounded-2xl border border-slate-100 p-4 h-48">
              <p className="text-sm font-semibold text-slate-900">
                Participants
              </p>
              <p className="text-xs text-slate-500 mt-2">
                See who is online and jump into collaborative reviews.
              </p>
            </section>
            <section className="bg-white rounded-2xl border border-slate-100 p-4 h-48">
              <p className="text-sm font-semibold text-slate-900">
                Your Documents
              </p>
              <p className="text-xs text-slate-500 mt-2">
                Requirement brief, NDA, scorecard templates.
              </p>
            </section>
          </aside>
          <section className="col-span-6 flex flex-col gap-4">
            {tasks.map((task) => (
              <TaskCard key={task.title} {...task} />
            ))}
          </section>
          <aside className="col-span-3 flex flex-col gap-4">
            <section className="bg-white rounded-2xl border border-slate-100 p-4">
              <p className="text-sm font-semibold text-slate-900">
                Agent feed
              </p>
              <div className="mt-3 text-sm text-slate-600">
                Latest market pulse and auto-updates from screening agents will
                appear here.
              </div>
            </section>
            <section className="bg-white rounded-2xl border border-slate-100 p-4">
              <p className="text-sm font-semibold text-slate-900">
                Share something…
              </p>
              <div className="mt-3 text-sm text-slate-500">
                Use this area to drop quick updates, videos, or instructions to
                the agents.
              </div>
            </section>
          </aside>
        </div>
      </div>
    </main>
  );
}
