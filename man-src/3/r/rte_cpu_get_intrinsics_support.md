---
title: "rte_cpu_get_intrinsics_support(3)"
name: "rte_cpu_get_intrinsics_support"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_cpu_get_intrinsics_support/"
description: "rte_cpuflags.h"
---

<p>rte_cpuflags.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include 'rte_common.h'
#include &lt;errno.h&gt;
#include &lt;rte_compat.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_cpu_intrinsics</p><h3>Functions</h3><pre><code>void rte_cpu_get_intrinsics_support (struct rte_cpu_intrinsics *intrinsics)
__extension__ const char * rte_cpu_get_flag_name (enum rte_cpu_flag_t feature)
__extension__ int rte_cpu_get_flag_enabled (enum rte_cpu_flag_t feature)
int rte_cpu_is_supported (void)
unsigned long rte_cpu_getauxval (unsigned long type)
int rte_cpu_strcmp_auxval (unsigned long type, const char *str)</code></pre><h2>Detailed Description</h2>
<p>Architecture specific API to determine available CPU features at runtime.</p>
<p>Definition in file <b>rte_cpuflags.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_cpu_get_intrinsics_support (struct <b>rte_cpu_intrinsics</b> * intrinsics)</h3>
<p>Check CPU support for various intrinsics at runtime.</p>

<p><b>Parameters</b></p>
<p><i>intrinsics</i> Pointer to a structure to be filled.</p> <h3>__extension__ const char * rte_cpu_get_flag_name (enum rte_cpu_flag_t feature)</h3>
<p>Get name of CPU flag</p>

<p><b>Parameters</b></p>
<p><i>feature</i> CPU flag ID</p>
<p><b>Returns</b></p>
<p>flag name NULL if flag ID is invalid</p> <h3>__extension__ int rte_cpu_get_flag_enabled (enum rte_cpu_flag_t feature)</h3>
<p>Function for checking a CPU flag availability</p>

<p><b>Parameters</b></p>
<p><i>feature</i> CPU flag to query CPU for</p>
<p><b>Returns</b></p>
<p>1 if flag is available 0 if flag is not available -ENOENT if flag is invalid</p> <h3>int rte_cpu_is_supported (void )</h3>
<p>This function checks that the currently used CPU supports the CPU features that were specified at compile time. It is called automatically within the EAL, so does not need to be used by applications. This version returns a result so that decisions may be made (for instance, graceful shutdowns).</p> <h3>unsigned long rte_cpu_getauxval (unsigned long type)</h3>
<p>This function attempts to retrieve a value from the auxiliary vector. If it is unsuccessful, the result will be 0, and errno will be set.</p>

<p><b>Returns</b></p>
<p>A value from the auxiliary vector. When the value is 0, check errno to determine if an error occurred.</p> <h3>int rte_cpu_strcmp_auxval (unsigned long type, const char * str)</h3>
<p>This function retrieves a value from the auxiliary vector, and compares it as a string against the value retrieved.</p>

<p><b>Returns</b></p>
<p>The result of calling strcmp() against the value retrieved from the auxiliary vector. When the value is 0 (meaning a match is found), check errno to determine if an error occurred.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
