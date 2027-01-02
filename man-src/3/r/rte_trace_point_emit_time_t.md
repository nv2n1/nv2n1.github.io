---
title: "rte_trace_point_emit_time_t(3)"
name: "rte_trace_point_emit_time_t"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_trace_point_emit_time_t/"
description: "rte_trace_point.h"
---

<p>rte_trace_point.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;
#include &lt;stdio.h&gt;
#include &lt;time.h&gt;
#include &lt;rte_branch_prediction.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_cycles.h&gt;
#include &lt;rte_per_lcore.h&gt;
#include &lt;rte_stdatomic.h&gt;
#include &lt;rte_string_fns.h&gt;
#include &lt;rte_trace.h&gt;
#include &lt;rte_uuid.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_TRACE_POINT_ARGS
#define RTE_TRACE_POINT(tp, args, ...)
#define RTE_TRACE_POINT_FP(tp, args, ...)
#define RTE_TRACE_POINT_REGISTER(trace, name)
#define rte_trace_point_emit_u64(val)
#define rte_trace_point_emit_i64(val)
#define rte_trace_point_emit_u32(val)
#define rte_trace_point_emit_i32(val)
#define rte_trace_point_emit_u16(val)
#define rte_trace_point_emit_i16(val)
#define rte_trace_point_emit_u8(val)
#define rte_trace_point_emit_i8(val)
#define rte_trace_point_emit_int(val)
#define rte_trace_point_emit_long(val)
#define rte_trace_point_emit_size_t(val)
#define rte_trace_point_emit_float(val)
#define rte_trace_point_emit_double(val)
#define rte_trace_point_emit_ptr(val)
#define rte_trace_point_emit_string(val)
#define rte_trace_point_emit_time_t(val)
#define rte_trace_point_emit_blob(val, len)
#define RTE_TRACE_BLOB_LEN_MAX 64</code></pre><h3>Functions</h3><pre><code>typedef (uint64_t) rte_trace_point_t
__rte_experimental int rte_trace_point_enable (rte_trace_point_t *tp)
__rte_experimental int rte_trace_point_disable (rte_trace_point_t *tp)
__rte_experimental bool rte_trace_point_is_enabled (rte_trace_point_t *tp)
__rte_experimental rte_trace_point_t * rte_trace_point_lookup (const char *name)</code></pre><h2>Detailed Description</h2>
<p>RTE Tracepoint API</p>

<p>This file provides the tracepoint API to RTE applications.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>Definition in file <b>rte_trace_point.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_TRACE_POINT_ARGS</h3>
<p>Macro to define the tracepoint arguments in RTE_TRACE_POINT macro.</p>

<p><b>See also</b></p>
<p><b>RTE_TRACE_POINT</b>, <b>RTE_TRACE_POINT_FP</b></p>
<p>Definition at line <b>47</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define RTE_TRACE_POINT( tp, args, ...)</h3>
<p><b>Value:</b></p>
<pre>    __RTE_TRACE_POINT(generic, tp, args, __VA_ARGS__)</pre>

<p>Create a tracepoint.</p>

<p>A tracepoint is defined by specifying:</p>
<ul> <li>its input arguments: they are the C function style parameters to define the arguments of tracepoint function. These input arguments are embedded using the RTE_TRACE_POINT_ARGS macro.</li> <li>its output event fields: they are the sources of event fields that form the payload of any event that the execution of the tracepoint macro emits for this particular tracepoint. The application uses rte_trace_point_emit_* macros to emit the output event fields.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>tp</i> Tracepoint object. Before using the tracepoint, an application needs to define the tracepoint using RTE_TRACE_POINT_REGISTER macro.
<br/>
<i>args</i> C function style input arguments to define the arguments to tracepoint function.
<br/>
<i>...</i> Define the payload of trace function. The payload will be formed using rte_trace_point_emit_* macros. Use &quot;;&quot; delimiter between two payloads.</p>
<p><b>See also</b></p>
<p><b>RTE_TRACE_POINT_ARGS</b>, <b>RTE_TRACE_POINT_REGISTER</b>, rte_trace_point_emit_*</p>
<p>Definition at line <b>85</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define RTE_TRACE_POINT_FP( tp, args, ...)</h3>
<p><b>Value:</b></p>
<pre>    __RTE_TRACE_POINT(fp, tp, args, __VA_ARGS__)</pre>

<p>Create a tracepoint for fast path.</p>

<p>Similar to RTE_TRACE_POINT, except that it is removed at compilation time unless the RTE_ENABLE_TRACE_FP configuration parameter is set.</p>

<p><b>Parameters</b></p>
<p><i>tp</i> Tracepoint object. Before using the tracepoint, an application needs to define the tracepoint using RTE_TRACE_POINT_REGISTER macro.
<br/>
<i>args</i> C function style input arguments to define the arguments to tracepoint. function.
<br/>
<i>...</i> Define the payload of trace function. The payload will be formed using rte_trace_point_emit_* macros, Use &quot;;&quot; delimiter between two payloads.</p>
<p><b>See also</b></p>
<p><b>RTE_TRACE_POINT</b></p>
<p>Definition at line <b>106</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define RTE_TRACE_POINT_REGISTER( trace, name)</h3>
<p>Register a tracepoint.</p>

<p><b>Parameters</b></p>
<p><i>trace</i> The tracepoint object created using RTE_TRACE_POINT_REGISTER.
<br/>
<i>name</i> The name of the tracepoint object.</p>
<p><b>Returns</b></p> <ul> <li>0: Successfully registered the tracepoint.</li> <li>&lt;0: Failure to register the tracepoint.</li>
</ul> <p>Definition at line <b>122</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define rte_trace_point_emit_u64( val)</h3>
<p>Tracepoint function payload for uint64_t datatype</p>
<p>Definition at line <b>125</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define rte_trace_point_emit_i64( val)</h3>
<p>Tracepoint function payload for int64_t datatype</p>
<p>Definition at line <b>127</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define rte_trace_point_emit_u32( val)</h3>
<p>Tracepoint function payload for uint32_t datatype</p>
<p>Definition at line <b>129</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define rte_trace_point_emit_i32( val)</h3>
<p>Tracepoint function payload for int32_t datatype</p>
<p>Definition at line <b>131</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define rte_trace_point_emit_u16( val)</h3>
<p>Tracepoint function payload for uint16_t datatype</p>
<p>Definition at line <b>133</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define rte_trace_point_emit_i16( val)</h3>
<p>Tracepoint function payload for int16_t datatype</p>
<p>Definition at line <b>135</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define rte_trace_point_emit_u8( val)</h3>
<p>Tracepoint function payload for uint8_t datatype</p>
<p>Definition at line <b>137</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define rte_trace_point_emit_i8( val)</h3>
<p>Tracepoint function payload for int8_t datatype</p>
<p>Definition at line <b>139</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define rte_trace_point_emit_int( val)</h3>
<p>Tracepoint function payload for int datatype</p>
<p>Definition at line <b>141</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define rte_trace_point_emit_long( val)</h3>
<p>Tracepoint function payload for long datatype</p>
<p>Definition at line <b>143</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define rte_trace_point_emit_size_t( val)</h3>
<p>Tracepoint function payload for size_t datatype</p>
<p>Definition at line <b>145</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define rte_trace_point_emit_float( val)</h3>
<p>Tracepoint function payload for float datatype</p>
<p>Definition at line <b>147</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define rte_trace_point_emit_double( val)</h3>
<p>Tracepoint function payload for double datatype</p>
<p>Definition at line <b>149</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define rte_trace_point_emit_ptr( val)</h3>
<p>Tracepoint function payload for pointer datatype</p>
<p>Definition at line <b>151</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define rte_trace_point_emit_string( val)</h3>
<p>Tracepoint function payload for string datatype</p>
<p>Definition at line <b>153</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define rte_trace_point_emit_time_t( val)</h3>
<p>Tracepoint function payload for time_t datatype</p>
<p>Definition at line <b>155</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define rte_trace_point_emit_blob( val, len)</h3>
<p>Tracepoint function to capture a blob.</p>

<p><b>Parameters</b></p>
<p><i>val</i> Pointer to the array to be captured.
<br/>
<i>len</i> Length to be captured. The maximum supported length is RTE_TRACE_BLOB_LEN_MAX bytes.</p>
<p>Definition at line <b>165</b> of file <b>rte_trace_point.h</b>.</p> <h3>#define RTE_TRACE_BLOB_LEN_MAX 64</h3>
<p>Macro to define maximum emit length of blob.</p>
<p>Definition at line <b>175</b> of file <b>rte_trace_point.h</b>.</p> <h2>Function Documentation</h2> <h3>typedef (uint64_t )</h3>
<p>The tracepoint object.</p> <h3>__rte_experimental int rte_trace_point_enable (rte_trace_point_t * tp)</h3>
<p>Enable recording events of the given tracepoint in the trace buffer.</p>

<p><b>Parameters</b></p>
<p><i>tp</i> The tracepoint object to enable.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>(-ERANGE): Trace object is not registered.</li>
</ul> <h3>__rte_experimental int rte_trace_point_disable (rte_trace_point_t * tp)</h3>
<p>Disable recording events of the given tracepoint in the trace buffer.</p>

<p><b>Parameters</b></p>
<p><i>tp</i> The tracepoint object to disable.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>(-ERANGE): Trace object is not registered.</li>
</ul> <h3>__rte_experimental bool rte_trace_point_is_enabled (rte_trace_point_t * tp)</h3>
<p>Test if recording events from the given tracepoint is enabled.</p>

<p><b>Parameters</b></p>
<p><i>tp</i> The tracepoint object.</p>
<p><b>Returns</b></p>
<p>true if tracepoint is enabled, false otherwise.</p> <h3>__rte_experimental rte_trace_point_t * rte_trace_point_lookup (const char * name)</h3>
<p>Lookup a tracepoint object from its name.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the tracepoint.</p>
<p><b>Returns</b></p>
<p>The tracepoint object or NULL if not found.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
