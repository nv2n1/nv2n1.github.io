---
title: "rte_swx_port_out_ops(3)"
name: "rte_swx_port_out_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_port_out_ops/"
description: "rte_swx_port_out_ops"
---

<p>rte_swx_port_out_ops</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_port.h&gt;</code></pre><h3>Data Fields</h3><p>rte_swx_port_out_create_t create rte_swx_port_out_free_t free rte_swx_port_out_pkt_tx_t pkt_tx rte_swx_port_out_pkt_fast_clone_tx_t pkt_fast_clone_tx rte_swx_port_out_pkt_clone_tx_t pkt_clone_tx rte_swx_port_out_flush_t flush rte_swx_port_out_stats_read_t stats_read</p><h2>Detailed Description</h2>
<p>Output port operations.</p>
<p>Definition at line <b>216</b> of file <b>rte_swx_port.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_swx_port_out_create_t</b> create</h3>
<p>Create. Must be non-NULL.</p>
<p>Definition at line <b>218</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>rte_swx_port_out_free_t</b> free</h3>
<p>Free. Must be non-NULL.</p>
<p>Definition at line <b>221</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>rte_swx_port_out_pkt_tx_t</b> pkt_tx</h3>
<p>Packet transmission. Must be non-NULL.</p>
<p>Definition at line <b>224</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>rte_swx_port_out_pkt_fast_clone_tx_t</b> pkt_fast_clone_tx</h3>
<p>Packet fast clone and transmission. Must be non-NULL.</p>
<p>Definition at line <b>227</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>rte_swx_port_out_pkt_clone_tx_t</b> pkt_clone_tx</h3>
<p>Packet clone and transmission. Must be non-NULL.</p>
<p>Definition at line <b>230</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>rte_swx_port_out_flush_t</b> flush</h3>
<p>Flush. May be NULL.</p>
<p>Definition at line <b>233</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>rte_swx_port_out_stats_read_t</b> stats_read</h3>
<p>Statistics counters read. Must be non-NULL.</p>
<p>Definition at line <b>236</b> of file <b>rte_swx_port.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
