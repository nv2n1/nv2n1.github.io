---
title: "rte_cpu_intrinsics(3)"
name: "rte_cpu_intrinsics"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_cpu_intrinsics/"
description: "rte_cpu_intrinsics"
---

<p>rte_cpu_intrinsics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_cpuflags.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t power_monitor: 1 uint32_t power_pause: 1 uint32_t power_monitor_multi: 1</p><h2>Detailed Description</h2>
<p>Structure used to describe platform-specific intrinsics that may or may not be supported at runtime.</p>
<p>Definition at line <b>26</b> of file <b>rte_cpuflags.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t power_monitor</h3>
<p>indicates support for rte_power_monitor function</p>
<p>Definition at line <b>27</b> of file <b>rte_cpuflags.h</b>.</p> <h3>uint32_t power_pause</h3>
<p>indicates support for rte_power_pause function</p>
<p>Definition at line <b>29</b> of file <b>rte_cpuflags.h</b>.</p> <h3>uint32_t power_monitor_multi</h3>
<p>indicates support for rte_power_monitor_multi function</p>
<p>Definition at line <b>31</b> of file <b>rte_cpuflags.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
