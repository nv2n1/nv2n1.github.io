---
title: "rte_port_sched_writer_params(3)"
name: "rte_port_sched_writer_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_sched_writer_params/"
description: "rte_port_sched_writer_params"
---

<p>rte_port_sched_writer_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_port_sched.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_sched_port * sched uint32_t tx_burst_sz</p><h2>Detailed Description</h2>
<p>sched_writer port parameters</p>
<p>Definition at line <b>36</b> of file <b>rte_port_sched.h</b>.</p> <h2>Field Documentation</h2> <h3>struct rte_sched_port* sched</h3>
<p>Underlying pre-initialized rte_sched_port</p>
<p>Definition at line <b>38</b> of file <b>rte_port_sched.h</b>.</p> <h3>uint32_t tx_burst_sz</h3>
<p>Recommended burst size. The actual burst size can be bigger or smaller than this value.</p>
<p>Definition at line <b>42</b> of file <b>rte_port_sched.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
