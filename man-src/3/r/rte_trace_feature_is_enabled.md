---
title: "rte_trace_feature_is_enabled(3)"
name: "rte_trace_feature_is_enabled"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_trace_feature_is_enabled/"
description: "rte_trace.h"
---

<p>rte_trace.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;
#include &lt;stdio.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_compat.h&gt;</code></pre><h3>Enumerations</h3><p>enum rte_trace_mode { RTE_TRACE_MODE_OVERWRITE, RTE_TRACE_MODE_DISCARD }</p><h3>Functions</h3><pre><code>__rte_experimental bool rte_trace_is_enabled (void)
static __rte_experimental __rte_always_inline bool rte_trace_feature_is_enabled (void)
__rte_experimental void rte_trace_mode_set (enum rte_trace_mode mode)
__rte_experimental enum rte_trace_mode rte_trace_mode_get (void)
__rte_experimental int rte_trace_pattern (const char *pattern, bool enable)
__rte_experimental int rte_trace_regexp (const char *regex, bool enable)
__rte_experimental int rte_trace_save (void)
__rte_experimental int rte_trace_metadata_dump (FILE *f)
__rte_experimental void rte_trace_dump (FILE *f)</code></pre><h2>Detailed Description</h2>
<p>RTE Trace API</p>

<p>This file provides the trace API to RTE applications.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>Definition in file <b>rte_trace.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_trace_mode</b></h3>
<p>Enumerate trace mode operation.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_TRACE_MODE_OVERWRITE </i></b></dt> 
<dd>In this mode, when no space is left in the trace buffer, the subsequent events overwrite the old events.</dd> 
<dt><b><i>RTE_TRACE_MODE_DISCARD </i></b></dt> 
<dd>In this mode, when no space is left in the trace buffer, the subsequent events shall not be recorded.</dd>
</dl>
<p>Definition at line <b>61</b> of file <b>rte_trace.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental bool rte_trace_is_enabled (void )</h3>
<p>Test if trace is enabled.</p>

<p><b>Returns</b></p>
<p>true if trace is enabled, false otherwise.</p> <h3>__rte_experimental <b>__rte_always_inline</b> bool rte_trace_feature_is_enabled (void ) [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Test if trace feature is enabled at compile time.</p>

<p><b>Returns</b></p>
<p>true if trace feature is enabled, false otherwise.</p>
<p>Definition at line <b>49</b> of file <b>rte_trace.h</b>.</p> <h3>__rte_experimental void rte_trace_mode_set (enum <b>rte_trace_mode</b> mode)</h3>
<p>Set the trace mode.</p>

<p><b>Parameters</b></p>
<p><i>mode</i> Trace mode.</p> <h3>__rte_experimental enum <b>rte_trace_mode</b> rte_trace_mode_get (void )</h3>
<p>Get the trace mode.</p>

<p><b>Returns</b></p>
<p>The current trace mode.</p> <h3>__rte_experimental int rte_trace_pattern (const char * pattern, bool enable)</h3>
<p>Enable/Disable a set of tracepoints based on globbing pattern.</p>

<p><b>Parameters</b></p>
<p><i>pattern</i> The globbing pattern identifying the tracepoint.
<br/>
<i>enable</i> true to enable tracepoint, false to disable the tracepoint, upon match.</p>
<p><b>Returns</b></p> <ul> <li>0: Success and no pattern match.</li> <li>1: Success and found pattern match.</li> <li>(-ERANGE): Tracepoint object is not registered.</li>
</ul> <h3>__rte_experimental int rte_trace_regexp (const char * regex, bool enable)</h3>
<p>Enable/Disable a set of tracepoints based on regular expression.</p>

<p><b>Parameters</b></p>
<p><i>regex</i> A regular expression identifying the tracepoint.
<br/>
<i>enable</i> true to enable tracepoint, false to disable the tracepoint, upon match.</p>
<p><b>Returns</b></p> <ul> <li>0: Success and no pattern match.</li> <li>1: Success and found pattern match.</li> <li>(-ERANGE): Tracepoint object is not registered.</li> <li>(-EINVAL): Invalid regular expression rule.</li>
</ul> <h3>__rte_experimental int rte_trace_save (void )</h3>
<p>Save the trace buffer to the trace directory.</p>

<p>By default, trace directory will be created at $HOME directory and this can be overridden by --trace-dir EAL parameter.</p>

<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>&lt;0 : Failure.</li>
</ul> <h3>__rte_experimental int rte_trace_metadata_dump (FILE * f)</h3>
<p>Dump the trace metadata to a file.</p>

<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>&lt;0 : Failure.</li>
</ul> <h3>__rte_experimental void rte_trace_dump (FILE * f)</h3>
<p>Dump the trace subsystem status to a file.</p>

<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
