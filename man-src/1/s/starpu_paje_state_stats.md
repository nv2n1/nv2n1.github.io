---
title: "starpu_paje_state_stats(1)"
name: "starpu_paje_state_stats"
section: "1"
letter: "s"
url: "/docs/linux/man/1-starpu_paje_state_stats/"
description: "starpu_paje_state_stats – Print statistics from StarPU trace"
---

<p>starpu_paje_state_stats – Print statistics from StarPU trace</p> <h2>DESCRIPTION</h2>
<p>Give statistical analysis of the paje trace</p>
<p>./starpu_paje_state_stats [ options ] paje.trace [paje.trace2 ...]</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>To fix range x1:x2 (&quot;-1&quot; for infinity)</dd> 
<dt><b>-n</b></dt> 
<dd>To choose a certain state</dd> 
<dt><b>-v</b></dt> 
<dd>Print output to command line</dd> 
<dt><b>-h</b></dt> 
<dd>Show this message</dd>
</dl> <h2>EXAMPLES</h2>
<p>./starpu_paje_state_stats example.native.trace</p>
<p>./starpu_paje_state_stats -r 100:300 -n FetchingInput -v example.native.trace example.simgrid.trace</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;starpu-devel@inria.fr&gt;</p>
