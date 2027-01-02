---
title: "eztrace_avail(1)"
name: "eztrace_avail"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eztrace_avail/"
description: "eztrace_avail – print the list of available EZTrace modules"
---

<p>eztrace_avail – print the list of available EZTrace modules</p> <h2>SYNOPSIS</h2>
<pre><code>eztrace_avail [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Print the list of available EZTrace modules</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-v</dt> 
<dd>Select the verbose mode</dd> 
<dt>-h</dt> 
<dd>Display this help and exit</dd>
</dl> <h2>EXAMPLES</h2>
<p>$ eztrace_avail <br/> 3 stdio Module for stdio functions (read, write, select, poll, etc.) <br/> 2 pthread Module for PThread synchronization functions (mutex, semaphore, spinlock, etc.) <br/> 6 papi Module for PAPI Performance counters <br/> 1 omp Module for OpenMP parallel regions <br/> 4 mpi Module for MPI functions <br/> 5 memory Module for memory functions (malloc, free, etc.)</p> <h2>SEE ALSO</h2>
<p>eztrace(1), eztrace.preload(1), eztrace_cc(1), eztrace_avail(1)</p> <h2>REPORTING BUGS</h2>
<p>Report eztrace bugs to https://gitlab.com/eztrace/eztrace <br/> EZTrace home page: &lt;https://eztrace.gitlab.io/eztrace&gt;</p> <h2>AUTHOR</h2>
<p>Francois Trahay (francois.trahay@telecom-sudparis.eu)</p>
