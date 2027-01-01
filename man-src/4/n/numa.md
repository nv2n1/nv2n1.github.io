---
title: "numa(4)"
name: "numa"
section: "4"
letter: "n"
url: "/docs/linux/man/4-numa/"
description: "NUMA – Non-Uniform Memory Access"
---

<p><code>NUMA</code> – Non-Uniform Memory Access</p> <h2>SYNOPSIS</h2>
<pre><code>options MAXMEMDOM
options NUMA</code></pre><h2>DESCRIPTION</h2>
<p>Non-Uniform Memory Access is a computer architecture design which involves unequal costs between processors, memory and IO devices in a given system.</p>
<p>In a <code>NUMA</code> architecture, the latency to access specific memory or IO devices depends upon which processor the memory or device is attached to. Accessing memory local to a processor is faster than accessing memory that is connected to one of the other processors. FreeBSD implements NUMA-aware memory allocation policies. By default it attempts to ensure that allocations are balanced across each domain. Users may override the default domain selection policy using cpuset(1).</p>
<p><code>NUMA</code> support is enabled when the <code>NUMA</code> option is specified in the kernel configuration file. Each platform defines the <code>MAXMEMDOM</code> constant, which specifies the maximum number of supported NUMA domains. This constant may be specified in the kernel configuration file. <code>NUMA</code> support can be disabled at boot time by setting the <var>vm.numa.disabled</var> tunable to 1. Other values for this tunable are currently ignored.</p>
<p>Thread and process <code>NUMA</code> policies are controlled with the <a href="/docs/linux/man/2-cpuset_getdomain/">cpuset_getdomain</a>(2) and <a href="/docs/linux/man/2-cpuset_setdomain/">cpuset_setdomain</a>(2) syscalls. The cpuset(1) tool is available for starting processes with a non-default policy, or to change the policy of an existing thread or process.</p>
<p>Systems with non-uniform access to I/O devices may mark those devices with the local VM domain identifier. Drivers can find out their local domain information by calling bus_get_domain(9).</p> <h3>MIB Variables</h3>
<p>The operation of <code>NUMA</code> is controlled and exposes information with these <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) MIB variables:</p>

<dl> 
<dt><var>vm.ndomains</var></dt> 
<dd>The number of VM domains which have been detected.  </dd> 
<dt><var>vm.phys_locality</var></dt> 
<dd>A table indicating the relative cost of each VM domain to each other. A value of 10 indicates equal cost. A value of -1 means the locality map is not available or no locality information is available.  </dd> 
<dt><var>vm.phys_segs</var></dt> 
<dd>The map of physical memory, grouped by VM domain.</dd>
</dl> <h2>IMPLEMENTATION NOTES</h2>
<p>The current <code>NUMA</code> implementation is VM-focused. The hardware <code>NUMA</code> domains are mapped into a contiguous, non-sparse VM domain space, starting from 0. Thus, VM domain information (for example, the domain identifier) is not necessarily the same as is found in the hardware specific information. Policy information is available in both struct thread and struct proc.</p> <h2>SEE ALSO</h2>
<p>cpuset(1), <a href="/docs/linux/man/2-cpuset_getaffinity/">cpuset_getaffinity</a>(2), <a href="/docs/linux/man/2-cpuset_setaffinity/">cpuset_setaffinity</a>(2), bus_get_domain(9)</p> <h2>HISTORY</h2>
<p><code>NUMA</code> first appeared in FreeBSD 9.0 as a first-touch allocation policy with a fail-over to round-robin allocation and was not configurable. It was then modified in FreeBSD 10.0 to implement a round-robin allocation policy and was also not configurable.</p>
<p>The numa_getaffinity(2) and numa_setaffinity(2) syscalls and the numactl(1) tool first appeared in FreeBSD 11.0 and were removed in FreeBSD 12.0. The current implementation appeared in FreeBSD 12.0.</p> <h2>AUTHORS</h2>
<p>This manual page written by Adrian Chadd &lt;<a href="mailto:adrian@FreeBSD.org">adrian@FreeBSD.org</a>&gt;.</p> <h2>NOTES</h2>
<p>No statistics are kept to indicate how often <code>NUMA</code> allocation policies succeed or fail.</p>
