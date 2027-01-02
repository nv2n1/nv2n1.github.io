---
title: "starpu_fxt_data_trace(1)"
name: "starpu_fxt_data_trace"
section: "1"
letter: "s"
url: "/docs/linux/man/1-starpu_fxt_data_trace/"
description: "starpu_fxt_data_trace – Print data trace from raw StarPU FxT trace"
---

<p>starpu_fxt_data_trace – Print data trace from raw StarPU FxT trace</p> <h2>SYNOPSIS</h2>
<pre><code>starpu_fxt_data_trace [ options ] &lt;filename&gt; [&lt;codelet1&gt; &lt;codelet2&gt; .... &lt;codeletn&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Get statistics about tasks lengths and data size</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p><b>-d</b> directory where to save output files (by default current directory)</p>
<dl> 
<dt>filename</dt> 
<dd>specify the FxT trace input file.</dd> 
<dt>codeletX</dt> 
<dd>specify the codelet name to profile (by default, all codelets are profiled)</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;starpu-devel@inria.fr&gt;.</p>
