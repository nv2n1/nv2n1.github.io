---
title: "rte_vhost_power_monitor_cond(3)"
name: "rte_vhost_power_monitor_cond"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_vhost_power_monitor_cond/"
description: "rte_vhost_power_monitor_cond"
---

<p>rte_vhost_power_monitor_cond</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_vhost.h&gt;</code></pre><h3>Data Fields</h3><p>volatile void * addr uint64_t val uint64_t mask uint8_t size</p><h2>Detailed Description</h2>
<p>Power monitor condition.</p>
<p>Definition at line <b>314</b> of file <b>rte_vhost.h</b>.</p> <h2>Field Documentation</h2> <h3>volatile void* addr</h3>
<p>&lt; Address to monitor for changes If the <b>mask</b><b> is non-zero, location pointed to by </b><b>addr</b><b> will be read and masked, then compared with this value.</b></p>
<p>Definition at line <b>316</b> of file <b>rte_vhost.h</b>.</p> <h3>uint64_t val</h3>
<p>64-bit mask to extract value read from <b>addr</b><b></b></p>
<p>Definition at line <b>321</b> of file <b>rte_vhost.h</b>.</p> <h3>uint64_t mask</h3>
<p>Data size (in bytes) that will be read from the monitored memory location (<b>addr</b><b>).</b></p>
<p>Definition at line <b>323</b> of file <b>rte_vhost.h</b>.</p> <h3>uint8_t size</h3>
<p>If 1, and masked value that read from 'addr' equals 'val', the driver should skip core sleep. If 0, and masked value that read from 'addr' does not equal 'val', the driver should skip core sleep.</p>
<p>Definition at line <b>327</b> of file <b>rte_vhost.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
