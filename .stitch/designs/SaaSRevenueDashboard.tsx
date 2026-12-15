import React, { useMemo, useState } from 'react';

export interface SaaSRevenueDashboardProps {
  readonly workspaceName?: string;
  readonly userName?: string;
  readonly userRole?: string;
  readonly onExportReport?: () => void;
}

type DateRange = '7D' | '30D' | 'Q4' | 'YTD';
type ChartPeriod = 'Monthly' | 'Quarterly';
type InvoiceFilter = 'All' | 'Paid' | 'Past Due' | 'Upgraded';
type InvoiceStatus = 'Paid' | 'Past Due' | 'Trialing';

interface KpiMetric {
  readonly id: string;
  readonly label: string;
  readonly value: string;
  readonly delta: string;
  readonly subtext: string;
  readonly positive: boolean;
}

interface PlanTier {
  readonly name: string;
  readonly subscribers: number;
  readonly revenue: string;
  readonly share: number;
  readonly barColor: string;
}

interface InvoiceEvent {
  readonly id: string;
  readonly initials: string;
  readonly company: string;
  readonly email: string;
  readonly tier: 'Enterprise' | 'Growth' | 'Starter';
  readonly cycle: 'Annual' | 'Monthly';
  readonly amount: string;
  readonly status: InvoiceStatus;
  readonly date: string;
  readonly upgraded?: boolean;
}

const KPI_METRICS: readonly KpiMetric[] = [
  {
    id: 'mrr',
    label: 'Monthly Recurring Revenue',
    value: '$142,850',
    delta: '+14.2%',
    subtext: 'vs. $125,088 last month',
    positive: true,
  },
  {
    id: 'arr',
    label: 'Annual Recurring Revenue',
    value: '$1,714,200',
    delta: '+18.6%',
    subtext: 'Run-rate annualized',
    positive: true,
  },
  {
    id: 'nrr',
    label: 'Net Revenue Retention',
    value: '114.8%',
    delta: '+2.4%',
    subtext: 'Net expansion cohort',
    positive: true,
  },
  {
    id: 'churn',
    label: 'Monthly Churn Rate',
    value: '1.84%',
    delta: '-0.35%',
    subtext: 'Improvement vs. prior 30d',
    positive: true,
  },
];

const PLAN_TIERS: readonly PlanTier[] = [
  { name: 'Enterprise', subscribers: 142, revenue: '$82,400', share: 58, barColor: 'bg-[#4f5d8c]' },
  { name: 'Growth', subscribers: 486, revenue: '$44,250', share: 31, barColor: 'bg-[#6d567f]' },
  { name: 'Starter', subscribers: 620, revenue: '$16,200', share: 11, barColor: 'bg-[#b3c2f7]' },
];

const MONTHLY_SERIES = [
  { label: 'Nov', newBiz: 46, expansion: 14, contraction: 6, churn: 8 },
  { label: 'Dec', newBiz: 50, expansion: 15, contraction: 5, churn: 7 },
  { label: 'Jan', newBiz: 52, expansion: 16, contraction: 6, churn: 6 },
  { label: 'Feb', newBiz: 49, expansion: 17, contraction: 5, churn: 7 },
  { label: 'Mar', newBiz: 55, expansion: 18, contraction: 5, churn: 6 },
  { label: 'Apr', newBiz: 58, expansion: 20, contraction: 4, churn: 5 },
  { label: 'May', newBiz: 56, expansion: 21, contraction: 5, churn: 6 },
  { label: 'Jun', newBiz: 61, expansion: 22, contraction: 4, churn: 5 },
  { label: 'Jul', newBiz: 64, expansion: 24, contraction: 4, churn: 5 },
  { label: 'Aug', newBiz: 66, expansion: 25, contraction: 4, churn: 4 },
  { label: 'Sep', newBiz: 69, expansion: 26, contraction: 3, churn: 4 },
  { label: 'Oct', newBiz: 72, expansion: 28, contraction: 3, churn: 4 },
] as const;

const INVOICE_EVENTS: readonly InvoiceEvent[] = [
  {
    id: 'inv-1',
    initials: 'VS',
    company: 'Vanguard Systems',
    email: 'billing@vanguardsys.io',
    tier: 'Enterprise',
    cycle: 'Annual',
    amount: '$14,400.00',
    status: 'Paid',
    date: 'Oct 24, 2024',
    upgraded: true,
  },
  {
    id: 'inv-2',
    initials: 'NL',
    company: 'Northstar Logistics',
    email: 'ap@northstar.co',
    tier: 'Growth',
    cycle: 'Monthly',
    amount: '$1,250.00',
    status: 'Paid',
    date: 'Oct 24, 2024',
  },
  {
    id: 'inv-3',
    initials: 'KL',
    company: 'Kinetix Labs',
    email: 'finance@kinetixlabs.ai',
    tier: 'Growth',
    cycle: 'Monthly',
    amount: '$890.00',
    status: 'Past Due',
    date: 'Oct 23, 2024',
  },
  {
    id: 'inv-4',
    initials: 'AH',
    company: 'Aether Health',
    email: 'ops@aetherhealth.com',
    tier: 'Enterprise',
    cycle: 'Annual',
    amount: '$18,000.00',
    status: 'Trialing',
    date: 'Oct 22, 2024',
    upgraded: true,
  },
  {
    id: 'inv-5',
    initials: 'SM',
    company: 'Solstice Media',
    email: 'accounts@solsticemedia.tv',
    tier: 'Starter',
    cycle: 'Monthly',
    amount: '$290.00',
    status: 'Paid',
    date: 'Oct 21, 2024',
  },
];

const NAV_ITEMS = [
  { label: 'Overview', active: true },
  { label: 'Subscriptions', active: false },
  { label: 'Revenue & MRR', active: false },
  { label: 'Invoices', active: false },
  { label: 'Customers', active: false },
  { label: 'Churn Analytics', active: false },
  { label: 'Settings', active: false },
] as const;

export const SaaSRevenueDashboard: React.FC<SaaSRevenueDashboardProps> = ({
  workspaceName = 'Acme Corp Workspace',
  userName = 'Alex Morgan',
  userRole = 'VP of Finance',
  onExportReport,
}) => {
  const [dateRange, setDateRange] = useState<DateRange>('30D');
  const [chartPeriod, setChartPeriod] = useState<ChartPeriod>('Monthly');
  const [invoiceFilter, setInvoiceFilter] = useState<InvoiceFilter>('All');
  const [searchQuery, setSearchQuery] = useState('');

  const filteredInvoices = useMemo(() => {
    const q = searchQuery.trim().toLowerCase();
    return INVOICE_EVENTS.filter((item) => {
      const matchesFilter =
        invoiceFilter === 'All' ||
        (invoiceFilter === 'Upgraded' ? Boolean(item.upgraded) : item.status === invoiceFilter);
      const matchesSearch =
        !q ||
        item.company.toLowerCase().includes(q) ||
        item.email.toLowerCase().includes(q) ||
        item.tier.toLowerCase().includes(q);
      return matchesFilter && matchesSearch;
    });
  }, [invoiceFilter, searchQuery]);

  const series = useMemo(
    () =>
      chartPeriod === 'Monthly'
        ? MONTHLY_SERIES
        : [
            { label: 'Q1', newBiz: 52, expansion: 16, contraction: 5, churn: 6 },
            { label: 'Q2', newBiz: 58, expansion: 21, contraction: 4, churn: 5 },
            { label: 'Q3', newBiz: 66, expansion: 25, contraction: 4, churn: 4 },
            { label: 'Q4', newBiz: 72, expansion: 28, contraction: 3, churn: 4 },
          ],
    [chartPeriod]
  );

  return (
    <div className="min-h-screen bg-[#faf8fe] text-[#30323b] flex font-sans antialiased">
      {/* Sidebar */}
      <aside className="w-64 shrink-0 bg-[#f4f3fa] border-r border-[#e1e2ed] flex flex-col justify-between px-4 py-6">
        <div className="space-y-6">
          <div className="px-2 flex items-center gap-3">
            <div className="w-9 h-9 rounded-lg bg-[#4f5d8c] text-[#faf8ff] flex items-center justify-center font-bold shadow-sm">
              R
            </div>
            <div>
              <div className="font-bold text-base tracking-tight text-[#30323b]">RevPulse</div>
              <div className="text-xs text-[#5d5f68]">{workspaceName}</div>
            </div>
          </div>

          <nav className="space-y-1" aria-label="Main navigation">
            {NAV_ITEMS.map((item) => (
              <button
                key={item.label}
                type="button"
                className={`w-full text-left px-3 py-2.5 rounded-lg text-sm font-medium transition-colors ${
                  item.active
                    ? 'bg-[#dde1f9] text-[#2d3c68] font-semibold'
                    : 'text-[#5d5f68] hover:bg-[#eeedf6] hover:text-[#30323b]'
                }`}
              >
                {item.label}
              </button>
            ))}
          </nav>
        </div>

        <div className="p-3 rounded-xl bg-white border border-[#e1e2ed] flex items-center gap-3">
          <div className="w-9 h-9 rounded-full bg-[#dde1f9] text-[#2d3c68] flex items-center justify-center text-xs font-bold">
            AM
          </div>
          <div className="min-w-0">
            <div className="text-sm font-semibold truncate">{userName}</div>
            <div className="text-xs text-[#5d5f68] truncate">{userRole}</div>
          </div>
        </div>
      </aside>

      {/* Main Workspace */}
      <main className="flex-1 min-w-0 px-8 py-6 space-y-6">
        {/* Top Header */}
        <header className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <h1 className="text-2xl font-bold tracking-tight text-[#30323b]">Revenue Overview</h1>
            <p className="text-sm text-[#5d5f68]">
              Real-time recurring revenue, retention, and subscription health
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-3">
            <div className="inline-flex rounded-lg bg-[#eeedf6] p-1 border border-[#e1e2ed]">
              {(['7D', '30D', 'Q4', 'YTD'] as const).map((range) => (
                <button
                  key={range}
                  type="button"
                  onClick={() => setDateRange(range)}
                  className={`px-3 py-1 rounded-md text-xs font-semibold transition-colors ${
                    dateRange === range
                      ? 'bg-white text-[#2d3c68] shadow-xs'
                      : 'text-[#5d5f68] hover:text-[#30323b]'
                  }`}
                >
                  {range}
                </button>
              ))}
            </div>

            <input
              type="search"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Search customers, invoices..."
              className="px-3 py-1.5 text-sm bg-white border border-[#e1e2ed] rounded-lg focus:outline-none focus:ring-2 focus:ring-[#4f5d8c]/30"
            />

            <button
              type="button"
              onClick={onExportReport}
              className="px-4 py-1.5 rounded-lg bg-[#4f5d8c] text-[#faf8ff] text-sm font-semibold hover:bg-[#43517f] transition-colors"
            >
              Export Report
            </button>
          </div>
        </header>

        {/* KPI Row */}
        <section className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4" aria-label="Key revenue metrics">
          {KPI_METRICS.map((kpi) => (
            <div
              key={kpi.id}
              className="bg-white border border-[#e1e2ed] rounded-xl p-5 shadow-2xs space-y-2"
            >
              <div className="text-xs font-medium text-[#5d5f68]">{kpi.label}</div>
              <div className="flex items-baseline gap-2.5">
                <span className="text-2xl font-bold tabular-nums tracking-tight">{kpi.value}</span>
                <span className="px-2 py-0.5 rounded-full text-xs font-semibold bg-[#dde1f9] text-[#2d3c68]">
                  {kpi.delta}
                </span>
              </div>
              <div className="text-xs text-[#5d5f68]">{kpi.subtext}</div>
            </div>
          ))}
        </section>

        {/* Primary Analytics */}
        <section className="grid grid-cols-1 lg:grid-cols-12 gap-5">
          <div className="lg:col-span-8 bg-white border border-[#e1e2ed] rounded-xl p-6 space-y-5">
            <div className="flex items-center justify-between gap-4">
              <div>
                <h2 className="text-base font-bold">MRR Growth &amp; Net New Revenue</h2>
                <p className="text-xs text-[#5d5f68]">
                  Breakdown of New Business, Expansion, Contraction, and Churned MRR
                </p>
              </div>
              <div className="inline-flex rounded-lg bg-[#eeedf6] p-1 border border-[#e1e2ed]">
                {(['Monthly', 'Quarterly'] as const).map((period) => (
                  <button
                    key={period}
                    type="button"
                    onClick={() => setChartPeriod(period)}
                    className={`px-3 py-1 rounded-md text-xs font-semibold ${
                      chartPeriod === period ? 'bg-white text-[#2d3c68] shadow-xs' : 'text-[#5d5f68]'
                    }`}
                  >
                    {period}
                  </button>
                ))}
              </div>
            </div>

            <div className="h-56 flex items-end gap-3 pt-4 border-b border-[#e1e2ed] pb-2">
              {series.map((bar) => (
                <div key={bar.label} className="flex-1 flex flex-col items-center gap-2 h-full justify-end">
                  <div className="w-full max-w-[34px] flex flex-col-reverse gap-0.5">
                    <div className="bg-[#4f5d8c] rounded-b-sm" style={{ height: `${bar.newBiz * 1.4}px` }} />
                    <div className="bg-[#6d567f]" style={{ height: `${bar.expansion * 1.4}px` }} />
                    <div className="bg-[#cfd3eb]" style={{ height: `${bar.contraction * 1.4}px` }} />
                    <div className="bg-[#fa746f] rounded-t-sm" style={{ height: `${bar.churn * 1.4}px` }} />
                  </div>
                  <span className="text-[11px] text-[#5d5f68]">{bar.label}</span>
                </div>
              ))}
            </div>
          </div>

          <div className="lg:col-span-4 bg-white border border-[#e1e2ed] rounded-xl p-6 space-y-5">
            <div>
              <h2 className="text-base font-bold">Revenue by Subscription Tier</h2>
              <p className="text-xs text-[#5d5f68]">Active MRR distribution across plans</p>
            </div>

            <div className="flex items-center justify-center py-2">
              <div className="w-36 h-36 rounded-full border-[14px] border-[#4f5d8c] flex flex-col items-center justify-center text-center">
                <span className="text-[11px] text-[#5d5f68]">Total MRR</span>
                <span className="text-lg font-bold tabular-nums">$142.8k</span>
                <span className="text-[11px] text-[#4f5d8c]">1,248 active</span>
              </div>
            </div>

            <div className="space-y-3">
              {PLAN_TIERS.map((tier) => (
                <div key={tier.name} className="space-y-1">
                  <div className="flex items-center justify-between text-xs">
                    <span className="font-semibold">
                      {tier.name} <span className="text-[#5d5f68] font-normal">({tier.subscribers})</span>
                    </span>
                    <span className="tabular-nums font-medium">
                      {tier.revenue} · {tier.share}%
                    </span>
                  </div>
                  <div className="h-1.5 rounded-full bg-[#eeedf6] overflow-hidden">
                    <div className={`h-full rounded-full ${tier.barColor}`} style={{ width: `${tier.share}%` }} />
                  </div>
                </div>
              ))}
            </div>
          </div>
        </section>

        {/* Recent Invoices Table */}
        <section className="bg-white border border-[#e1e2ed] rounded-xl p-6 space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div>
              <h2 className="text-base font-bold">Recent Invoices &amp; Subscription Events</h2>
              <p className="text-xs text-[#5d5f68]">Live billing events, plan upgrades, and payment statuses</p>
            </div>

            <div className="inline-flex rounded-lg bg-[#eeedf6] p-1 border border-[#e1e2ed]">
              {(['All', 'Paid', 'Past Due', 'Upgraded'] as const).map((tab) => (
                <button
                  key={tab}
                  type="button"
                  onClick={() => setInvoiceFilter(tab)}
                  className={`px-3 py-1 rounded-md text-xs font-semibold ${
                    invoiceFilter === tab ? 'bg-white text-[#2d3c68] shadow-xs' : 'text-[#5d5f68]'
                  }`}
                >
                  {tab}
                </button>
              ))}
            </div>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-left border-collapse">
              <thead>
                <tr className="border-b border-[#e1e2ed] text-[11px] uppercase tracking-wider text-[#5d5f68]">
                  <th className="py-3 pr-4">Customer &amp; Organization</th>
                  <th className="py-3 px-4">Plan Tier</th>
                  <th className="py-3 px-4">Billing Cycle</th>
                  <th className="py-3 px-4">Amount</th>
                  <th className="py-3 px-4">Status</th>
                  <th className="py-3 pl-4">Date</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[#eeedf6] text-sm">
                {filteredInvoices.map((inv) => (
                  <tr key={inv.id} className="hover:bg-[#faf8fe]">
                    <td className="py-3.5 pr-4 flex items-center gap-3">
                      <span className="w-8 h-8 rounded-lg bg-[#dde1f9] text-[#2d3c68] flex items-center justify-center text-xs font-bold">
                        {inv.initials}
                      </span>
                      <div>
                        <div className="font-semibold text-[#30323b]">{inv.company}</div>
                        <div className="text-xs text-[#5d5f68]">{inv.email}</div>
                      </div>
                    </td>
                    <td className="py-3.5 px-4">
                      <span className="px-2.5 py-0.5 rounded-md text-xs font-medium bg-[#eeedf6] text-[#2d3c68]">
                        {inv.tier}
                      </span>
                    </td>
                    <td className="py-3.5 px-4 text-[#5d5f68]">{inv.cycle}</td>
                    <td className="py-3.5 px-4 font-semibold tabular-nums">{inv.amount}</td>
                    <td className="py-3.5 px-4">
                      <span
                        className={`px-2.5 py-0.5 rounded-full text-xs font-semibold ${
                          inv.status === 'Paid'
                            ? 'bg-[#dde1f9] text-[#2d3c68]'
                            : inv.status === 'Past Due'
                              ? 'bg-[#fa746f]/20 text-[#6e0a12]'
                              : 'bg-[#e6cafa]/50 text-[#564067]'
                        }`}
                      >
                        {inv.status}
                      </span>
                    </td>
                    <td className="py-3.5 pl-4 text-[#5d5f68]">{inv.date}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      </main>
    </div>
  );
};

export default SaaSRevenueDashboard;
