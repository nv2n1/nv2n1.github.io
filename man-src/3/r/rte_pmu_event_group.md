---
title: "rte_pmu_event_group(3)"
name: "rte_pmu_event_group"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmu_event_group/"
description: "rte_pmu_event_group"
---

<p>rte_pmu_event_group</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmu.h&gt;</code></pre><h3>Public Member Functions</h3><p>TAILQ_ENTRY (rte_pmu_event_group) next</p><h3>Data Fields</h3><p>struct perf_event_mmap_page * mmap_pages [RTE_MAX_NUM_GROUP_EVENTS] int fds [RTE_MAX_NUM_GROUP_EVENTS] bool enabled</p><h2>Detailed Description</h2>
<p>A structure describing a group of events.</p>
<p>Definition at line <b>53</b> of file <b>rte_pmu.h</b>.</p> <h2>Member Function Documentation</h2> <h3>TAILQ_ENTRY (<b>rte_pmu_event_group</b> )</h3>
<p>list entry</p> <h2>Field Documentation</h2> <h3>struct perf_event_mmap_page* mmap_pages[<b>RTE_MAX_NUM_GROUP_EVENTS</b>]</h3>
<p>array of user pages</p>
<p>Definition at line <b>55</b> of file <b>rte_pmu.h</b>.</p> <h3>int fds[<b>RTE_MAX_NUM_GROUP_EVENTS</b>]</h3>
<p>array of event descriptors</p>
<p>Definition at line <b>56</b> of file <b>rte_pmu.h</b>.</p> <h3>bool enabled</h3>
<p>true if group was enabled on particular lcore</p>
<p>Definition at line <b>58</b> of file <b>rte_pmu.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
