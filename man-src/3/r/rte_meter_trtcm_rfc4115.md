---
title: "rte_meter_trtcm_rfc4115(3)"
name: "rte_meter_trtcm_rfc4115"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_meter_trtcm_rfc4115/"
description: "rte_meter_trtcm_rfc4115"
---

<p>rte_meter_trtcm_rfc4115</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_meter.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t time_tc uint64_t time_te uint64_t tc uint64_t te</p><h2>Detailed Description</h2>
<p>Internal data structure storing the trTCM RFC4115 run-time context per metered traffic flow.</p>
<p>Definition at line <b>384</b> of file <b>rte_meter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t time_tc</h3>
<p>Time of latest update of C token bucket</p>
<p>Definition at line <b>385</b> of file <b>rte_meter.h</b>.</p> <h3>uint64_t time_te</h3>
<p>Time of latest update of E token bucket</p>
<p>Definition at line <b>387</b> of file <b>rte_meter.h</b>.</p> <h3>uint64_t tc</h3>
<p>Number of bytes currently available in committed(C) token bucket</p>
<p>Definition at line <b>389</b> of file <b>rte_meter.h</b>.</p> <h3>uint64_t te</h3>
<p>Number of bytes currently available in the excess(E) token bucket</p>
<p>Definition at line <b>391</b> of file <b>rte_meter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
