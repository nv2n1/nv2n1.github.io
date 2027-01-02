---
title: "rte_seqlock_t(3)"
name: "rte_seqlock_t"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_seqlock_t/"
description: "rte_seqlock_t"
---

<p>rte_seqlock_t</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_seqlock.h&gt;</code></pre><h3>Data Fields</h3><p>rte_seqcount_t count rte_spinlock_t lock</p><h2>Detailed Description</h2>
<p>The RTE seqlock type.</p>
<p>Definition at line <b>101</b> of file <b>rte_seqlock.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_seqcount_t</b> count</h3>
<p>Sequence count for the protected data.</p>
<p>Definition at line <b>102</b> of file <b>rte_seqlock.h</b>.</p> <h3><b>rte_spinlock_t</b> lock</h3>
<p>Spinlock used to serialize writers.</p>
<p>Definition at line <b>103</b> of file <b>rte_seqlock.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
