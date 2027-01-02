---
title: "rte_mtr_params(3)"
name: "rte_mtr_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mtr_params/"
description: "rte_mtr_params"
---

<p>rte_mtr_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mtr.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t meter_profile_id int use_prev_mtr_color enum rte_color * dscp_table enum rte_color * vlan_table int meter_enable uint64_t stats_mask uint32_t meter_policy_id enum rte_color default_input_color</p><h2>Detailed Description</h2>
<p>Parameters for each traffic metering &amp; policing object</p>

<p><b>See also</b></p>
<p>enum <b>rte_mtr_stats_type</b></p>
<p>Definition at line <b>264</b> of file <b>rte_mtr.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t meter_profile_id</h3>
<p>Meter profile ID.</p>
<p><b>See also</b></p>
<p><b>rte_mtr_meter_profile_add()</b></p>
<p>Definition at line <b>266</b> of file <b>rte_mtr.h</b>.</p> <h3>int use_prev_mtr_color</h3>
<p>Meter input color in case of MTR object chaining. When non-zero: if a previous MTR object is enabled in the same flow, then the color determined by the latest MTR object in the same flow is used as the input color by the current MTR object, otherwise the current MTR object uses the <i>dscp_table</i> to determine the input color. When zero: the color determined by any previous MTR object in same flow is ignored by the current MTR object, which uses the <i>dscp_table</i> to determine the input color.</p>
<p>Definition at line <b>277</b> of file <b>rte_mtr.h</b>.</p> <h3>enum <b>rte_color</b>* dscp_table</h3>
<p>Meter input color based on IP DSCP protocol field.</p>

<p>Valid when <i>input_color_proto_mask</i> set to any of the following RTE_MTR_COLOR_IN_PROTO_OUTER_IP, RTE_MTR_COLOR_IN_PROTO_INNER_IP</p>

<p>When non-NULL: it points to a pre-allocated and pre-populated table with exactly 64 elements providing the input color for each value of the IPv4/IPv6 Differentiated Services Code Point (DSCP) input packet field.</p>

<p>When NULL: it is equivalent to setting this parameter to an all-green populated table (i.e. table with all the 64 elements set to green color). The color blind mode is configured by setting <i>use_prev_mtr_color</i> to 0 and <i>dscp_table</i> to either NULL or to an all-green populated table.</p>

<p>When <i>use_prev_mtr_color</i> is non-zero value or when <i>dscp_table</i> contains at least one yellow or red color element, then the color aware mode is configured.</p>

<p><b>See also</b></p>
<p>enum rte_mtr_color_in_protocol::RTE_MTR_COLOR_IN_PROTO_OUTER_IP</p>
<p>enum rte_mtr_color_in_protocol::RTE_MTR_COLOR_IN_PROTO_INNER_IP</p>

<p>struct rte_mtr_params::input_color_proto_mask</p> <p>Definition at line <b>304</b> of file <b>rte_mtr.h</b>.</p> <h3>enum <b>rte_color</b>* vlan_table</h3>
<p>Meter input color based on VLAN DEI(1bit), PCP(3 bits) protocol fields.</p>

<p>Valid when <i>input_color_proto_mask</i> set to any of the following RTE_MTR_COLOR_IN_PROTO_OUTER_VLAN, RTE_MTR_COLOR_IN_PROTO_INNER_VLAN</p>

<p>When non-NULL: it points to a pre-allocated and pre-populated table with exactly 16 elements providing the input color for each value of the DEI(1bit), PCP(3 bits) input packet field.</p>

<p>When NULL: it is equivalent to setting this parameter to an all-green populated table (i.e. table with all the 16 elements set to green color). The color blind mode is configured by setting <i>use_prev_mtr_color</i> to 0 and <i>vlan_table</i> to either NULL or to an all-green populated table.</p>

<p>When <i>use_prev_mtr_color</i> is non-zero value or when <i>vlan_table</i> contains at least one yellow or red color element, then the color aware mode is configured.</p>

<p><b>See also</b></p>
<p>enum rte_mtr_color_in_protocol::RTE_MTR_COLOR_IN_PROTO_OUTER_VLAN</p>
<p>enum rte_mtr_color_in_protocol::RTE_MTR_COLOR_IN_PROTO_INNER_VLAN</p>

<p>struct rte_mtr_params::input_color_proto_mask</p> <p>Definition at line <b>330</b> of file <b>rte_mtr.h</b>.</p> <h3>int meter_enable</h3>
<p>Non-zero to enable the meter, zero to disable the meter at the time of MTR object creation. Ignored when the meter profile indicated by <i>meter_profile_id</i> is set to NONE.</p>
<p><b>See also</b></p>
<p><b>rte_mtr_meter_disable()</b></p>
<p>Definition at line <b>336</b> of file <b>rte_mtr.h</b>.</p> <h3>uint64_t stats_mask</h3>
<p>Set of stats counters to be enabled.</p>
<p><b>See also</b></p>
<p>enum <b>rte_mtr_stats_type</b></p>
<p>Definition at line <b>341</b> of file <b>rte_mtr.h</b>.</p> <h3>uint32_t meter_policy_id</h3>
<p>Meter policy ID.</p>
<p><b>See also</b></p>
<p><b>rte_mtr_meter_policy_add()</b></p>
<p>Definition at line <b>344</b> of file <b>rte_mtr.h</b>.</p> <h3>enum <b>rte_color</b> default_input_color</h3>
<p>Input color to be set for the input packet when none of the enabled input color methods is applicable to the input packet. Ignored when this when <i>input_color_proto_mask</i> set to zero.</p>
<p>Definition at line <b>350</b> of file <b>rte_mtr.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
