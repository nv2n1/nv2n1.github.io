---
title: "RTE_DEFINE_PER_LCORE(3)"
name: "rte_define_per_lcore"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_define_per_lcore/"
description: "rte_per_lcore.h"
---

<p>rte_per_lcore.h</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define RTE_DEFINE_PER_LCORE(type, name)
#define RTE_DECLARE_PER_LCORE(type, name)
#define RTE_PER_LCORE(name)</code></pre><h2>Detailed Description</h2>
<p>Per-lcore variables in RTE</p>

<p>This file defines an API for instantiating per-lcore &quot;globalvariables&quot; that are environment-specific. Note that in all environments, a &quot;shared variable&quot; is the default when you use a global variable.</p>

<p>Parts of this are execution environment specific.</p>
<p>Definition in file <b>rte_per_lcore.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_DEFINE_PER_LCORE( type, name)</h3>
<p><b>Value:</b></p>
<pre>    __thread type per_lcore_##name</pre>

<p>Macro to define a per lcore variable &quot;var&quot; of type &quot;type&quot;, don't use keywords like &quot;static&quot; or &quot;volatile&quot; in type, just prefix the whole macro.</p>
<p>Definition at line <b>33</b> of file <b>rte_per_lcore.h</b>.</p> <h3>#define RTE_DECLARE_PER_LCORE( type, name)</h3>
<p><b>Value:</b></p>
<pre>    extern __thread type per_lcore_##name</pre>

<p>Macro to declare an extern per lcore variable &quot;var&quot; of type &quot;type&quot;</p>
<p>Definition at line <b>39</b> of file <b>rte_per_lcore.h</b>.</p> <h3>#define RTE_PER_LCORE( name)</h3>
<p><b>Value:</b></p>
<pre>(per_lcore_##name)</pre>

<p>Read/write the per-lcore variable value</p>
<p>Definition at line <b>46</b> of file <b>rte_per_lcore.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
