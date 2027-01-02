---
title: "rte_tm_shaper_params(3)"
name: "rte_tm_shaper_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_tm_shaper_params/"
description: "rte_tm_shaper_params"
---

<p>rte_tm_shaper_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_tm.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_tm_token_bucket committed struct rte_tm_token_bucket peak int32_t pkt_length_adjust int packet_mode</p><h2>Detailed Description</h2>
<p>Shaper (rate limiter) profile</p>

<p>Multiple shaper instances can share the same shaper profile. Each node has zero or one private shaper (only one node using it) and/or zero, one or several shared shapers (multiple nodes use the same shaper instance). A private shaper is used to perform traffic shaping for a single node, while a shared shaper is used to perform traffic shaping for a group of nodes.</p>

<p>Single rate shapers use a single token bucket. A single rate shaper can be configured by setting the rate of the committed bucket to zero, which effectively disables this bucket. The peak bucket is used to limit the rate and the burst size for the current shaper.</p>

<p>Dual rate shapers use both the committed and the peak token buckets. The rate of the peak bucket has to be bigger than zero, as well as greater than or equal to the rate of the committed bucket.</p>

<p><b>See also</b></p>
<p>struct <b>rte_tm_capabilities::shaper_private_packet_mode_supported</b></p>
<p>struct <b>rte_tm_capabilities::shaper_private_byte_mode_supported</b></p>

<p>struct <b>rte_tm_capabilities::shaper_shared_packet_mode_supported</b></p>

<p>struct <b>rte_tm_capabilities::shaper_shared_byte_mode_supported</b></p> <p>Definition at line <b>1039</b> of file <b>rte_tm.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_tm_token_bucket</b> committed</h3>
<p>Committed token bucket</p>
<p>Definition at line <b>1041</b> of file <b>rte_tm.h</b>.</p> <h3>struct <b>rte_tm_token_bucket</b> peak</h3>
<p>Peak token bucket</p>
<p>Definition at line <b>1044</b> of file <b>rte_tm.h</b>.</p> <h3>int32_t pkt_length_adjust</h3>
<p>Signed value to be added to the length of each packet for the purpose of shaping. Can be used to correct the packet length with the framing overhead bytes that are also consumed on the wire (e.g. RTE_TM_ETH_FRAMING_OVERHEAD_FCS). This field is ignored when the profile enables packet mode.</p>
<p>Definition at line <b>1052</b> of file <b>rte_tm.h</b>.</p> <h3>int packet_mode</h3>
<p>When zero, the byte mode is enabled for the current profile, so the <i>rate</i> and <i>size</i> fields in both the committed and peak token buckets are specified in bytes per second and bytes, respectively. When non-zero, the packet mode is enabled for the current profile, so the <i>rate</i> and <i>size</i> fields in both the committed and peak token buckets are specified in packets per second and packets, respectively.</p>
<p>Definition at line <b>1062</b> of file <b>rte_tm.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
