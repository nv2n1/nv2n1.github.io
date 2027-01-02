---
title: "rte_kvargs(3)"
name: "rte_kvargs"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_kvargs/"
description: "rte_kvargs"
---

<p>rte_kvargs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_kvargs.h&gt;</code></pre><h3>Data Fields</h3><p>char * str unsigned count struct rte_kvargs_pair pairs [RTE_KVARGS_MAX]</p><h2>Detailed Description</h2>
<p>Store a list of key/value associations</p>
<p>Definition at line <b>59</b> of file <b>rte_kvargs.h</b>.</p> <h2>Field Documentation</h2> <h3>char* str</h3>
<p>copy of the argument string</p>
<p>Definition at line <b>60</b> of file <b>rte_kvargs.h</b>.</p> <h3>unsigned count</h3>
<p>number of entries in the list</p>
<p>Definition at line <b>61</b> of file <b>rte_kvargs.h</b>.</p> <h3>struct <b>rte_kvargs_pair</b> pairs[<b>RTE_KVARGS_MAX</b>]</h3>
<p>list of key/values</p>
<p>Definition at line <b>62</b> of file <b>rte_kvargs.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
