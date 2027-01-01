---
title: "rte_cryptodev_scheduler(3)"
name: "rte_cryptodev_scheduler"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_cryptodev_scheduler/"
description: "rte_cryptodev_scheduler"
---

<p>rte_cryptodev_scheduler</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_cryptodev_scheduler.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name const char * description enum rte_cryptodev_scheduler_mode mode struct rte_cryptodev_scheduler_ops * ops</p><h2>Detailed Description</h2>
<p>The data structure associated with each mode of scheduler.</p>
<p>Definition at line <b>262</b> of file <b>rte_cryptodev_scheduler.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name</h3>
<p>Scheduler name</p>
<p>Definition at line <b>263</b> of file <b>rte_cryptodev_scheduler.h</b>.</p> <h3>const char* description</h3>
<p>Scheduler description</p>
<p>Definition at line <b>264</b> of file <b>rte_cryptodev_scheduler.h</b>.</p> <h3>enum <b>rte_cryptodev_scheduler_mode</b> mode</h3>
<p>Scheduling mode</p>
<p>Definition at line <b>265</b> of file <b>rte_cryptodev_scheduler.h</b>.</p> <h3>struct rte_cryptodev_scheduler_ops* ops</h3>
<p>Pointer to scheduler operation structure</p>
<p>Definition at line <b>268</b> of file <b>rte_cryptodev_scheduler.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
