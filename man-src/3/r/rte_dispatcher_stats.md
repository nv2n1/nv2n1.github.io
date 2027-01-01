---
title: "rte_dispatcher_stats(3)"
name: "rte_dispatcher_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dispatcher_stats/"
description: "rte_dispatcher_stats"
---

<p>rte_dispatcher_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_dispatcher.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t poll_count uint64_t ev_batch_count uint64_t ev_dispatch_count uint64_t ev_drop_count</p><h2>Detailed Description</h2>
<p>Dispatcher statistics</p>
<p>Definition at line <b>108</b> of file <b>rte_dispatcher.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t poll_count</h3>
<p>Number of event dequeue calls made toward the event device.</p>
<p>Definition at line <b>110</b> of file <b>rte_dispatcher.h</b>.</p> <h3>uint64_t ev_batch_count</h3>
<p>Number of non-empty event batches dequeued from event device.</p>
<p>Definition at line <b>112</b> of file <b>rte_dispatcher.h</b>.</p> <h3>uint64_t ev_dispatch_count</h3>
<p>Number of events dispatched to a handler.</p>
<p>Definition at line <b>114</b> of file <b>rte_dispatcher.h</b>.</p> <h3>uint64_t ev_drop_count</h3>
<p>Number of events dropped because no handler was found.</p>
<p>Definition at line <b>116</b> of file <b>rte_dispatcher.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
