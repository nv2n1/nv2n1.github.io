---
title: "rte_gro_param(3)"
name: "rte_gro_param"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_gro_param/"
description: "rte_gro_param"
---

<p>rte_gro_param</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_gro.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t gro_types uint16_t max_flow_num uint16_t max_item_per_flow uint16_t socket_id</p><h2>Detailed Description</h2>
<p>Structure used to create GRO context objects or used to pass application-determined parameters to <b>rte_gro_reassemble_burst()</b>.</p>
<p>Definition at line <b>49</b> of file <b>rte_gro.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t gro_types</h3>
<p>desired GRO types</p>
<p>Definition at line <b>50</b> of file <b>rte_gro.h</b>.</p> <h3>uint16_t max_flow_num</h3>
<p>max flow number</p>
<p>Definition at line <b>52</b> of file <b>rte_gro.h</b>.</p> <h3>uint16_t max_item_per_flow</h3>
<p>max packet number per flow</p>
<p>Definition at line <b>54</b> of file <b>rte_gro.h</b>.</p> <h3>uint16_t socket_id</h3>
<p>socket index for allocating GRO related data structures, like reassembly tables. When use <b>rte_gro_reassemble_burst()</b>, applications don't need to set this value.</p>
<p>Definition at line <b>56</b> of file <b>rte_gro.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
