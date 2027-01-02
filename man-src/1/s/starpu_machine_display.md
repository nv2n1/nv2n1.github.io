---
title: "starpu_machine_display(1)"
name: "starpu_machine_display"
section: "1"
letter: "s"
url: "/docs/linux/man/1-starpu_machine_display/"
description: "starpu_machine_display – Display machine StarPU information"
---

<p>starpu_machine_display – Display machine StarPU information</p> <h2>SYNOPSIS</h2>
<pre><code>starpu_machine_display [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>Show the processing units that StarPU can use, and the bandwidth and affinity measured between the memory nodes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>display the name of the files containing the information</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>force bus sampling and show measures</dd>
</dl>
<p><b>-w</b>, <b>--worker</b> &lt;type&gt; only show workers of the given type</p>
<dl> 
<dt><b>-c</b>, <b>--count</b></dt> 
<dd>only display the number of workers</dd> 
<dt><b>-n</b>, <b>--notopology</b></dt> 
<dd>do not display the bandwidth and affinity</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;starpu-devel@inria.fr&gt;.</p>
