---
title: "rte_meter_trtcm(3)"
name: "rte_meter_trtcm"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_meter_trtcm/"
description: "rte_meter_trtcm"
---

<p>rte_meter_trtcm</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_meter.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t time_tc uint64_t time_tp uint64_t tc uint64_t tp</p><h2>Detailed Description</h2>
<p>Internal data structure storing the trTCM run-time context per metered traffic flow.</p>
<p>Definition at line <b>354</b> of file <b>rte_meter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t time_tc</h3>
<p>Time of latest update of C token bucket</p>
<p>Definition at line <b>355</b> of file <b>rte_meter.h</b>.</p> <h3>uint64_t time_tp</h3>
<p>Time of latest update of P token bucket</p>
<p>Definition at line <b>357</b> of file <b>rte_meter.h</b>.</p> <h3>uint64_t tc</h3>
<p>Number of bytes currently available in committed(C) token bucket</p>
<p>Definition at line <b>359</b> of file <b>rte_meter.h</b>.</p> <h3>uint64_t tp</h3>
<p>Number of bytes currently available in the peak(P) token bucket</p>
<p>Definition at line <b>361</b> of file <b>rte_meter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
