---
title: "rte_swx_port_out_pkt_fast_clone_tx_t(3)"
name: "rte_swx_port_out_pkt_fast_clone_tx_t"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_port_out_pkt_fast_clone_tx_t/"
description: "rte_swx_port.h"
---

<p>rte_swx_port.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_swx_pkt struct rte_swx_port_in_stats struct rte_swx_port_in_ops struct rte_swx_port_out_stats struct rte_swx_port_out_ops</p><h3>Typedefs</h3><pre><code>typedef void *(* rte_swx_port_in_create_t) (void *args)
typedef void(* rte_swx_port_in_free_t) (void *port)
typedef int(* rte_swx_port_in_pkt_rx_t) (void *port, struct rte_swx_pkt *pkt)
typedef void(* rte_swx_port_in_stats_read_t) (void *port, struct rte_swx_port_in_stats *stats)
typedef void *(* rte_swx_port_out_create_t) (void *args)
typedef void(* rte_swx_port_out_free_t) (void *port)
typedef void(* rte_swx_port_out_pkt_tx_t) (void *port, struct rte_swx_pkt *pkt)
typedef void(* rte_swx_port_out_pkt_fast_clone_tx_t) (void *port, struct rte_swx_pkt *pkt)
typedef void(* rte_swx_port_out_pkt_clone_tx_t) (void *port, struct rte_swx_pkt *pkt, uint32_t truncation_length)
typedef void(* rte_swx_port_out_flush_t) (void *port)
typedef void(* rte_swx_port_out_stats_read_t) (void *port, struct rte_swx_port_out_stats *stats)</code></pre><h2>Detailed Description</h2>
<p>RTE SWX Port</p>

<p>Packet I/O port interface.</p>
<p>Definition in file <b>rte_swx_port.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void *(* rte_swx_port_in_create_t) (void *args)</h3>
<p>Input port create</p>

<p><b>Parameters</b></p>
<p><i>args</i> Arguments for input port creation. Format specific to each port type.</p>
<p><b>Returns</b></p>
<p>Handle to input port instance on success, NULL on error.</p>
<p>Definition at line <b>43</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>typedef</b> void(* rte_swx_port_in_free_t) (void *port)</h3>
<p>Input port free</p>

<p><b>Parameters</b></p>
<p><i>port</i> Input port handle.</p>
<p>Definition at line <b>52</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>typedef</b> int(* rte_swx_port_in_pkt_rx_t) (void *port, struct <b>rte_swx_pkt</b> *pkt)</h3>
<p>Input port packet receive</p>

<p><b>Parameters</b></p>
<p><i>port</i> Input port handle.
<br/>
<i>pkt</i> Received packet. Only valid when the function returns 1. Must point to valid memory.</p>
<p><b>Returns</b></p>
<p>0 when no packet was received, 1 when a packet was received. No other return values are allowed.</p>
<p>Definition at line <b>67</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>typedef</b> void(* rte_swx_port_in_stats_read_t) (void *port, struct <b>rte_swx_port_in_stats</b> *stats)</h3>
<p>Input port statistics counters read</p>

<p><b>Parameters</b></p>
<p><i>port</i> Input port handle.
<br/>
<i>stats</i> Input port statistics counters. Must point to valid memory.</p>
<p>Definition at line <b>91</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>typedef</b> void *(* rte_swx_port_out_create_t) (void *args)</h3>
<p>Output port create</p>

<p><b>Parameters</b></p>
<p><i>args</i> Arguments for output port creation. Format specific to each port type.</p>
<p><b>Returns</b></p>
<p>Handle to output port instance on success, NULL on error.</p>
<p>Definition at line <b>122</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>typedef</b> void(* rte_swx_port_out_free_t) (void *port)</h3>
<p>Output port free</p>

<p><b>Parameters</b></p>
<p><i>port</i> Output port handle.</p>
<p>Definition at line <b>131</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>typedef</b> void(* rte_swx_port_out_pkt_tx_t) (void *port, struct <b>rte_swx_pkt</b> *pkt)</h3>
<p>Output port packet transmit</p>

<p><b>Parameters</b></p>
<p><i>port</i> Output port handle.
<br/>
<i>pkt</i> Packet to be transmitted.</p>
<p>Definition at line <b>142</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>typedef</b> void(* rte_swx_port_out_pkt_fast_clone_tx_t) (void *port, struct <b>rte_swx_pkt</b> *pkt)</h3>
<p>Output port packet fast clone and transmit</p>

<p><b>Parameters</b></p>
<p><i>port</i> Output port handle.
<br/>
<i>pkt</i> Packet to be transmitted.</p>
<p>Definition at line <b>154</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>typedef</b> void(* rte_swx_port_out_pkt_clone_tx_t) (void *port, struct <b>rte_swx_pkt</b> *pkt, uint32_t truncation_length)</h3>
<p>Output port packet clone and transmit</p>

<p><b>Parameters</b></p>
<p><i>port</i> Output port handle.
<br/>
<i>pkt</i> Packet to be transmitted.
<br/>
<i>truncation_length</i> Packet length to be cloned.</p>
<p>Definition at line <b>168</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>typedef</b> void(* rte_swx_port_out_flush_t) (void *port)</h3>
<p>Output port flush</p>

<p><b>Parameters</b></p>
<p><i>port</i> Output port handle.</p>
<p>Definition at line <b>179</b> of file <b>rte_swx_port.h</b>.</p> <h3><b>typedef</b> void(* rte_swx_port_out_stats_read_t) (void *port, struct <b>rte_swx_port_out_stats</b> *stats)</h3>
<p>Output port statistics counters read</p>

<p><b>Parameters</b></p>
<p><i>port</i> Output port handle.
<br/>
<i>stats</i> Output port statistics counters. Must point to valid memory.</p>
<p>Definition at line <b>211</b> of file <b>rte_swx_port.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
