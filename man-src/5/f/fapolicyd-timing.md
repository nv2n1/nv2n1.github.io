---
title: "fapolicyd.timing(5)"
name: "fapolicyd-timing"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fapolicyd-timing/"
description: "fapolicyd.timing – fapolicyd manual decision timing report"
---

<p>fapolicyd.timing – fapolicyd manual decision timing report</p> <h2>DESCRIPTION</h2>
<p>The <i>/run/fapolicyd/fapolicyd.timing</i> file contains one manual decision timing run from <b>fapolicyd</b>(8). The daemon writes this file when a privileged manual timing stop request ends an armed timing run. A stop request while timing is not armed writes a short status report instead of timing data. The daemon may also stop collection and write the report when a timing counter would overflow.</p>
<p>Timing collection is disabled by default. Manual timing requests are honored only when the active daemon configuration has <b>timing_collection=manual</b> in <b>fapolicyd.conf</b>(5). The command <b>fapolicyd-cli --timing-start</b> arms a run, and <b>fapolicyd-cli --timing-stop</b> stops the run and prints this report. <b>--timer-start</b> and <b>--timer-stop</b> are accepted aliases.</p>
<p>The daemon stores aggregate counters only. It does not store one timing record per decision. Each decision worker owns local aggregate blocks containing a call count, total time, maximum time, and fixed latency buckets for each stage. The report snapshots and aggregates those blocks.</p> <h2>RUN SUMMARY</h2>
<p>The first lines summarize the run:</p>
<dl> 
<dt><b>Mode</b></dt> 
<dd>Active timing collection mode.</dd> 
<dt><b>Timing run</b></dt> 
<dd>Wall-clock start and stop time.</dd> 
<dt><b>Duration</b></dt> 
<dd>Elapsed wall-clock run time in <b>H:MM:SS</b> format.</dd> 
<dt><b>Workers</b></dt> 
<dd>Number of decision worker timing blocks included in the snapshot.</dd> 
<dt><b>Max queue depth</b></dt> 
<dd>Highest internal event queue depth observed during the timing run. The daemon temporarily resets only the max queue depth counter when timing starts and restores the previous high-water mark after timing stops if the previous value was larger. The <b>Queueing</b> section repeats this value next to queue wait timing.</dd> 
<dt><b>Decisions</b></dt> 
<dd>Number of completed fanotify decisions timed during the run.</dd> 
<dt><b>Throughput</b></dt> 
<dd>Timed decisions per second over the wall-clock run duration. This includes time when fapolicyd was armed but no events were waiting to be decided.</dd> 
<dt><b>Active decision rate</b></dt> 
<dd>Timed decisions per second using the sum of <b>decision:total</b> latency instead of wall-clock duration. With more than one decision worker, this is worker-time, not elapsed wall-clock time.</dd> 
<dt><b>Stop reason</b></dt> 
<dd>Printed only when the run stopped automatically because a timing counter would overflow.</dd>
</dl> <h2>TL;DR</h2>
<p>The <b>TL;DR</b> section appears immediately after the run summary and before <b>Overall decision latency .</b> It surfaces two or three dominant findings drawn from the same data used by the later <b>Derived observations</b> section, such as helper dominance, response formatting cost, or queueing health. The detailed observations remain in their original location later in the report.</p> <h2>OVERALL DECISION LATENCY</h2>
<p>The <b>Overall decision latency</b> section describes end-to-end decision latency from the point a decision worker starts processing a dequeued fanotify event until the decision path returns after response handling.</p>
<p>The section prints average and maximum latency using compact latency units, approximate percentile buckets, and cumulative percentages for useful thresholds such as <b>&lt;=50us ,</b> <b>&lt;=100us ,</b> <b>&lt;=500us ,</b> <b>&lt;=1ms ,</b> and <b>&gt;10ms .</b> Percentiles are bucket approximations, not exact per-decision percentiles. The 95th percentile is a useful tail-latency marker: roughly 95% of observed calls were at or below that bucket, so a high p95 points to a recurring slow path rather than a single worst-case outlier.</p>
<p>When high-end tail buckets are observed, the section also prints a compact <b>tail</b> line for <b>&gt;10ms ,</b> <b>&gt;25ms ,</b> <b>&gt;50ms ,</b> <b>&gt;100ms ,</b> and <b>&gt;250ms .</b> The line includes both count and percentage so long outliers do not disappear inside a single <b>&gt;10ms</b> bucket.</p> <h2>QUEUEING</h2>
<p>The <b>Queueing</b> section describes work waiting before a decision worker starts processing an event. It is based on <b>time_in_queue:total</b> when enqueue timestamps were observed during the timing run.</p>
<dl> 
<dt><b>avg wait</b></dt> 
<dd>Average observed time in the internal userspace event queue.</dd> 
<dt><b>max wait</b></dt> 
<dd>Longest observed wait in the internal userspace event queue.</dd> 
<dt><b>p95 bucket</b></dt> 
<dd>Approximate bucket containing the 95th percentile queue wait.</dd> 
<dt><b>total queued time</b></dt> 
<dd>Sum of observed queue wait time. This is useful for spotting producer/consumer imbalance, but it is not decision CPU time.</dd> 
<dt><b>max queue depth</b></dt> 
<dd>Highest internal event queue depth observed during the timing run.</dd>
</dl>
<p>If no enqueue timestamps were observed, the section prints <b>not observed</b> and still reports max queue depth.</p> <h2>PER-WORKER TIMING SKEW</h2>
<p>When more than one decision worker is active, the <b>Per-worker timing skew</b> section summarizes routing and latency balance by worker. The aggregate latency sections remain authoritative; this section exists to make uneven worker buckets visible.</p>
<dl> 
<dt><b>decisions min/max/spread</b></dt> 
<dd>Smallest and largest number of timed decisions handled by any worker, plus the difference between them.</dd> 
<dt><b>Worker</b></dt> 
<dd>Decision worker index.</dd> 
<dt><b>Decisions</b></dt> 
<dd>Timed decisions handled by that worker.</dd> 
<dt><b>Total</b></dt> 
<dd>Sum of that worker's <b>decision:total</b> latency.</dd> 
<dt><b>Avg</b></dt> 
<dd>Average <b>decision:total</b> latency for that worker.</dd> 
<dt><b>Max</b></dt> 
<dd>Slowest <b>decision:total</b> latency for that worker.</dd> 
<dt><b>Queue p95</b></dt> 
<dd>Approximate 95th percentile queue-wait bucket for that worker.</dd>
</dl> <h2>DECISION PHASE TIMING</h2>
<p>The <b>Decision phase timing</b> section shows the main decision-thread phases when they were observed:</p>
 <pre>event_build:total
evaluation:total
response:total</pre> <dl> 
<dt><b>Phase</b></dt> 
<dd>Displayed phase name.</dd> 
<dt><b>Calls</b></dt> 
<dd>Number of times the phase was measured.</dd> 
<dt><b>Calls/Dec</b></dt> 
<dd>Average phase calls per timed decision.</dd> 
<dt><b>Total</b></dt> 
<dd>Total measured phase time.</dd> 
<dt><b>Avg</b></dt> 
<dd>Average phase call time.</dd> 
<dt><b>Max</b></dt> 
<dd>Slowest observed phase call.</dd> 
<dt><b>p95 bucket</b></dt> 
<dd>Approximate bucket containing the 95th percentile phase call.</dd> 
<dt><b>Notes</b></dt> 
<dd>Short deterministic notes. For example, a response phase dominated by syslog or debug formatting is marked <b>syslog/debug-heavy .</b></dd>
</dl>
<p>These phase rows are the best first view for explaining where decision-thread time is being spent. Helper rows are separate because some lazy helper operations can be requested from more than one phase.</p> <h2>LAZY HELPER ATTRIBUTION</h2>
<p>The report introduces helper attribution with:</p>
 <pre>Lazy helper attribution:
  Helper timings are attributed to the active logical driver:
  evaluation or response.
  Combined totals are evaluation + response.</pre> <p>The driver table and combined helper table follow this note.</p> <h2>LAZY HELPER ATTRIBUTION BY DRIVER</h2>
<p>The <b>Lazy helper attribution by driver</b> section shows helper time split by the logical context that caused it: evaluation or response.</p>
<dl> 
<dt><b>Helper</b></dt> 
<dd>Short helper path.</dd> 
<dt><b>Eval total</b></dt> 
<dd>Total helper time caused while the rule evaluation driver was active.</dd> 
<dt><b>Response total</b></dt> 
<dd>Total helper time caused while response, audit metadata, or syslog/debug formatting was active.</dd> 
<dt><b>Combined</b></dt> 
<dd>Total helper time from all driver contexts.</dd> 
<dt><b>Response %</b></dt> 
<dd>Percentage of combined helper time caused by response-side work. This is useful for deciding whether manual/debug reporting is driving MIME or trust lookup cost.</dd>
</dl> <h2>COMBINED LAZY HELPER ATTRIBUTION</h2>
<p>The <b>Combined lazy helper attribution</b> section groups helper-related stages into stable combined paths. For helpers that are split by driver, the combined row is calculated by adding the phase-specific evaluation and response rows together. These rows answer how often a helper was needed and how expensive that helper was when amortized over all decisions.</p>
<dl> 
<dt><b>Helper path</b></dt> 
<dd>Short combined helper path.</dd> 
<dt><b>Calls</b></dt> 
<dd>Number of helper calls measured.</dd> 
<dt><b>Calls/Dec</b></dt> 
<dd>Average helper calls per timed decision.</dd> 
<dt><b>Total</b></dt> 
<dd>Total measured helper time.</dd> 
<dt><b>Avg/call</b></dt> 
<dd>Average measured helper call time.</dd> 
<dt><b>Amort/Dec</b></dt> 
<dd>Total helper time divided by all timed decisions. This shows how much a lazy or rare helper contributes to a typical decision in the measured workload.</dd> 
<dt><b>Max</b></dt> 
<dd>Slowest observed helper call.</dd> 
<dt><b>p95 bucket</b></dt> 
<dd>Approximate bucket containing the 95th percentile helper call.</dd>
</dl>
<p>The current helper groups are:</p>
 <pre>mime_detection:total
mime_detection:fast_classification
mime_detection:gather_elf
mime_detection:libmagic_fallback
trust_db_lookup:total
trust_db_lookup:read
trust_db_lookup:lock_wait
hash_ima:total
hash_sha:total
proc_detail_lookup</pre> <h2>DERIVED OBSERVATIONS</h2>
<p>The <b>Derived observations</b> section prints short deterministic observations when the required data was present in the run. Examples include:</p>
<ul> <li>Wall-clock throughput compared with active decision rate, which can show that the workload was mostly idle while timing was armed.</li> <li>Queue wait and maximum queue depth compared with <b>q_size</b> when queue timing and configuration data are available.</li> <li>Response formatting share when syslog/debug formatting dominates <b>response:total .</b></li> <li>MIME helper cost and libmagic fallback share.</li> <li>Rare but expensive integrity work from <b>hash_ima</b> or <b>hash_sha ,</b> reported as percent of decisions, average time when called, and amortized decision cost.</li> <li>Trust database lock wait compared with trust database read time.</li>
</ul> <h2>STAGE TAIL SUMMARY</h2>
<p>When hot detailed stage rows have observations above 10ms, the report prints a <b>Stage tail summary</b> after the detailed table. Rows are sorted by <b>&gt;10ms</b> count, limited to the top five rows, and extended with any additional row that has a nonzero <b>&gt;50ms</b> count. Near-identical parent/child tail rows may be suppressed to keep the section focused.</p>
 <pre>stage:name: &gt;10ms count/percent, &gt;25ms count/percent, &gt;50ms count/percent</pre> <p>The detailed table remains the canonical total-time ranking; the tail summary only adds high-end resolution for rows that crossed one of the tail thresholds. Thresholds with zero observations are omitted.</p> <h2>DETAILED STAGE TABLE</h2>
<p>The <b>Detailed stage timing</b> table is sorted by total measured time by default. It answers which measured operations consumed the most total time during the run. This is the detailed view and is intentionally kept below the summary and helper attribution sections.</p>
<p>The <b>decision:total</b> row is included when observed and participates in the same total-time sort as the other rows.</p>
<dl> 
<dt><b>Stage</b></dt> 
<dd>Measured operation name. The current stage set is listed in <b>DECISION FLOW</b>.</dd> 
<dt><b>Calls</b></dt> 
<dd>Number of times the operation was measured.</dd> 
<dt><b>Calls/Dec</b></dt> 
<dd>Average measured calls per timed decision.</dd> 
<dt><b>Total</b></dt> 
<dd>Total measured time for the stage.</dd> 
<dt><b>Avg</b></dt> 
<dd>Average measured call time for the stage.</dd> 
<dt><b>Max</b></dt> 
<dd>Slowest observed call for the stage.</dd> 
<dt><b>p95 bucket</b></dt> 
<dd>Approximate bucket containing the 95th percentile call for the stage.</dd>
</dl>
<p>Stages with zero calls are hidden from the table and listed under <b>Not observed .</b> If a stage is not observed, no measured call to that operation occurred during the timing window. For example, an absent <b>evaluation:trust_db_lookup:total</b> and <b>response:trust_db_lookup:total</b> line means no measured trust database lookup occurred from those drivers in that run.</p> <h2>DECISION FLOW</h2>
<p>Stage names use a colon-separated hierarchy:</p>
 <pre>phase:operation:child</pre> <p>Rows ending in <b>:total</b> are parent scopes. Child operation timings are useful contributors, but they can be nested, lazy, or shared by more than one code path, so child rows are not expected to add up to the parent total.</p>
<p>The main decision-thread view is:</p>
 <pre>decision:total
time_in_queue:total
event_build:total
event_build:cache_flush
event_build:proc_fingerprint
event_build:fd_stat
evaluation:lock_wait
evaluation:total
evaluation:mime_detection:total
evaluation:mime_detection:fast_classification
evaluation:mime_detection:gather_elf
evaluation:mime_detection:libmagic_fallback
evaluation:fd_path_resolution
evaluation:proc_detail_lookup
evaluation:hash_ima:total
evaluation:hash_sha:total
evaluation:trust_db_lookup:total
evaluation:trust_db_lookup:lock_wait
evaluation:trust_db_lookup:read
response:total
response:syslog_debug_format:total
response:mime_detection:total
response:mime_detection:fast_classification
response:mime_detection:gather_elf
response:mime_detection:libmagic_fallback
response:trust_db_lookup:total
response:trust_db_lookup:lock_wait
response:trust_db_lookup:read
response:audit_metadata:total
response:fanotify_write</pre> <p>Lazy helper operations are attributed to the active logical driver when the helper is called. Rule evaluation uses <b>evaluation: ,</b> response logging and audit response work use <b>response: .</b> Helper timing outside those logical drivers is treated as an instrumentation bug and is not reported as a separate phase.</p> <h2>STAGES</h2>
<dl> 
<dt><b>decision:total</b></dt> 
<dd>Decision worker latency after a fanotify event has been dequeued, including event build, policy evaluation, optional logging or audit preparation, and response handling. Queue wait time is reported separately.</dd> 
<dt><b>time_in_queue:total</b></dt> 
<dd>Time a fanotify event spent in the internal userspace queue between enqueue by the fanotify reader thread and dequeue by a decision worker. Events already in the queue when timing is armed do not have an enqueue timestamp and are not included in this stage.</dd> 
<dt><b>event_build:total</b></dt> 
<dd>Construction of the internal event from fanotify metadata. This includes subject and object cache lookups, initial subject and object fingerprints, and some pattern-state work.</dd> 
<dt><b>event_build:cache_flush</b></dt> 
<dd>Object cache flush performed on the decision path when the global flush flag is set.</dd> 
<dt><b>event_build:proc_fingerprint</b></dt> 
<dd>Initial <i>/proc/&lt;pid&gt;</i> stat used to identify the subject process and detect stale subject cache entries.</dd> 
<dt><b>event_build:fd_stat</b></dt> 
<dd>Stat of the fanotify file descriptor used to fingerprint the object.</dd> 
<dt><b>evaluation:lock_wait</b></dt> 
<dd>Time spent waiting for the rule lock before policy evaluation.</dd> 
<dt><b>evaluation:total</b></dt> 
<dd>Rule list evaluation loop. Lazy subject, object, trust, hash, or type lookups caused by rule fields can appear as child operation timings and also contribute to this total.</dd> 
<dt><b>evaluation:proc_detail_lookup</b></dt> 
<dd>On-demand subject procfs detail lookups, including <i>/proc/&lt;pid&gt;/status ,</i> <i>/proc/&lt;pid&gt;/exe ,</i> subject executable type, session id, and auid lookups. These can be driven lazily by rules, syslog/debug formatting, or audit metadata.</dd> 
<dt><b>evaluation:fd_path_resolution</b></dt> 
<dd>Path resolution for the object file descriptor.</dd>
</dl>
<p>For MIME and trust DB helper rows below, <b>*</b> means the driver prefix <b>evaluation ,</b> <b>response .</b></p>
<dl> 
<dt><b>*:mime_detection:total</b></dt> 
<dd>Object type and ELF/script detection.</dd> 
<dt><b>*:mime_detection:fast_classification</b></dt> 
<dd>In-house classification before libmagic fallback. This includes empty-file, ELF/script, shebang, common magic number, common text format, and device checks.</dd> 
<dt><b>*:mime_detection:gather_elf</b></dt> 
<dd>ELF/script header scan performed by <b>gather_elf</b>().</dd> 
<dt><b>*:mime_detection:libmagic_fallback</b></dt> 
<dd>Full libmagic fallback used when the faster type checks cannot classify the object.</dd> 
<dt><b>evaluation:hash_ima:total</b></dt> 
<dd>IMA digest collection from the <i>security.ima</i> xattr through <b>get_ima_hash</b>().</dd> 
<dt><b>evaluation:hash_sha:total</b></dt> 
<dd>SHA-style file digest collection through <b>get_hash_from_fd2</b>().</dd> 
<dt><b>*:trust_db_lookup:total</b></dt> 
<dd>Total trust database lookup through <b>check_trust_database</b>(). This includes update-thread lock wait, per-lookup LMDB read setup, the primary LMDB lookup, optional hash work requested by trust lookup, and the top-level <i>/usr</i> symlink retry path.</dd> 
<dt><b>*:trust_db_lookup:lock_wait</b></dt> 
<dd>Time spent waiting for the trust database update-thread lock before LMDB read setup. This is a future multi-decision-thread contention signal.</dd> 
<dt><b>*:trust_db_lookup:read</b></dt> 
<dd>LMDB read setup and trust database read work after the update-thread lock is held. This currently includes per-lookup LMDB read transaction and cursor setup, the primary lookup, optional hash work requested by trust lookup, the top-level <i>/usr</i> symlink retry path, and read cleanup.</dd> 
<dt><b>response:total</b></dt> 
<dd>Work after the rule loop has completed. This includes syslog/debug formatting, rule/source bookkeeping, decision metric updates, response selection, audit metadata preparation, fanotify response writes, and descriptor close work.</dd> 
<dt><b>response:syslog_debug_format:total</b></dt> 
<dd>Formatting of syslog or debug output after a decision. Lazy field lookups needed only for logging may appear as nested stage timings.</dd> 
<dt><b>response:audit_metadata:total</b></dt> 
<dd>Preparation of fanotify audit response metadata before the response write. When audit metadata needs object trust, trust lookup time can be nested here.</dd> 
<dt><b>response:fanotify_write</b></dt> 
<dd>The actual <b><a href="/docs/linux/man/2-write/">write</a></b>(2) of the fanotify response to the kernel.</dd>
</dl> <h2>NOTES</h2>
<p>The notes footer reports the largest queued-time contributor when queue wait was observed, the largest helper contributor, the largest decision phase contributor, and the slowest observed row by maximum time.</p>
<p>For cache hit, miss, collision, eviction, subject deferral, and early subject eviction counters, see <b>fapolicyd.metrics</b>(5).</p>
<p>If adding a timing count, total, or bucket counter would overflow, fapolicyd disarms timing, records an overflow stop reason, and writes the timing report instead of allowing counters to wrap and skew the data.</p> <h2>FILES</h2>
<dl> 
<dt><i>/run/fapolicyd/fapolicyd.timing</i></dt> 
<dd>Manual decision timing report.</dd> 
<dt><i>/run/fapolicyd/fapolicyd.state</i></dt> 
<dd>Runtime state report containing timing control state.</dd> 
<dt><i>/run/fapolicyd/fapolicyd.metrics</i></dt> 
<dd>Runtime metrics report containing cache counters.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>fapolicyd</b>(8), <b>fapolicyd-cli</b>(8), <b>fapolicyd.conf</b>(5), <b>fapolicyd.state</b>(5), <b>fapolicyd.metrics</b>(5), and <b>fapolicyd.trust</b>(5).</p>
