---
title: "rte_delay_us_callback_register(3)"
name: "rte_delay_us_callback_register"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_delay_us_callback_register/"
description: "rte_cycles.h"
---

<p>rte_cycles.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_debug.h&gt;
#include &lt;rte_atomic.h&gt;</code></pre><h3>Functions</h3><pre><code>uint64_t rte_get_tsc_hz (void)
static uint64_t rte_get_tsc_cycles (void)
static uint64_t rte_get_timer_cycles (void)
static uint64_t rte_get_timer_hz (void)
static void rte_delay_ms (unsigned ms)
void rte_delay_us_block (unsigned int us)
void rte_delay_us_sleep (unsigned int us)
void rte_delay_us_callback_register (void(*userfunc)(unsigned int))</code></pre><h3>Variables</h3><pre><code>void(* rte_delay_us )(unsigned int us)</code></pre><h2>Detailed Description</h2>
<p>Simple Time Reference Functions (Cycles and HPET).</p>
<p>Definition in file <b>rte_cycles.h</b>.</p> <h2>Function Documentation</h2> <h3>uint64_t rte_get_tsc_hz (void )</h3>
<p>Get the measured frequency of the RDTSC counter</p>

<p><b>Returns</b></p>
<p>The TSC frequency for this lcore</p> <h3>uint64_t rte_get_tsc_cycles (void ) [inline], [static]</h3>
<p>Return the number of TSC cycles since boot</p>

<p><b>Returns</b></p>
<p>the number of cycles</p> <h3>uint64_t rte_get_timer_cycles (void ) [inline], [static]</h3>
<p>Get the number of cycles since boot from the default timer.</p>

<p><b>Returns</b></p>
<p>The number of cycles</p>
<p>Definition at line <b>97</b> of file <b>rte_cycles.h</b>.</p> <h3>uint64_t rte_get_timer_hz (void ) [inline], [static]</h3>
<p>Get the number of cycles in one second for the default timer.</p>

<p><b>Returns</b></p>
<p>The number of cycles in one second.</p>
<p>Definition at line <b>119</b> of file <b>rte_cycles.h</b>.</p> <h3>void rte_delay_ms (unsigned ms) [inline], [static]</h3>
<p>Wait at least ms milliseconds.</p>

<p><b>Parameters</b></p>
<p><i>ms</i> The number of milliseconds to wait.</p>
<p>Definition at line <b>151</b> of file <b>rte_cycles.h</b>.</p> <h3>void rte_delay_us_block (unsigned int us)</h3>
<p>Blocking delay function.</p>

<p><b>Parameters</b></p>
<p><i>us</i> Number of microseconds to wait.</p> <h3>void rte_delay_us_sleep (unsigned int us)</h3>
<p>Delay function that uses system sleep. Does not block the CPU core.</p>

<p><b>Parameters</b></p>
<p><i>us</i> Number of microseconds to wait.</p> <h3>void rte_delay_us_callback_register (void(* userfunc )(unsigned int))</h3>
<p>Replace rte_delay_us with user defined function.</p>

<p><b>Parameters</b></p>
<p><i>userfunc</i> User function which replaces rte_delay_us. rte_delay_us_block restores builtin block delay function.</p> <h2>Variable Documentation</h2> <h3>void(* rte_delay_us) (unsigned int us) (unsigned int us) [extern]</h3>
<p>Wait at least us microseconds. This function can be replaced with user-defined function.</p>
<p><b>See also</b></p>
<p><b>rte_delay_us_callback_register</b></p>
<p><b>Parameters</b></p>
<p><i>us</i> The number of microseconds to wait.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
