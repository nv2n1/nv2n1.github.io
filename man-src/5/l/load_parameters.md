---
title: "load_parameters(5)"
name: "load_parameters"
section: "5"
letter: "l"
url: "/docs/linux/man/5-load_parameters/"
description: "load_parameters – Grid Engine default load parameters"
---

<p>load_parameters – Grid Engine default load parameters</p> <h2>DESCRIPTION</h2>
<p>The load parameters reported by the execution daemon <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8) by default currently are:</p>
<dl> 
<dt><b>arch</b></dt> 
<dd>An architecture string compiled into the sge_execd describing the operating system architecture for which the execd is targeted. Possible values include: <pre>	aix51		for IBM AIX 5.1, 5.3
	darwin-x86	for Apple Mac OS/X x86
	darwin-ppc	for Apple Mac OS/X PowerPC
	hp11		for HP HP-UX 11.x 32-bit
	hp11-64		for HP HP-UX 11.x 64-bit
	lx-amd64	for GNU/Linux x86_64
	lx-x86		for GNU/Linux x86
	sol-sparc64	for Sun Solaris Sparc64
	sol-x86		for Sun Solaris x86
	sol-amd64	for Sun Solaris x86_64
	win32-x86	for Windows x86</pre> Note that an sge_execd for a particular architecture may run on multiple OS versions. In this case, the architecture string delivered by the execution daemon may be misleading.</dd> 
<dt><b>num_proc</b></dt> 
<dd>The number of processors provided by the execution host. The host is defined by a single Internet address, i.e. rack mounted multi host systems are counted as a cluster rather than a single multi headed machine. In the case of &quot;hardware threads&quot; (&quot;CMT&quot; or &quot;SMT&quot;), normally num_proc is the number of such threads which are activated.</dd>
</dl>
<p>The following load information is only available under IBM AIX if Grid Engine is built with the perfstat library (which is now the default):</p>
<dl> 
<dt><b>load_short</b></dt> 
<dd>The short time average OS run queue length. It is the first of the value triple reported by <i><a href="/docs/linux/man/1-uptime/">uptime</a></i>(1). Many implementations provide a 1 minute average with this value.</dd> 
<dt><b>load_medium</b></dt> 
<dd>The medium time average OS run queue length. It is the second of the value triple reported by <i><a href="/docs/linux/man/1-uptime/">uptime</a></i>(1). Many implementations provide a 5 minute average with this value.</dd> 
<dt><b>load_long</b></dt> 
<dd>The long time average OS run queue length. It is the third of the value triple reported by <i><a href="/docs/linux/man/1-uptime/">uptime</a></i>(1). Many implementations provide a 10 or 15 minute average with this value.</dd> 
<dt><b>load_avg</b></dt> 
<dd>The same as load_medium.</dd> 
<dt><b>np_load_short</b></dt> 
<dd>The same as load_short but divided by the number of processors. This value allows comparing the load of single and multi-headed hosts.</dd> 
<dt><b>np_load_medium</b></dt> 
<dd>The same as load_medium but divided by the number of processors. This value allows comparing the load of single and multi-headed hosts.</dd> 
<dt><b>np_load_long</b></dt> 
<dd>The same as load_long but divided by the number of processors. This value allows comparing the load of single and multi-headed hosts.</dd> 
<dt><b>np_load_avg</b></dt> 
<dd>The same as load_avg but divided by the number of processors. This value allows comparing the load of single and multi-headed hosts.</dd> 
<dt><b>cpu</b></dt> 
<dd>The percentage of CPU time not in idle state.</dd>
</dl>
<p>The following load information is only available under IBM AIX if Grid Engine is built with the perfstat library (which is now the default):</p>
<dl> 
<dt><b>mem_free</b></dt> 
<dd>The amount of free real memory.</dd> 
<dt><b>swap_free</b></dt> 
<dd>The amount of free swap memory.</dd> 
<dt><b>virtual_free</b></dt> 
<dd>The sum of mem_free and swap_free.</dd> 
<dt><b>mem_used</b></dt> 
<dd>The amount of memory used.</dd> 
<dt><b>swap_used</b></dt> 
<dd>The amount of swap space used.</dd> 
<dt><b>virtual_used</b></dt> 
<dd>The sum of mem_used and swap_used.</dd> 
<dt><b>mem_total</b></dt> 
<dd>The total amount of memory (free+used).</dd> 
<dt><b>swap_total</b></dt> 
<dd>The total amount of swap space (free+used).</dd> 
<dt><b>virtual_total</b></dt> 
<dd>The sum of mem_total and swap_total.</dd>
</dl>
<p>The following load information is ONLY available under Windows:</p>
<dl> 
<dt><b>display_win_gui</b></dt> 
<dd>The host is capable of displaying the GUI of a Windows job.</dd>
</dl>
<p>The following load information is only available if Grid Engine was built with the hwloc library (the default) and if hwloc supports the system.</p>
<dl> 
<dt><b>m_topology_inuse</b></dt> 
<dd>The host cpu topology string reported by an execution host. This might be &quot;NONE&quot; if the topology cannot be determined; otherwise it is a string consisting of the upper and lowercase letters &quot;S&quot;, &quot;C&quot;, &quot;T&quot;, &quot;c&quot;, and &quot;t&quot;. The sequence of letters within that string represents the hardware topology where &quot;S&quot; represents a socket, &quot;C&quot; or &quot;c&quot; a core, and &quot;T&quot; or &quot;t&quot; a hardware thread. <p>The string &quot;SCCSCCSCCSCC&quot; will returned by a host that has 4 sockets where each of those sockets has two cores. All cores are available because all &quot;C&quot;s appear in capital letters.</p> <p>If lowercase letters are used then this means that the corresponding core or thread is already in use because there is at least one running Grid Engine job bound to it.</p> <p>&quot;SCCSCcSCCscc&quot; means that core 2 on socket 2 and also core 1 and core 2 on socket 4 are in use.</p> </dd> 
<dt><b>m_topology</b></dt> 
<dd>Like m_topology_inuse, except that it represents the architecture, not the use of it, i.e. it doesn't contain lower case letters.</dd> 
<dt><b>m_socket</b></dt> 
<dd>Number of sockets available on the reporting host (e.g. &quot;SCCSCCSCCSCC&quot; =&gt; m_socket=4)</dd> 
<dt><b>m_core</b></dt> 
<dd>Number of cores reported for all sockets on a host (e.g. &quot;SCCSCCSCCSCC&quot; =&gt; m_core=2)</dd> 
<dt><b>m_thread</b></dt> 
<dd>Number of hardware threads reported for all cores on a host, which should be equal to num_proc (e.g. &quot;SCTTCTTCTTCTT&quot; =&gt; m_thread=8)</dd>
</dl> <h3>Static Load Values</h3>
<p>The &quot;static&quot; load values (which may be selected with <b>qhost -l</b> or <b>qselect -l</b>) are: arch, num_proc, mem_total, swap_total, virtual_total, m_topology, m_socket, m_core, m_thread.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-complex/">complex</a></i>(5), <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8).</p>
