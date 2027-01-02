---
title: "rte_flow_tcp_dir_param(3)"
name: "rte_flow_tcp_dir_param"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_tcp_dir_param/"
description: "rte_flow_tcp_dir_param"
---

<p>rte_flow_tcp_dir_param</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t scale:4 uint32_t close_initiated:1 uint32_t last_ack_seen:1 uint32_t data_unacked:1 uint32_t sent_end uint32_t reply_end uint32_t max_win uint32_t max_ack</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>Configuration parameters for each direction of a TCP connection. All fields should be in host byte order. If needed, driver should convert all fields to network byte order if HW needs them in that way.</p>
<p>Definition at line <b>3989</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t scale</h3>
<p>TCP window scaling factor, 0xF to disable.</p>
<p>Definition at line <b>3991</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t close_initiated</h3>
<p>The FIN was sent by this direction.</p>
<p>Definition at line <b>3993</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t last_ack_seen</h3>
<p>An ACK packet has been received by this side.</p>
<p>Definition at line <b>3995</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t data_unacked</h3>
<p>If set, it indicates that there is unacknowledged data for the packets sent from this direction.</p>
<p>Definition at line <b>4000</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t sent_end</h3>
<p>Maximal value of sequence + payload length in sent packets (next ACK from the opposite direction).</p>
<p>Definition at line <b>4005</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t reply_end</h3>
<p>Maximal value of (ACK + window size) in received packet + length over sent packet (maximal sequence could be sent).</p>
<p>Definition at line <b>4010</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t max_win</h3>
<p>Maximal value of actual window size in sent packets.</p>
<p>Definition at line <b>4012</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t max_ack</h3>
<p>Maximal value of ACK in sent packets.</p>
<p>Definition at line <b>4014</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
