---
title: "starpu_fxt_tool(1)"
name: "starpu_fxt_tool"
section: "1"
letter: "s"
url: "/docs/linux/man/1-starpu_fxt_tool/"
description: "starpu_fxt_tool – Convert raw StarPU FxT trace to various traces"
---

<p>starpu_fxt_tool – Convert raw StarPU FxT trace to various traces</p> <h2>SYNOPSIS</h2>
<pre><code>starpu_fxt_tool [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>Generate a trace in the Paje format</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b> &lt;input file[s]&gt;</dt> 
<dd>specify the input file[s]. Several files can be provided, or the option specified several times for MPI execution case</dd> 
<dt><b>-o</b> &lt;output file&gt;</dt> 
<dd>specify the paje output filename</dd> 
<dt><b>-d</b> &lt;directory&gt;</dt> 
<dd>specify the directory in which to save files</dd> 
<dt><b>-c</b></dt> 
<dd>use a different colour for every type of task</dd> 
<dt><b>-no-events</b></dt> 
<dd>do not show events</dd> 
<dt><b>-no-counter</b></dt> 
<dd>do not show scheduler counters</dd> 
<dt><b>-no-bus</b></dt> 
<dd>do not show PCI bus transfers</dd> 
<dt><b>-no-flops</b></dt> 
<dd>do not show flops</dd> 
<dt><b>-no-smooth</b></dt> 
<dd>avoid smoothing values for gflops etc.</dd> 
<dt><b>-no-acquire</b></dt> 
<dd>do not show application data acquisitions tasks in DAG</dd> 
<dt><b>-label-deps</b></dt> 
<dd>add label on dependencies.</dd> 
<dt><b>-memory-states</b></dt> 
<dd>show detailed memory states of handles</dd> 
<dt><b>-internal</b></dt> 
<dd>show StarPU-internal tasks in DAG</dd> 
<dt><b>-number-events</b></dt> 
<dd>generate a file counting FxT events by type</dd> 
<dt><b>-use-task-color</b></dt> 
<dd>propagate the specified task color to the contexts</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;starpu-devel@inria.fr&gt;.</p>
