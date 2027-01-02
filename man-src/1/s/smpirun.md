---
title: "smpirun(1)"
name: "smpirun"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smpirun/"
description: "smpirun – Execute MPI programs in the SimGrid simulator"
---

<p>smpirun – Execute MPI programs in the SimGrid simulator</p> <h2>SYNOPSIS</h2>
<pre><code>smpirun [SMPI OPTIONS]… -platform &lt;platform.xml&gt; -hostfile &lt;hostfile&gt; program [SIMULATION OPTIONS] [PROGRAM OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>smpirun can run MPI programs that were compiled with smpicc on top of the simulator. Basically, it generates a deployment file from the provided hostfile (if needed), and launches the simulation with the right arguments. It is intended to be easy to use to regular MPI users.</p> <h2>MANDATORY PARAMETERS</h2>
<dl> 
<dt><b>-platform</b> &lt;platform.xml&gt;</dt> 
<dd>XML file describing the platform on which we want to deploy the program. Please refer to the <a href="https://simgrid.org/doc/latest/Tutorial_MPI_Applications.html#describing-your-platform">online documentation.</a></dd> 
<dt><b>-hostfile</b>, <b>-machinefile</b> &lt;hostfile&gt;</dt> 
<dd>Hostfile listing all the machines in use</dd>
</dl> <h2>SMPI OPTIONS</h2>
<p>The smpirun itself accepts some optional parameters, that are not to be mixed with the configuration options described in the next section.</p>

<dl> 
<dt><b>-help</b></dt> 
<dd>Print the usage and a summary of the available options.</dd> 
<dt><b>-keep-temps</b></dt> 
<dd>Do not remove the generated files after execution.</dd> 
<dt><b>-wrapper</b> &lt;command&gt;</dt> 
<dd>Use command to run the program (e.g. &quot;valgrind&quot;, &quot;gdb --args&quot;, &quot;rr record&quot;). You usually want to use the &quot;-foreground&quot; option as well in order to have a TTY.</dd> 
<dt><b>-gdb</b></dt> 
<dd>Run within GDB (equivalent to -wrapper &quot;gdb --args&quot; -keep-temps).</dd> 
<dt><b>-lldb</b></dt> 
<dd>Run within LLDB (equivalent to -wrapper &quot;lldb --&quot; -keep-temps).</dd> 
<dt><b>-vgdb</b></dt> 
<dd>Run within Valgrind+GDB (equivalent to -wrapper &quot;valgrind --vgdb=yes --vgdb-error=0&quot; -keep-temps).</dd> 
<dt><b>-foreground</b></dt> 
<dd>Run the child process in the foreground. This gives the child process access to the TTY.</dd> 
<dt><b>-map</b></dt> 
<dd>Display the machine on which each process rank is mapped.</dd> 
<dt><b>-np</b> &lt;numprocs&gt;</dt> 
<dd>Use that amount of processes. By default, there is the same number of processes as there are of hosts in the hostfile.</dd> 
<dt><b>-no-privatize</b></dt> 
<dd>Disable the privatization of global variables, that is activated by default. This should only be necessary if you use dynamic libraries, but you should probably link statically instead of disabling this. Do not link statically against SimGrid, only against the other libraries.</dd> 
<dt><b>-trace</b></dt> 
<dd>Activate the trace mechanism if available (equivalent to <b>--cfg</b>=<i>tracing</i>:<i>yes</i> <b>--cfg</b>=<i>tracing/smpi</i>:<i>yes</i>)</dd> 
<dt><b>-trace-ti</b></dt> 
<dd>Activate time independent tracing.</dd> 
<dt><b>-trace-comment</b> &lt;comment&gt;</dt> 
<dd>Put a comment on the top of the trace file.</dd> 
<dt><b>-trace-comment-file</b> &lt;file&gt;</dt> 
<dd>Insert the content of the file at the head of the trace file as a comment.</dd> 
<dt><b>-trace-grouped</b></dt> 
<dd>Group MPI processes by location.</dd> 
<dt><b>-trace-resource</b></dt> 
<dd>Trace resource utilization.</dd> 
<dt><b>-trace-file</b> &lt;tracefile&gt;</dt> 
<dd>Name of the tracefile</dd> 
<dt><b>-replay</b> &lt;tracefile&gt;</dt> 
<dd>Replay a trace instead of actually executing an application.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Reduce output verbosity. This is useful to make tests reproducible.</dd> 
<dt><b>-version</b></dt> 
<dd>Displays the SimGrid version (human readable).</dd> 
<dt><b>-git-version</b></dt> 
<dd>Displays the git hash of SimGrid.</dd>
</dl> <h2>SIMULATION OPTIONS</h2>
<p>You can change many simulation parameters on command line by passing <b>--cfg</b>=<i>parameter</i>:<i>value</i> after the program name. A full list of the existing parameters and their meaning can be found at https://simgrid.org/doc/latest/Configuring_SimGrid.html</p>
<p>Here are some options commonly used with SMPI:</p>
<dl> 
<dt><b>--cfg=smpi/cpu-threshold:XXX</b></dt> 
<dd>Only simulate computation chunks that last more than XXX seconds.</dd> 
<dt><b>--cfg=smpi/simulate-computation:no</b></dt> 
<dd>Disable the simulation of all computation chunks (that are still executed on the host machine).  </dd>
</dl> <h2>AUTHORS</h2>
<p>The SimGrid team</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (c) 2014-2025. The SimGrid Team. All rights reserved.</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GNU LGPL (v2.1) license.</p> <h2>SEE ALSO</h2>
<p><b>smpicc(1)</b> <b>smpicxx(1)</b> <b>smpiff(1)</b> <b>smpif90(1)</b></p>
