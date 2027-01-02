---
title: "rte_timer_status(3)"
name: "rte_timer_status"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_timer_status/"
description: "rte_timer_status"
---

<p>rte_timer_status</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_timer.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t u32</p><h2>Detailed Description</h2>
<p>Timer status: A union of the state (stopped, pending, running, config) and an owner (the id of the lcore that owns the timer).</p>
<p>Definition at line <b>66</b> of file <b>rte_timer.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t state</h3>
<p>Stop, pending, running, config.</p>
<p>Definition at line <b>68</b> of file <b>rte_timer.h</b>.</p> <h3>int16_t owner</h3>
<p>The lcore that owns the timer.</p>
<p>Definition at line <b>69</b> of file <b>rte_timer.h</b>.</p> <h3>uint32_t u32</h3>
<p>To atomic-set status + owner.</p>
<p>Definition at line <b>71</b> of file <b>rte_timer.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
