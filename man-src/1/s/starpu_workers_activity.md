---
title: "starpu_workers_activity(1)"
name: "starpu_workers_activity"
section: "1"
letter: "s"
url: "/docs/linux/man/1-starpu_workers_activity/"
description: "starpu_workers_activity – Display StarPU workers activity"
---

<p>starpu_workers_activity – Display StarPU workers activity</p> <h2>DESCRIPTION</h2>
<p>Offline tool to display the activity of the workers during the execution.</p>
<dl> 
 
<dd>The starpu_fxt_tool utility now generates a file named 'activity.data' which can be processed by this script to generate a plot named activity.eps</dd> 
 
<dd>Typical usage:</dd> 
 
<dd>./starpu_fxt_tool <b>-i</b> <i>/tmp/prof_file_foo</i> &amp;&amp; ./starpu_workers_activity activity.data</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-d</b> directory</dt> 
<dd>where to save output files, by default current directory</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;starpu-devel@inria.fr&gt;</p>
