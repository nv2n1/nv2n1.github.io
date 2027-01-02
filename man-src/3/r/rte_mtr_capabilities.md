---
title: "rte_mtr_capabilities(3)"
name: "rte_mtr_capabilities"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mtr_capabilities/"
description: "rte_mtr_capabilities"
---

<p>rte_mtr_capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mtr.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t n_max uint32_t n_shared_max int identical int shared_identical uint32_t shared_n_flows_per_mtr_max uint32_t chaining_n_mtrs_per_flow_max int chaining_use_prev_mtr_color_supported int chaining_use_prev_mtr_color_enforced uint32_t meter_srtcm_rfc2697_n_max uint32_t meter_trtcm_rfc2698_n_max uint32_t meter_trtcm_rfc4115_n_max uint64_t meter_rate_max uint64_t meter_policy_n_max int color_aware_srtcm_rfc2697_supported int color_aware_trtcm_rfc2698_supported int color_aware_trtcm_rfc4115_supported int srtcm_rfc2697_byte_mode_supported int srtcm_rfc2697_packet_mode_supported int trtcm_rfc2698_byte_mode_supported int trtcm_rfc2698_packet_mode_supported int trtcm_rfc4115_byte_mode_supported int trtcm_rfc4115_packet_mode_supported uint64_t stats_mask uint64_t input_color_proto_mask int separate_input_color_table_per_port</p><h2>Detailed Description</h2>
<p>MTR capabilities</p>
<p>Definition at line <b>356</b> of file <b>rte_mtr.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t n_max</h3>
<p>Maximum number of MTR objects.</p>
<p>Definition at line <b>358</b> of file <b>rte_mtr.h</b>.</p> <h3>uint32_t n_shared_max</h3>
<p>Maximum number of MTR objects that can be shared by multiple flows. The value of zero indicates that shared MTR objects are not supported. The maximum value is <i>n_max</i>.</p>
<p>Definition at line <b>364</b> of file <b>rte_mtr.h</b>.</p> <h3>int identical</h3>
<p>When non-zero, this flag indicates that all the MTR objects that cannot be shared by multiple flows have identical capability set.</p>
<p>Definition at line <b>369</b> of file <b>rte_mtr.h</b>.</p> <h3>int shared_identical</h3>
<p>When non-zero, this flag indicates that all the MTR objects that can be shared by multiple flows have identical capability set.</p>
<p>Definition at line <b>374</b> of file <b>rte_mtr.h</b>.</p> <h3>uint32_t shared_n_flows_per_mtr_max</h3>
<p>Maximum number of flows that can share the same MTR object. The value of zero is invalid. The value of 1 means that shared MTR objects not supported.</p>
<p>Definition at line <b>380</b> of file <b>rte_mtr.h</b>.</p> <h3>uint32_t chaining_n_mtrs_per_flow_max</h3>
<p>Maximum number of MTR objects that can be part of the same flow. The value of zero is invalid. The value of 1 indicates that MTR object chaining is not supported. The maximum value is <i>n_max</i>.</p>
<p>Definition at line <b>386</b> of file <b>rte_mtr.h</b>.</p> <h3>int chaining_use_prev_mtr_color_supported</h3>
<p>When non-zero, it indicates that the packet color identified by one MTR object can be used as the packet input color by any subsequent MTR object from the same flow. When zero, it indicates that the color determined by one MTR object is always ignored by any subsequent MTR object from the same flow. Only valid when MTR chaining is supported, i.e. <i>chaining_n_mtrs_per_flow_max</i> is greater than 1. When non-zero, it also means that the color aware mode is supported by at least one metering algorithm.</p>
<p>Definition at line <b>398</b> of file <b>rte_mtr.h</b>.</p> <h3>int chaining_use_prev_mtr_color_enforced</h3>
<p>When non-zero, it indicates that the packet color identified by one MTR object is always used as the packet input color by any subsequent MTR object that is part of the same flow. When zero, it indicates that whether the color determined by one MTR object is either ignored or used as the packet input color by any subsequent MTR object from the same flow is individually configurable for each MTR object. Only valid when <i>chaining_use_prev_mtr_color_supported</i> is non-zero.</p>
<p>Definition at line <b>409</b> of file <b>rte_mtr.h</b>.</p> <h3>uint32_t meter_srtcm_rfc2697_n_max</h3>
<p>Maximum number of MTR objects that can have their meter configured to run the srTCM RFC 2697 algorithm. The value of 0 indicates this metering algorithm is not supported. The maximum value is <i>n_max</i>.</p>
<p>Definition at line <b>415</b> of file <b>rte_mtr.h</b>.</p> <h3>uint32_t meter_trtcm_rfc2698_n_max</h3>
<p>Maximum number of MTR objects that can have their meter configured to run the trTCM RFC 2698 algorithm. The value of 0 indicates this metering algorithm is not supported. The maximum value is <i>n_max</i>.</p>
<p>Definition at line <b>421</b> of file <b>rte_mtr.h</b>.</p> <h3>uint32_t meter_trtcm_rfc4115_n_max</h3>
<p>Maximum number of MTR objects that can have their meter configured to run the trTCM RFC 4115 algorithm. The value of 0 indicates this metering algorithm is not supported. The maximum value is <i>n_max</i>.</p>
<p>Definition at line <b>427</b> of file <b>rte_mtr.h</b>.</p> <h3>uint64_t meter_rate_max</h3>
<p>Maximum traffic rate that can be metered by a single MTR object. For srTCM RFC 2697, this is the maximum CIR rate. For trTCM RFC 2698, this is the maximum PIR rate. For trTCM RFC 4115, this is the maximum value for the sum of PIR and EIR rates.</p>
<p>Definition at line <b>434</b> of file <b>rte_mtr.h</b>.</p> <h3>uint64_t meter_policy_n_max</h3>
<p>Maximum number of policy objects that can have. The value of 0 is invalid. Policy must be supported for meter. The maximum value is <i>n_max</i>.</p>
<p>Definition at line <b>441</b> of file <b>rte_mtr.h</b>.</p> <h3>int color_aware_srtcm_rfc2697_supported</h3>
<p>When non-zero, it indicates that color aware mode is supported for the srTCM RFC 2697 metering algorithm.</p>
<p>Definition at line <b>447</b> of file <b>rte_mtr.h</b>.</p> <h3>int color_aware_trtcm_rfc2698_supported</h3>
<p>When non-zero, it indicates that color aware mode is supported for the trTCM RFC 2698 metering algorithm.</p>
<p>Definition at line <b>453</b> of file <b>rte_mtr.h</b>.</p> <h3>int color_aware_trtcm_rfc4115_supported</h3>
<p>When non-zero, it indicates that color aware mode is supported for the trTCM RFC 4115 metering algorithm.</p>
<p>Definition at line <b>459</b> of file <b>rte_mtr.h</b>.</p> <h3>int srtcm_rfc2697_byte_mode_supported</h3>
<p>srTCM rfc2697 byte mode supported. When non-zero, it indicates that byte mode is supported for the srTCM RFC 2697 metering algorithm.</p>
<p>Definition at line <b>466</b> of file <b>rte_mtr.h</b>.</p> <h3>int srtcm_rfc2697_packet_mode_supported</h3>
<p>srTCM rfc2697 packet mode supported. When non-zero, it indicates that packet mode is supported for the srTCM RFC 2697 metering algorithm.</p>
<p>Definition at line <b>473</b> of file <b>rte_mtr.h</b>.</p> <h3>int trtcm_rfc2698_byte_mode_supported</h3>
<p>trTCM rfc2698 byte mode supported. When non-zero, it indicates that byte mode is supported for the trTCM RFC 2698 metering algorithm.</p>
<p>Definition at line <b>480</b> of file <b>rte_mtr.h</b>.</p> <h3>int trtcm_rfc2698_packet_mode_supported</h3>
<p>trTCM rfc2698 packet mode supported. When non-zero, it indicates that packet mode is supported for the trTCM RFC 2698 metering algorithm.</p>
<p>Definition at line <b>487</b> of file <b>rte_mtr.h</b>.</p> <h3>int trtcm_rfc4115_byte_mode_supported</h3>
<p>trTCM rfc4115 byte mode supported. When non-zero, it indicates that byte mode is supported for the trTCM RFC 4115 metering algorithm.</p>
<p>Definition at line <b>494</b> of file <b>rte_mtr.h</b>.</p> <h3>int trtcm_rfc4115_packet_mode_supported</h3>
<p>trTCM rfc4115 packet mode supported. When non-zero, it indicates that packet mode is supported for the trTCM RFC 4115 metering algorithm.</p>
<p>Definition at line <b>501</b> of file <b>rte_mtr.h</b>.</p> <h3>uint64_t stats_mask</h3>
<p>Set of supported statistics counter types.</p>
<p><b>See also</b></p>
<p>enum <b>rte_mtr_stats_type</b></p>
<p>Definition at line <b>506</b> of file <b>rte_mtr.h</b>.</p> <h3>uint64_t input_color_proto_mask</h3>
<p>Set of supported input color protocol.</p>
<p><b>See also</b></p>
<p>enum <b>rte_mtr_color_in_protocol</b></p>
<p>Definition at line <b>511</b> of file <b>rte_mtr.h</b>.</p> <h3>int separate_input_color_table_per_port</h3>
<p>When non-zero, it indicates that driver supports separate input color table for given ethdev port.</p>
<p>Definition at line <b>516</b> of file <b>rte_mtr.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
