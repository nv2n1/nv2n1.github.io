---
title: "rte_pie_params(3)"
name: "rte_pie_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pie_params/"
description: "rte_pie_params"
---

<p>rte_pie_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pie.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t qdelay_ref uint16_t dp_update_interval uint16_t max_burst uint16_t tailq_th</p><h2>Detailed Description</h2>
<p>PIE configuration parameters passed by user</p>
<p>Definition at line <b>35</b> of file <b>rte_pie.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t qdelay_ref</h3>
<p>Latency Target (milliseconds)</p>
<p>Definition at line <b>36</b> of file <b>rte_pie.h</b>.</p> <h3>uint16_t dp_update_interval</h3>
<p>Update interval for drop probability (milliseconds)</p>
<p>Definition at line <b>37</b> of file <b>rte_pie.h</b>.</p> <h3>uint16_t max_burst</h3>
<p>Max Burst Allowance (milliseconds)</p>
<p>Definition at line <b>38</b> of file <b>rte_pie.h</b>.</p> <h3>uint16_t tailq_th</h3>
<p>Tailq drop threshold (packet counts)</p>
<p>Definition at line <b>39</b> of file <b>rte_pie.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
