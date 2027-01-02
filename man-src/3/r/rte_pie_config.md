---
title: "rte_pie_config(3)"
name: "rte_pie_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pie_config/"
description: "rte_pie_config"
---

<p>rte_pie_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pie.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t qdelay_ref uint64_t dp_update_interval uint64_t max_burst uint16_t tailq_th</p><h2>Detailed Description</h2>
<p>PIE configuration parameters</p>
<p>Definition at line <b>45</b> of file <b>rte_pie.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t qdelay_ref</h3>
<p>Latency Target (in CPU cycles.)</p>
<p>Definition at line <b>46</b> of file <b>rte_pie.h</b>.</p> <h3>uint64_t dp_update_interval</h3>
<p>Update interval for drop probability (in CPU cycles)</p>
<p>Definition at line <b>47</b> of file <b>rte_pie.h</b>.</p> <h3>uint64_t max_burst</h3>
<p>Max Burst Allowance (in CPU cycles.)</p>
<p>Definition at line <b>48</b> of file <b>rte_pie.h</b>.</p> <h3>uint16_t tailq_th</h3>
<p>Tailq drop threshold (packet counts)</p>
<p>Definition at line <b>49</b> of file <b>rte_pie.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
