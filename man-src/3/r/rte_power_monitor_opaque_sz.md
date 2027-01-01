---
title: "RTE_POWER_MONITOR_OPAQUE_SZ(3)"
name: "rte_power_monitor_opaque_sz"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_power_monitor_opaque_sz/"
description: "rte_power_intrinsics.h"
---

<p>rte_power_intrinsics.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;inttypes.h&gt;
#include &lt;rte_spinlock.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_POWER_MONITOR_OPAQUE_SZ 4</code></pre><h3>Typedefs</h3><pre><code>typedef int(* rte_power_monitor_clb_t) (const uint64_t val, const uint64_t opaque[RTE_POWER_MONITOR_OPAQUE_SZ])</code></pre><h3>Functions</h3><pre><code>int rte_power_monitor (const struct rte_power_monitor_cond *pmc, const uint64_t tsc_timestamp)
int rte_power_monitor_wakeup (const unsigned int lcore_id)
int rte_power_pause (const uint64_t tsc_timestamp)
int rte_power_monitor_multi (const struct rte_power_monitor_cond pmc[], const uint32_t num, const uint64_t tsc_timestamp)</code></pre><h2>Detailed Description</h2>
<p>Advanced power management operations.</p>

<p>This file define APIs for advanced power management, which are architecture-dependent.</p>
<p>Definition in file <b>rte_power_intrinsics.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_POWER_MONITOR_OPAQUE_SZ 4</h3>
<p>Size of the opaque data in monitor condition</p>
<p>Definition at line <b>25</b> of file <b>rte_power_intrinsics.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rte_power_monitor_clb_t) (const uint64_t val, const uint64_t opaque[<b>RTE_POWER_MONITOR_OPAQUE_SZ</b>])</h3>
<p>Callback definition for monitoring conditions. Callbacks with this signature will be used by <b>rte_power_monitor()</b><b> to check if the entering of power optimized state should be aborted.</b></p>

<p><b>Parameters</b></p>
<p><i>val</i> The value read from memory.
<br/>
<i>opaque</i> Callback-specific data.</p>
<p><b>Returns</b></p>
<p>0 if entering of power optimized state should proceed -1 if entering of power optimized state should be aborted</p>
<p>Definition at line <b>41</b> of file <b>rte_power_intrinsics.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_power_monitor (const struct rte_power_monitor_cond * pmc, const uint64_t tsc_timestamp)</h3>
<p>Monitor specific address for changes. This will cause the CPU to enter an architecture-defined optimized power state until either the specified memory address is written to, a certain TSC timestamp is reached, or other reasons cause the CPU to wake up.</p>

<p>Additionally, an expected value (pmc-&gt;val), mask (pmc-&gt;mask), and data size (pmc-&gt;size) are provided in the pmc power monitoring condition. If the mask is non-zero, the current value pointed to by the pmc-&gt;addr pointer will be read and compared against the expected value, and if they match, the entering of optimized power state will be aborted. This is intended to prevent the CPU from entering optimized power state and waiting on a write that has already happened by the time this API is called.</p>

<p><b>Warning</b></p>
<p>It is responsibility of the user to check if this function is supported at runtime using <b>rte_cpu_get_intrinsics_support()</b><b> API call.</b></p>
<p><b>Parameters</b></p>
<p><i>pmc</i> The monitoring condition structure.
<br/>
<i>tsc_timestamp</i> Maximum TSC timestamp to wait for. Note that the wait behavior is architecture-dependent.</p>
<p><b>Returns</b></p>
<p>0 on success -EINVAL on invalid parameters -ENOTSUP if unsupported</p> <h3>int rte_power_monitor_wakeup (const unsigned int lcore_id)</h3>
<p>Wake up a specific lcore that is in a power optimized state and is monitoring an address.</p>

<p><b>Note</b></p>
<p>It is safe to call this function if the lcore in question is not sleeping. The function will have no effect.</p>
<p>This function will <i>not</i> wake up a core that is in a power optimized state due to calling <b>rte_power_pause</b><b>.</b></p> <p><b>Parameters</b></p>
<p><i>lcore_id</i> Lcore ID of a sleeping thread.</p> <h3>int rte_power_pause (const uint64_t tsc_timestamp)</h3>
<p>Enter an architecture-defined optimized power state until a certain TSC timestamp is reached.</p>

<p><b>Warning</b></p>
<p>It is responsibility of the user to check if this function is supported at runtime using <b>rte_cpu_get_intrinsics_support()</b><b> API call.</b></p>
<p><b>Parameters</b></p>
<p><i>tsc_timestamp</i> Maximum TSC timestamp to wait for. Note that the wait behavior is architecture-dependent.</p>
<p><b>Returns</b></p>
<p>0 on success -EINVAL on invalid parameters -ENOTSUP if unsupported</p> <h3>int rte_power_monitor_multi (const struct rte_power_monitor_cond pmc[], const uint32_t num, const uint64_t tsc_timestamp)</h3>
<p>Monitor a set of addresses for changes. This will cause the CPU to enter an architecture-defined optimized power state until either one of the specified memory addresses is written to, a certain TSC timestamp is reached, or other reasons cause the CPU to wake up.</p>

<p>Additionally, expected 64-bit values and 64-bit masks are provided. If mask is non-zero, the current value pointed to by the p pointer will be checked against the expected value, and if they do not match, the entering of optimized power state may be aborted.</p>

<p><b>Warning</b></p>
<p>It is responsibility of the user to check if this function is supported at runtime using <b>rte_cpu_get_intrinsics_support()</b><b> API call. Failing to do so may result in an illegal CPU instruction error.</b></p>
<p><b>Parameters</b></p>
<p><i>pmc</i> An array of monitoring condition structures.
<br/>
<i>num</i> Length of the pmc array.
<br/>
<i>tsc_timestamp</i> Maximum TSC timestamp to wait for. Note that the wait behavior is architecture-dependent.</p>
<p><b>Returns</b></p>
<p>0 on success -EINVAL on invalid parameters -ENOTSUP if unsupported</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
