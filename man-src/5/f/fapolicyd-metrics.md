---
title: "fapolicyd.metrics(5)"
name: "fapolicyd-metrics"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fapolicyd-metrics/"
description: "fapolicyd.metrics – fapolicyd runtime metrics report file"
---

<p>fapolicyd.metrics – fapolicyd runtime metrics report file</p> <h2>DESCRIPTION</h2>
<p>The <i>/run/fapolicyd/fapolicyd.metrics</i> file contains the most recent daemon metrics report requested through <b>fapolicyd-cli --check-metrics</b>, <b>fapolicyd-cli --reset-metrics</b>, or periodic interval reporting.</p>
<p>The metrics report answers where runtime hot paths and cache effects are. The state report, written to <i>/run/fapolicyd/fapolicyd.state</i>, answers whether the daemon is healthy and configured as expected. Each field is printed as a <i>name: value</i> line. Section headers end in a colon. Worker-specific drill-down fields are indented by two spaces under the related aggregate section.</p> <h2>HEADER</h2>
<dl> 
<dt><b>Last metrics reset</b></dt> 
<dd>The wall-clock time of the last successful metrics reset, or <b>never</b> when metrics have not been reset since daemon start. Reset reports show the counter window that is about to be reset; later metrics reports show the new reset time.</dd> 
<dt><b>Config generation</b></dt> 
<dd>The active decision configuration generation at report time. The counters may span earlier generations when configuration was reloaded after the last metrics reset.</dd> 
<dt><b>Ruleset generation</b></dt> 
<dd>The active ruleset generation that the counters and rule hit table apply to.</dd> 
<dt><b>Trust database generation</b></dt> 
<dd>The active trust database generation used by new decision reads at report time. This is a daemon-runtime generation that starts at 1 during startup. The counters may span earlier trust database generations when reloads occurred after the last metrics reset.</dd> 
<dt><b>LMDB environment generation</b></dt> 
<dd>The active physical LMDB environment generation at report time. This increments only when fapolicyd closes the live environment and publishes a validated replacement environment for compaction or high-water reset. It complements the trust database generation: trust generations publish logical content inside an environment, while LMDB environment generations identify the storage file currently backing those logical generations.</dd> 
<dt><b>Trust database entries</b></dt> 
<dd>The number of records in the active trust database generation at report time.</dd>
</dl> <h2>Decision outcomes</h2>
<dl> 
<dt><b>Allowed accesses</b></dt> 
<dd>The number of policy decisions that allowed access.</dd> 
<dt><b>Denied accesses</b></dt> 
<dd>The number of policy decisions that denied access.</dd> 
<dt><b>Allowed by rule</b></dt> 
<dd>The number of allow decisions produced by a matching rule.</dd> 
<dt><b>Allowed by fallthrough</b></dt> 
<dd>The number of allow decisions produced when no rule had an opinion and the daemon used the default allow behavior. Detailed fallthrough dimensions are printed when this value is non-zero.</dd>
</dl> <h2>Inter-thread queue &amp; defer activity</h2>
<dl> 
<dt><b>Inter-thread current queue depth</b></dt> 
<dd>The number of fanotify permission events currently waiting in internal worker queues.</dd> 
<dt><b>Inter-thread max queue depth</b></dt> 
<dd>The highest per-worker internal event queue depth observed since the last metrics reset.</dd> 
<dt><b>Inter-thread queue full count</b></dt> 
<dd>The number of failed enqueue attempts across all worker queues since the last metrics reset.</dd> 
<dt><b>Inter-thread oldest queued age</b></dt> 
<dd>The oldest currently queued event age across all worker queues.</dd> 
<dt><b>Decision worker N current queue depth</b></dt> 
<dd>The number of fanotify permission events currently waiting in that worker's queue.</dd> 
<dt><b>Decision worker N max queue depth</b></dt> 
<dd>The highest queue depth observed for that worker since the last metrics reset.</dd> 
<dt><b>Decision worker N queue full count</b></dt> 
<dd>The number of failed enqueue attempts for that worker since the last metrics reset.</dd> 
<dt><b>Decision worker N oldest queued age</b></dt> 
<dd>The age of the oldest event currently waiting in that worker's queue. The value is formatted with a human-readable unit such as <b>ms</b> or <b>s</b>.</dd> 
<dt><b>Subject deferred events</b></dt> 
<dd>The cumulative number of fanotify permission events deferred since the last metrics reset because another process was still building subject pattern state in the same cache slot.</dd> 
<dt><b>Subject defer max depth</b></dt> 
<dd>The highest number of concurrently deferred subject events observed since the last metrics reset.</dd> 
<dt><b>Subject defer fallbacks</b></dt> 
<dd>The cumulative number of defer-array-full fallbacks since the last metrics reset. This field also appears in the state report because non-zero values are health indicators.</dd> 
<dt><b>Decision worker N Subject deferred events</b></dt> 
<dd>The number of subject-slot deferrals owned by one decision worker since the last metrics reset.</dd> 
<dt><b>Decision worker N Subject defer max depth</b></dt> 
<dd>The highest number of concurrently deferred subject events observed in one decision worker since the last metrics reset.</dd> 
<dt><b>Decision worker N Subject defer fallbacks</b></dt> 
<dd>The number of defer-array-full fallbacks in one decision worker since the last metrics reset.</dd> 
<dt><b>Decision worker N Subject defer current depth</b></dt> 
<dd>The number of subject events currently parked in one decision worker's defer array.</dd> 
<dt><b>Decision worker N Subject defer oldest age</b></dt> 
<dd>The age of the oldest currently deferred event in one decision worker's defer array.</dd>
</dl> <h2>Subject cache effectiveness</h2>
<dl> 
<dt><b>Subject hits</b></dt> 
<dd>The number of subject cache hits.</dd> 
<dt><b>Subject misses</b></dt> 
<dd>The number of subject cache misses.</dd> 
<dt><b>Subject collisions</b></dt> 
<dd>The number of populated subject cache slots whose full process identity did not match the current event and therefore had to be evicted before reuse.</dd> 
<dt><b>Subject evictions</b></dt> 
<dd>The number of subject cache evictions and the eviction percentage relative to subject cache hits.</dd> 
<dt><b>Early subject cache evictions</b></dt> 
<dd>The number of subject cache entries evicted before process startup state was complete. This field also appears in the state report because non-zero values are health indicators.</dd> 
<dt><b>Subject BUILDING tracer evictions</b></dt> 
<dd>The number of BUILDING subject cache entries evicted because the owning process was traced and could hold the slot indefinitely. This field also appears in the state report because non-zero values are health indicators.</dd> 
<dt><b>Subject BUILDING stale evictions</b></dt> 
<dd>The number of BUILDING subject cache entries evicted because their startup state stayed incomplete past the bounded stale window. This field also appears in the state report because non-zero values are health indicators.</dd> 
<dt><b>Decision worker N Subject hits</b></dt> 
<dd>The number of subject cache hits in one decision worker.</dd> 
<dt><b>Decision worker N Subject misses</b></dt> 
<dd>The number of subject cache misses in one decision worker.</dd> 
<dt><b>Decision worker N Subject collisions</b></dt> 
<dd>The number of subject cache collisions in one decision worker.</dd> 
<dt><b>Decision worker N Subject evictions</b></dt> 
<dd>The number of subject cache evictions in one decision worker.</dd> 
<dt><b>Decision worker N Early subject cache evictions</b></dt> 
<dd>The number of early subject cache evictions in one decision worker.</dd> 
<dt><b>Decision worker N Subject BUILDING tracer evictions</b></dt> 
<dd>The number of traced BUILDING subject evictions in one decision worker.</dd> 
<dt><b>Decision worker N Subject BUILDING stale evictions</b></dt> 
<dd>The number of stale BUILDING subject evictions in one decision worker.</dd>
</dl> <h2>Object cache effectiveness</h2>
<dl> 
<dt><b>Object hits</b></dt> 
<dd>The number of object cache hits.</dd> 
<dt><b>Object misses</b></dt> 
<dd>The number of object cache misses.</dd> 
<dt><b>Object collisions</b></dt> 
<dd>The number of populated object cache slots whose full file identity did not match the current event and therefore had to be evicted before reuse.</dd> 
<dt><b>Object evictions</b></dt> 
<dd>The number of object cache evictions and the eviction percentage relative to object cache hits.</dd> 
<dt><b>Decision worker N Object hits</b></dt> 
<dd>The number of object cache hits in one decision worker.</dd> 
<dt><b>Decision worker N Object misses</b></dt> 
<dd>The number of object cache misses in one decision worker.</dd> 
<dt><b>Decision worker N Object collisions</b></dt> 
<dd>The number of object cache collisions in one decision worker.</dd> 
<dt><b>Decision worker N Object evictions</b></dt> 
<dd>The number of object cache evictions in one decision worker.</dd>
</dl> <h2>Trust database lookups</h2>
<dl> 
<dt><b>Trust DB lookups</b></dt> 
<dd>The number of trust database lookup attempts since the last metrics reset.</dd> 
<dt><b>Trust DB reader slots full</b></dt> 
<dd>The number of lookup attempts that could not open an LMDB read transaction because all LMDB reader slots were in use.</dd>
</dl>
<p>Trust database lookup latency is reported by <b>fapolicyd.timing</b>(5) only while manual timing collection is armed, so normal metrics collection does not add per-lookup clock reads.</p> <h2>Rule hit counts</h2>
<dl> 
<dt><b>Hits/rule</b></dt> 
<dd>One line per configured rule in rule order. The line includes the one-based rule number, hit count, and rule text. Rule hit counters are naturally scoped to the active ruleset generation and start at zero when a new ruleset is loaded. A metrics reset also clears the counters after reporting them, which allows focused tests against the currently loaded rules without forcing a rule reload.</dd>
</dl> <h2>Subject attribute lookups</h2>
<dl> 
<dt><b>Subject attr</b></dt> 
<dd>One line is printed for each counted subject attribute in the form <i>name</i> requests=<i>count</i> lookups=<i>count</i>. The <b>requests</b> count increments when policy evaluation or syslog formatting asks for the attribute. The <b>lookups</b> count increments only when that attribute was absent from the event subject cache and fapolicyd had to compute or fetch it.</dd>
</dl> <h2>Object attribute lookups</h2>
<dl> 
<dt><b>Object attr</b></dt> 
<dd>One line is printed for each counted object attribute in the form <i>name</i> requests=<i>count</i> lookups=<i>count</i>. The <b>requests</b> count increments when policy evaluation or syslog formatting asks for the attribute. The <b>lookups</b> count increments only when that attribute was absent from the event object cache and fapolicyd had to compute or fetch it.</dd>
</dl> <h2>NOTES</h2>
<p>Metrics resets affect counters in this report. Static configuration, current utilization snapshots, watched mounts, and health indicators are reported in <b>fapolicyd.state</b>(5) and are not reset by <b>fapolicyd-cli --reset-metrics</b>.</p> <h2>FILES</h2>
<dl> 
<dt><i>/run/fapolicyd/fapolicyd.metrics</i></dt> 
<dd>Runtime metrics report file.</dd> 
<dt><i>/run/fapolicyd/fapolicyd.state</i></dt> 
<dd>Runtime state report file.</dd> 
<dt><i>/run/fapolicyd/fapolicyd.timing</i></dt> 
<dd>Manual decision timing report written when a privileged stop request ends an armed timing run, when a stop request finds timing unarmed, or when timing collection stops to avoid counter overflow.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>fapolicyd</b>(8), <b>fapolicyd-cli</b>(8), <b>fapolicyd.conf</b>(5), <b>fapolicyd.rules</b>(5), <b>fapolicyd.state</b>(5), <b>fapolicyd.timing</b>(5), and <b>fapolicyd.trust</b>(5).</p>
