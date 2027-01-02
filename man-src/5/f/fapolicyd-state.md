---
title: "fapolicyd.state(5)"
name: "fapolicyd-state"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fapolicyd-state/"
description: "fapolicyd.state – fapolicyd runtime state report file"
---

<p>fapolicyd.state – fapolicyd runtime state report file</p> <h2>DESCRIPTION</h2>
<p>The <i>/run/fapolicyd/fapolicyd.state</i> file contains the most recent daemon state report requested through <b>fapolicyd-cli --check-status</b> or periodic interval reporting.</p>
<p>The state report answers whether the daemon is healthy and configured as expected. Runtime counters, rule hit counts, cache effectiveness metrics, attribute lookup tables, and queue/defer activity are reported in <i>/run/fapolicyd/fapolicyd.metrics</i>. Each field is printed as a <i>name: value</i> line. Section headers end in a colon. Worker-specific health and queue drill-down fields are indented by two spaces under the related section.</p> <h2>STATE REPORT</h2> <h3>Operating mode</h3>
<dl> 
<dt><b>Permissive</b></dt> 
<dd>Whether the daemon is running in permissive mode. In permissive mode, policy denials are reported as denied decisions, but the response sent to the kernel allows access.</dd> 
<dt><b>Integrity</b></dt> 
<dd>The configured file integrity mode used for trust checks.</dd> 
<dt><b>reset_strategy</b></dt> 
<dd>The active metrics reset strategy: <b>never</b> keeps metrics growing for the daemon lifetime, <b>auto</b> resets timer-generated metrics reports, and <b>manual</b> allows privileged signal-generated reset requests such as <b>fapolicyd-cli --reset-metrics</b>.</dd> 
<dt><b>Config generation</b></dt> 
<dd>The immutable decision configuration generation currently published by the daemon. Each successful reload publishes a new generation for decision-used fields such as permissive mode and integrity mode, so one decision does not mix values from different reloads.</dd> 
<dt><b>Ruleset generation</b></dt> 
<dd>The current in-memory ruleset generation. This value increments each time a fully validated ruleset is published by the daemon.</dd> 
<dt><b>Trust database generation</b></dt> 
<dd>The currently published trust database generation used by new decision reads. This is a daemon-runtime generation that starts at 1 during startup. The effective-since timestamp is the time the generation was published.</dd> 
<dt><b>LMDB environment generation</b></dt> 
<dd>The physical LMDB environment generation currently opened by the daemon. This starts at 1 during startup and increments when fapolicyd publishes a rebuilt LMDB environment during controlled compaction. A trust database generation is a logical content epoch inside an environment; an LMDB environment generation is the storage epoch containing the LMDB page map, free list, and high-water state.</dd> 
<dt><b>Trust database entries</b></dt> 
<dd>The number of records in the currently published trust database generation.</dd> 
<dt><b>Timing collection mode</b></dt> 
<dd>The configured timing collection control mode.</dd> 
<dt><b>Timing collection armed</b></dt> 
<dd>Whether a manual timing run is currently active.</dd> 
<dt><b>Timing collection last start time</b></dt> 
<dd>The wall-clock time of the last successful timing start request, or <b>never</b> when timing has not been started.</dd> 
<dt><b>Timing collection last stop time</b></dt> 
<dd>The wall-clock time of the last successful timing stop request, or <b>never</b> when timing has not been stopped.</dd>
</dl> <h3>Headline activity</h3>
<dl> 
<dt><b>Allowed accesses</b></dt> 
<dd>The number of policy decisions that allowed access.</dd> 
<dt><b>Denied accesses</b></dt> 
<dd>The number of policy decisions that denied access. In permissive mode these decisions are still counted as denials even though the daemon permits kernel access.</dd>
</dl> <h3>Resource configuration</h3>
<dl> 
<dt><b>Daemon PID</b></dt> 
<dd>The process ID of the daemon process that wrote the report.</dd> 
<dt><b>CPU cores</b></dt> 
<dd>The number of online processor cores reported by the system.</dd> 
<dt><b>decision_threads</b></dt> 
<dd>The configured decision worker count from <b>fapolicyd.conf</b>.</dd> 
<dt><b>Per worker q_size</b></dt> 
<dd>The configured size of each decision worker's internal event queue.</dd> 
<dt><b>Per worker Subject defer array size</b></dt> 
<dd>The number of preallocated entries available in each decision worker's subject-slot defer array.</dd> 
<dt><b>Per worker Subject cache size</b></dt> 
<dd>The configured number of entries in each decision worker's subject cache.</dd> 
<dt><b>Per worker Object cache size</b></dt> 
<dd>The configured number of entries in each decision worker's object cache.</dd> 
<dt><b>Trust database max pages</b></dt> 
<dd>The current maximum LMDB map page count for the trust database environment. This reflects the map size currently opened by the daemon, including any automatic resize applied for reload headroom.</dd> 
<dt><b>Trust database max readers</b></dt> 
<dd>The configured LMDB reader-slot limit. This is sized for <b>decision_threads</b> plus maintenance readers.</dd>
</dl> <h3>Resource utilization</h3>
<dl> 
<dt><b>Trust database pages in use</b></dt> 
<dd>The number and percentage of LMDB pages currently used by the active trust database contents. This is the active named-database footprint, not the LMDB environment high-water mark.</dd> 
<dt><b>Trust database allocated high-water pages</b></dt> 
<dd>The number and percentage of LMDB map pages that have been allocated in the environment. This follows LMDB's file high-water mark and can be higher than the active trust database footprint after drop/rebuild reloads, because LMDB cannot reuse pages until transactions and freelist metadata allow it. When <b>db_max_size</b> is set to <b>auto ,</b> fapolicyd uses this value as reload-headroom pressure while active pages show the steady-state trust database size.</dd> 
<dt><b>Retired trust database generations</b></dt> 
<dd>The number of old trust generations waiting for readers to drain before their named databases can be reclaimed.</dd> 
<dt><b>Oldest retired trust database generation age</b></dt> 
<dd>The age in seconds of the oldest retired trust generation still waiting for safe reclamation.</dd> 
<dt><b>Max trust database generation reclaim delay</b></dt> 
<dd>The longest observed delay in seconds between retiring an old trust generation and reclaiming its named database.</dd> 
<dt><b>Trust database resize recommended</b></dt> 
<dd>Whether the current LMDB sizing state suggests increasing a manually configured <b>db_max_size .</b> This field is printed only when <b>db_max_size</b> is a numeric value. It is omitted when <b>db_max_size</b> is set to <b>auto</b> because auto mode grows the map itself before rebuilds.</dd> 
<dt><b>Trust database resize reason</b></dt> 
<dd>Short explanation for the manual resize recommendation.</dd> 
<dt><b>Trust database resize target</b></dt> 
<dd>The recommended minimum <b>db_max_size</b> in MiB. This field is printed only when manual resize is recommended.</dd> 
<dt><b>Trust database compaction recommended</b></dt> 
<dd>Whether the current LMDB sizing state suggests running controlled trust database compaction. Compaction is recommended when the allocated LMDB high-water mark is much larger than the active trust database footprint and no retired trust generations are pinned.</dd> 
<dt><b>Trust database compaction reason</b></dt> 
<dd>Short explanation for the recommendation. If retired generations are pinned, the recommendation is <b>no</b> because readers must drain before the environment can be safely replaced.</dd> 
<dt><b>Trust database compaction target</b></dt> 
<dd>The current map-size target in MiB for a compact rebuilt environment. This field is printed when compaction is recommended.</dd> 
<dt><b>Subject slots in use</b></dt> 
<dd>The number and percentage of subject cache slots currently occupied.</dd> 
<dt><b>Object slots in use</b></dt> 
<dd>The number and percentage of object cache slots currently occupied.</dd> 
<dt><b>glibc arena (total memory) is</b></dt> 
<dd>The current total glibc heap arena size in KiB, followed by the value from the previous report. This field is printed only when the daemon is built with <b><a href="/docs/linux/man/3-mallinfo2/">mallinfo2</a></b>(3) support.</dd> 
<dt><b>glibc uordblks (in use memory) is</b></dt> 
<dd>The current allocated heap memory in KiB, followed by the value from the previous report. This field is printed only when <b><a href="/docs/linux/man/3-mallinfo2/">mallinfo2</a></b>(3) support is available.</dd> 
<dt><b>glibc fordblks (total free space) is</b></dt> 
<dd>The current free heap memory in KiB, followed by the value from the previous report. This field is printed only when <b><a href="/docs/linux/man/3-mallinfo2/">mallinfo2</a></b>(3) support is available.</dd>
</dl> <h3>Health indicators</h3>
<p>Any non-zero counter in this section warrants investigation.</p>
<dl> 
<dt><b>Kernel queue overflow</b></dt> 
<dd>The number of <b>FAN_Q_OVERFLOW</b> events reported by the kernel. A non-zero value means kernel fanotify events were lost before the daemon could process them.</dd> 
<dt><b>Filesystem errors</b></dt> 
<dd>The number of <b>FAN_FS_ERROR</b> events reported by the kernel. These are filesystem health events, not policy decisions.</dd> 
<dt><b>Filesystem error last status</b></dt> 
<dd>Parser status for the most recent <b>FAN_FS_ERROR</b> event: <b>none ,</b> <b>ok ,</b> <b>missing_error_record ,</b> or <b>malformed .</b></dd> 
<dt><b>Filesystem error last seen</b></dt> 
<dd>The wall-clock time of the most recent <b>FAN_FS_ERROR</b> event, or <b>never</b> when no filesystem error has been reported.</dd> 
<dt><b>Filesystem error last errno</b></dt> 
<dd>The errno-style error code from the most recent parseable filesystem error event.</dd> 
<dt><b>Filesystem error last suppressed count</b></dt> 
<dd>The kernel-reported count of additional filesystem errors suppressed behind the most recent error notification.</dd> 
<dt><b>Reply errors</b></dt> 
<dd>The number of failed or short writes when sending fanotify permission responses back to the kernel.</dd> 
<dt><b>Decision worker N health</b></dt> 
<dd>Compact health line for one decision worker. It includes a derived <b>state</b>, heartbeat age, and current event age. The state is <b>idle</b>, <b>busy</b>, or <b>stalled</b>. An idle worker reports <b>current_event=idle</b>. Queue depth and oldest queued event age are reported by the per-worker queue entries that follow.</dd> 
<dt><b>Decision worker N current queue depth</b></dt> 
<dd>The number of fanotify permission events currently waiting in that worker's queue.</dd> 
<dt><b>Decision worker N max queue depth</b></dt> 
<dd>The highest queue depth observed for that worker since the last metrics reset.</dd> 
<dt><b>Decision worker N queue full count</b></dt> 
<dd>The number of failed enqueue attempts for that worker since the last metrics reset.</dd> 
<dt><b>Decision worker N oldest queued age</b></dt> 
<dd>The age of the oldest event currently waiting in that worker's queue. The value is formatted with a human-readable unit such as <b>ms</b> or <b>s</b>.</dd> 
<dt><b>Subject defer fallbacks</b></dt> 
<dd>The number of times the defer array was full and fapolicyd fell back to the historical subject cache eviction behavior.</dd> 
<dt><b>Early subject cache evictions</b></dt> 
<dd>The number of subject cache entries evicted before process startup state was complete.</dd> 
<dt><b>Subject BUILDING tracer evictions</b></dt> 
<dd>The number of BUILDING subject cache entries evicted because the owning process was traced and could hold the slot indefinitely.</dd> 
<dt><b>Subject BUILDING stale evictions</b></dt> 
<dd>The number of BUILDING subject cache entries evicted because their startup state stayed incomplete past the bounded stale window.</dd> 
<dt><b>Subject defer oldest age</b></dt> 
<dd>The age of the oldest currently deferred subject event, formatted with a human-readable unit such as <b>ms</b> or <b>s</b>.</dd> 
<dt><b>Failure action queue_full (observe)</b></dt> 
<dd>Number of times the internal userspace event queue was full.</dd> 
<dt><b>Failure action kernel_queue_overflow (observe)</b></dt> 
<dd>Number of kernel fanotify queue overflow events.</dd> 
<dt><b>Failure action worker_stall (terminate)</b></dt> 
<dd>Number of decision worker stall detections.</dd> 
<dt><b>Failure action rule_reload_failure (observe)</b></dt> 
<dd>Number of rule reload failures. A failed transactional reload preserves the previous published policy when one exists.</dd> 
<dt><b>Failure action trust_reload_failure (observe)</b></dt> 
<dd>Number of trust database reload failures.</dd> 
<dt><b>Failure action response_write_failure (observe)</b></dt> 
<dd>Number of failed or incomplete fanotify response writes to the kernel.</dd> 
<dt><b>Failure action fanotify_filesystem_error (observe)</b></dt> 
<dd>Number of <b>FAN_FS_ERROR</b> filesystem health events reported by the kernel.</dd>
</dl> <h3>Watched mounts</h3>
<dl> 
<dt><b>watching mount</b></dt> 
<dd>One line is printed for each mount point currently marked for fanotify monitoring.</dd>
</dl> <h2>NOTES</h2>
<p><b>Allowed accesses ,</b> <b>Denied accesses ,</b> <b>Config generation ,</b> <b>Ruleset generation ,</b> <b>Trust database generation ,</b> <b>LMDB environment generation ,</b> <b>Trust database entries ,</b> <b>Decision worker N health ,</b> <b>Decision worker N current queue depth ,</b> <b>Decision worker N max queue depth ,</b> <b>Decision worker N queue full count ,</b> <b>Decision worker N oldest queued age ,</b> <b>Subject defer fallbacks ,</b> <b>Early subject cache evictions ,</b> <b>Subject BUILDING tracer evictions ,</b> and <b>Subject BUILDING stale evictions</b> intentionally appear in both state and metrics reports. In the state report they provide health and activity context; in the metrics report they describe the current report context and counter window.</p>
<p>Metrics resets affect counters in the metrics report. Static configuration, current utilization snapshots, watched mounts, and health indicators are not reset by <b>fapolicyd-cli --reset-metrics</b>.</p> <h2>FILES</h2>
<dl> 
<dt><i>/run/fapolicyd/fapolicyd.state</i></dt> 
<dd>Runtime state report file.</dd> 
<dt><i>/run/fapolicyd/fapolicyd.metrics</i></dt> 
<dd>Runtime metrics report file.</dd> 
<dt><i>/run/fapolicyd/fapolicyd.timing</i></dt> 
<dd>Manual decision timing report written when a privileged stop request ends an armed timing run, when a stop request finds timing unarmed, or when timing collection stops to avoid counter overflow.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>fapolicyd</b>(8), <b>fapolicyd-cli</b>(8), <b>fapolicyd.conf</b>(5), <b>fapolicyd.metrics</b>(5), <b>fapolicyd.rules</b>(5), <b>fapolicyd.timing</b>(5), and <b>fapolicyd.trust</b>(5).</p>
