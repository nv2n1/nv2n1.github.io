---
title: "rte_mtr_meter_profile(3)"
name: "rte_mtr_meter_profile"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mtr_meter_profile/"
description: "rte_mtr_meter_profile"
---

<p>rte_mtr_meter_profile</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mtr.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_mtr_algorithm alg int packet_mode</p><h2>Detailed Description</h2>
<p>Meter profile</p>
<p>Definition at line <b>128</b> of file <b>rte_mtr.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_mtr_algorithm</b> alg</h3>
<p>Traffic metering algorithm.</p>
<p>Definition at line <b>130</b> of file <b>rte_mtr.h</b>.</p> <h3>uint64_t cir</h3>
<p>Committed Information Rate (CIR) (bytes per second or packets per second).</p>
<p>Definition at line <b>139</b> of file <b>rte_mtr.h</b>.</p> <h3>uint64_t cbs</h3>
<p>Committed Burst Size (CBS) (bytes or packets).</p>
<p>Definition at line <b>142</b> of file <b>rte_mtr.h</b>.</p> <h3>uint64_t ebs</h3>
<p>Excess Burst Size (EBS) (bytes or packets).</p>
<p>Definition at line <b>145</b> of file <b>rte_mtr.h</b>.</p> <h3>struct { ... } srtcm_rfc2697</h3>
<p>Items only valid when <i>alg</i> is set to srTCM - RFC 2697.</p> <h3>uint64_t pir</h3>
<p>Peak Information Rate (PIR) (bytes per second or packets per second).</p>
<p>Definition at line <b>160</b> of file <b>rte_mtr.h</b>.</p> <h3>uint64_t pbs</h3>
<p>Peak Burst Size (PBS) (bytes or packets).</p>
<p>Definition at line <b>166</b> of file <b>rte_mtr.h</b>.</p> <h3>struct { ... } trtcm_rfc2698</h3>
<p>Items only valid when <i>alg</i> is set to trTCM - RFC 2698.</p> <h3>uint64_t eir</h3>
<p>Excess Information Rate (EIR) (bytes per second or packets per second).</p>
<p>Definition at line <b>181</b> of file <b>rte_mtr.h</b>.</p> <h3>struct { ... } trtcm_rfc4115</h3>
<p>Items only valid when <i>alg</i> is set to trTCM - RFC 4115.</p> <h3>int packet_mode</h3>
<p>When zero, the byte mode is enabled for the current profile, so the <i>rate</i> and <i>size</i> fields are specified in bytes per second and bytes, respectively. When non-zero, the packet mode is enabled for the current profile, so the <i>rate</i> and <i>size</i> fields are specified in packets per second and packets, respectively.</p>
<p>Definition at line <b>199</b> of file <b>rte_mtr.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
