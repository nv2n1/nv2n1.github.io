---
title: "RTE_DECLARE_PER_LCORE(3)"
name: "rte_declare_per_lcore"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_declare_per_lcore/"
description: "rte_errno.h"
---

<p>rte_errno.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_per_lcore.h&gt;</code></pre><h3>Macros</h3><pre><code>#define rte_errno RTE_PER_LCORE(_rte_errno)
#define __ELASTERROR 1000</code></pre><h3>Enumerations</h3><p>enum { RTE_MIN_ERRNO = __ELASTERROR, E_RTE_SECONDARY, E_RTE_NO_CONFIG, RTE_MAX_ERRNO }</p><h3>Functions</h3><pre><code>RTE_DECLARE_PER_LCORE (int, _rte_errno)
const char * rte_strerror (int errnum)</code></pre><h2>Detailed Description</h2>
<p>API for error cause tracking</p>
<p>Definition in file <b>rte_errno.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define rte_errno <b>RTE_PER_LCORE</b>(_rte_errno)</h3>
<p>Error number value, stored per-thread, which can be queried after calls to certain functions to determine why those functions failed.</p>

<p>Uses standard values from errno.h wherever possible, with a small number of additional possible values for RTE-specific conditions.</p>
<p>Definition at line <b>29</b> of file <b>rte_errno.h</b>.</p> <h3>#define __ELASTERROR 1000</h3>
<p>Check if we have a defined value for the max system-defined errno values. if no max defined, start from 1000 to prevent overlap with standard values</p>
<p>Definition at line <b>49</b> of file <b>rte_errno.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>anonymous enum</h3>
<p>Error types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_MIN_ERRNO </i></b></dt> 
<dd>Start numbering above std errno vals</dd> 
<dt><b><i>E_RTE_SECONDARY </i></b></dt> 
<dd>Operation not allowed in secondary processes</dd> 
<dt><b><i>E_RTE_NO_CONFIG </i></b></dt> 
<dd>Missing rte_config</dd> 
<dt><b><i>RTE_MAX_ERRNO </i></b></dt> 
<dd>Max RTE error number</dd>
</dl>
<p>Definition at line <b>53</b> of file <b>rte_errno.h</b>.</p> <h2>Function Documentation</h2> <h3>RTE_DECLARE_PER_LCORE (int , _rte_errno )</h3>
<p>Per core error number.</p> <h3>const char * rte_strerror (int errnum)</h3>
<p>Function which returns a printable string describing a particular error code. For non-RTE-specific error codes, this function returns the value from the libc strerror function.</p>

<p><b>Parameters</b></p>
<p><i>errnum</i> The error number to be looked up - generally the value of rte_errno</p>
<p><b>Returns</b></p>
<p>A pointer to a thread-local string containing the text describing the error.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
