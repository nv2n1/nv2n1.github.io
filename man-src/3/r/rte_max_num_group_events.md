---
title: "RTE_MAX_NUM_GROUP_EVENTS(3)"
name: "rte_max_num_group_events"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_max_num_group_events/"
description: "rte_pmu.h"
---

<p>rte_pmu.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/perf_event.h&gt;
#include &lt;rte_atomic.h&gt;
#include &lt;rte_branch_prediction.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_debug.h&gt;
#include &lt;rte_lcore.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_pmu_event_group struct rte_pmu</p><h3>Macros</h3><pre><code>#define RTE_MAX_NUM_GROUP_EVENTS 8</code></pre><h3>Functions</h3><pre><code>static __rte_experimental __rte_always_inline uint64_t __rte_pmu_read_userpage (struct perf_event_mmap_page *pc)
__rte_experimental int __rte_pmu_enable_group (struct rte_pmu_event_group *group)
__rte_experimental int rte_pmu_init (void)
__rte_experimental void rte_pmu_fini (void)
__rte_experimental int rte_pmu_add_event (const char *name)
static __rte_experimental __rte_always_inline uint64_t rte_pmu_read (unsigned int index)</code></pre><h3>Variables</h3><p>struct rte_pmu rte_pmu</p><h2>Detailed Description</h2>
<p>Performance Monitoring Unit (PMU) event tracing operations</p>

<p>This file defines generic API and types necessary to setup PMU and read selected counters in runtime. Exported functions are generally not MT-safe. One exception is <b>rte_pmu_read()</b> which can be called concurrently once everything has been setup.</p>

<p>In order to initialize the library, following sequence of calls performed by the same EAL thread is required:</p>

<p><b>rte_pmu_init()</b> <b>rte_pmu_add_event()</b></p>

<p>Afterwards all threads can read events by calling <b>rte_pmu_read()</b>.</p>
<p>Definition in file <b>rte_pmu.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_MAX_NUM_GROUP_EVENTS 8</h3>
<p>Maximum number of events in a group.</p>
<p>Definition at line <b>48</b> of file <b>rte_pmu.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental <b>__rte_always_inline</b> uint64_t __rte_pmu_read_userpage (struct perf_event_mmap_page * pc) [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Read PMU counter.</p>

<p><b>Warning</b></p>
<p>This should not be called directly.</p>
<p><b>Parameters</b></p>
<p><i>pc</i> Pointer to the mmapped user page.</p>
<p><b>Returns</b></p>
<p>Counter value read from hardware.</p>
<p>Definition at line <b>95</b> of file <b>rte_pmu.h</b>.</p> <h3>__rte_experimental int __rte_pmu_enable_group (struct <b>rte_pmu_event_group</b> * group)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enable group of events on the calling lcore.</p>

<p><b>Warning</b></p>
<p>This should not be called directly.</p>
<p><b>Parameters</b></p>
<p><i>group</i> Pointer to the group which will be enabled.</p>
<p><b>Returns</b></p>
<p>0 in case of success, negative value otherwise.</p> <h3>__rte_experimental int rte_pmu_init (void )</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Initialize PMU library.</p>

<p><b>Returns</b></p>
<p>0 in case of success, negative value otherwise.</p> <h3>__rte_experimental void rte_pmu_fini (void )</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Finalize PMU library.</p> <h3>__rte_experimental int rte_pmu_add_event (const char * name)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Add event to the group of enabled events.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of an event listed under /sys/bus/event_source/devices/pmu/events, where PMU is a placeholder for an event source.</p>
<p><b>Returns</b></p>
<p>Event index in case of success, negative value otherwise.</p> <h3>__rte_experimental <b>__rte_always_inline</b> uint64_t rte_pmu_read (unsigned int index) [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Read hardware counter configured to count occurrences of an event.</p>

<p>This is called by an lcore (EAL thread) bound exclusively to particular CPU and may not work as expected if gets migrated elsewhere. Reason being event group is pinned hence not supposed to be multiplexed with any other events. This is the only API which can be called concurrently by different lcores.</p>

<p><b>Parameters</b></p>
<p><i>index</i> Index of an event to be read.</p>
<p><b>Returns</b></p>
<p>Event value read from register. In case of errors or lack of support, 0 is returned. In other words, stream of zeros in a trace file indicates problem with reading particular PMU event register.</p>
<p>Definition at line <b>204</b> of file <b>rte_pmu.h</b>.</p> <h2>Variable Documentation</h2> <h3>struct rte_pmu rte_pmu [extern]</h3>
<p>PMU state container.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
