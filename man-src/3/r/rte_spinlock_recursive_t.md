---
title: "rte_spinlock_recursive_t(3)"
name: "rte_spinlock_recursive_t"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_spinlock_recursive_t/"
description: "rte_spinlock_recursive_t"
---

<p>rte_spinlock_recursive_t</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_spinlock.h&gt;</code></pre><h3>Data Fields</h3><p>rte_spinlock_t sl int owner int count</p><h2>Detailed Description</h2>
<p>The <b>rte_spinlock_recursive_t</b> type.</p>
<p>Definition at line <b>202</b> of file <b>rte_spinlock.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_spinlock_t</b> sl</h3>
<p>the actual spinlock</p>
<p>Definition at line <b>203</b> of file <b>rte_spinlock.h</b>.</p> <h3>int owner</h3>
<p>thread id owning lock, -1 for unused</p>
<p>Definition at line <b>204</b> of file <b>rte_spinlock.h</b>.</p> <h3>int count</h3>
<p>count of time this lock has been called</p>
<p>Definition at line <b>205</b> of file <b>rte_spinlock.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
