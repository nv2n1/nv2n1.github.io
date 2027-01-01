---
title: "rte_dump_stack(3)"
name: "rte_dump_stack"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dump_stack/"
description: "rte_debug.h"
---

<p>rte_debug.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include 'rte_log.h'
#include 'rte_branch_prediction.h'</code></pre><h3>Macros</h3><pre><code>#define rte_panic(...)</code></pre><h3>Functions</h3><pre><code>void rte_dump_stack (void)</code></pre><h2>Detailed Description</h2>
<p>Debug Functions in RTE</p>

<p>This file defines a generic API for debug operations. Part of the implementation is architecture-specific.</p>
<p>Definition in file <b>rte_debug.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define rte_panic( ...)</h3>
<p><b>Value:</b></p>
<pre>rte_panic_(__func__, __VA_ARGS__, &quot;dummy&quot;)</pre>

<p>Provide notification of a critical non-recoverable error and terminate execution abnormally.</p>

<p>Display the format string and its expanded arguments (printf-like).</p>

<p>In a linux environment, this function dumps the stack and calls abort() resulting in a core dump if enabled.</p>

<p>The function never returns.</p>

<p><b>Parameters</b></p>
<p><i>...</i> The format string, followed by the variable list of arguments.</p>
<p>Definition at line <b>43</b> of file <b>rte_debug.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_dump_stack (void )</h3>
<p>Dump the stack of the calling core to the standard error.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
