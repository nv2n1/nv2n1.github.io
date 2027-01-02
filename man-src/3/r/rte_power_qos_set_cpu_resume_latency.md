---
title: "rte_power_qos_set_cpu_resume_latency(3)"
name: "rte_power_qos_set_cpu_resume_latency"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_power_qos_set_cpu_resume_latency/"
description: "rte_power_qos.h"
---

<p>rte_power_qos.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_compat.h&gt;</code></pre><h3>Functions</h3><pre><code>__rte_experimental int rte_power_qos_set_cpu_resume_latency (uint16_t lcore_id, int latency)
__rte_experimental int rte_power_qos_get_cpu_resume_latency (uint16_t lcore_id)</code></pre><h2>Detailed Description</h2>
<p>PM QoS API.</p>

<p>The CPU-wide resume latency limit has a positive impact on this CPU's idle state selection in each cpuidle governor. Please see the PM QoS on CPU wide in the following link: https://www.kernel.org/doc/html/latest/admin-guide/abi-testing.html?highlight=pm_qos_resume_latency_us#abi-sys-devices-power-pm-qos-resume-latency-us</p>

<p>The deeper the idle state, the lower the power consumption, but the longer the resume time. Some services are latency sensitive and request a low resume time, like interrupt packet receiving mode.</p>

<p>In these case, per-CPU PM QoS API can be used to control this CPU's idle state selection and limit just enter the shallowest idle state to low the delay after sleep by setting strict resume latency (zero value).</p>
<p>Definition in file <b>rte_power_qos.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_power_qos_set_cpu_resume_latency (uint16_t lcore_id, int latency)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p><b>Parameters</b></p>
<p><i>lcore_id</i> target logical core id
<br/>
<i>latency</i> The latency should be greater than and equal to zero in microseconds unit.</p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative value is returned.</p> <h3>__rte_experimental int rte_power_qos_get_cpu_resume_latency (uint16_t lcore_id)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Get the current resume latency of this logical core. The default value in kernel is</p>
<p><b>See also</b></p>
<p>RTE_POWER_QOS_RESUME_LATENCY_NO_CONSTRAINT if don't set it.</p>
<p><b>Returns</b></p>
<p>Negative value on failure. &gt;= 0 means the actual resume latency limit on this core.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
