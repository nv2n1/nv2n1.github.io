---
title: "rte_red_params(3)"
name: "rte_red_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_red_params/"
description: "rte_red_params"
---

<p>rte_red_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_red.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t min_th uint16_t max_th uint16_t maxp_inv uint16_t wq_log2</p><h2>Detailed Description</h2>
<p>RED configuration parameters passed by user</p>
<p>Definition at line <b>45</b> of file <b>rte_red.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t min_th</h3>
<p>Minimum threshold for queue (max_th)</p>
<p>Definition at line <b>46</b> of file <b>rte_red.h</b>.</p> <h3>uint16_t max_th</h3>
<p>Maximum threshold for queue (max_th)</p>
<p>Definition at line <b>47</b> of file <b>rte_red.h</b>.</p> <h3>uint16_t maxp_inv</h3>
<p>Inverse of packet marking probability maximum value (maxp = 1 / maxp_inv)</p>
<p>Definition at line <b>48</b> of file <b>rte_red.h</b>.</p> <h3>uint16_t wq_log2</h3>
<p>Negated log2 of queue weight (wq = 1 / (2 ^ wq_log2))</p>
<p>Definition at line <b>49</b> of file <b>rte_red.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
