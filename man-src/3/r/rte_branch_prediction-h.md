---
title: "rte_branch_prediction.h(3)"
name: "rte_branch_prediction-h"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_branch_prediction-h/"
description: "rte_branch_prediction.h"
---

<p>rte_branch_prediction.h</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define likely(x)
#define unlikely(x)</code></pre><h2>Detailed Description</h2>
<p>Branch Prediction Helpers in RTE</p>
<p>Definition in file <b>rte_branch_prediction.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define likely( x)</h3>
<p><b>Value:</b></p>
<pre>__builtin_expect(!!(x), 1)</pre>

<p>Check if a branch is likely to be taken.</p>

<p>This compiler builtin allows the developer to indicate if a branch is likely to be taken. Example:</p>

<p>if (likely(x &gt; 1)) do_stuff();</p>
<p>Definition at line <b>26</b> of file <b>rte_branch_prediction.h</b>.</p> <h3>#define unlikely( x)</h3>
<p><b>Value:</b></p>
<pre>__builtin_expect(!!(x), 0)</pre>

<p>Check if a branch is unlikely to be taken.</p>

<p>This compiler builtin allows the developer to indicate if a branch is unlikely to be taken. Example:</p>

<p>if (<b>unlikely(x &lt; 1)</b>) do_stuff();</p>
<p>Definition at line <b>43</b> of file <b>rte_branch_prediction.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
