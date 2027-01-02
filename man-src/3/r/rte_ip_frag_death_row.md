---
title: "rte_ip_frag_death_row(3)"
name: "rte_ip_frag_death_row"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ip_frag_death_row/"
description: "rte_ip_frag_death_row"
---

<p>rte_ip_frag_death_row</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ip_frag.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t cnt struct rte_mbuf * row [RTE_IP_FRAG_DEATH_ROW_MBUF_LEN]</p><h2>Detailed Description</h2>
<p>mbuf death row (packets to be freed)</p>
<p>Definition at line <b>38</b> of file <b>rte_ip_frag.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t cnt</h3>
<p>number of mbufs currently on death row</p>
<p>Definition at line <b>39</b> of file <b>rte_ip_frag.h</b>.</p> <h3>struct <b>rte_mbuf</b>* row[<b>RTE_IP_FRAG_DEATH_ROW_MBUF_LEN</b>]</h3>
<p>mbufs to be freed</p>
<p>Definition at line <b>40</b> of file <b>rte_ip_frag.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
