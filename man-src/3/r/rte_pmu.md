---
title: "rte_pmu(3)"
name: "rte_pmu"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmu/"
description: "rte_pmu"
---

<p>rte_pmu</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmu.h&gt;</code></pre><h3>Public Member Functions</h3><p>TAILQ_HEAD (, rte_pmu_event) event_list</p><h3>Data Fields</h3><p>struct rte_pmu_event_group event_groups [RTE_MAX_LCORE] unsigned int num_group_events unsigned int initialized char * name</p><h2>Detailed Description</h2>
<p>A PMU state container.</p>
<p>Definition at line <b>64</b> of file <b>rte_pmu.h</b>.</p> <h2>Member Function Documentation</h2> <h3>TAILQ_HEAD (rte_pmu_event )</h3>
<p>list of matching events</p> <h2>Field Documentation</h2> <h3>struct <b>rte_pmu_event_group</b> event_groups[RTE_MAX_LCORE]</h3>
<p>event groups</p>
<p>Definition at line <b>65</b> of file <b>rte_pmu.h</b>.</p> <h3>unsigned int num_group_events</h3>
<p>number of events in a group</p>
<p>Definition at line <b>66</b> of file <b>rte_pmu.h</b>.</p> <h3>unsigned int initialized</h3>
<p>initialization counter</p>
<p>Definition at line <b>67</b> of file <b>rte_pmu.h</b>.</p> <h3>char* name</h3>
<p>name of core PMU listed under /sys/bus/event_source/devices</p>
<p>Definition at line <b>68</b> of file <b>rte_pmu.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
