---
title: "tcptracer-bpfcc(8)"
name: "tcptracer-bpfcc"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcptracer-bpfcc/"
description: "tcptracer – Trace TCP established connections. Uses Linux eBPF/bcc."
---

<p>tcptracer – Trace TCP established connections. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>tcptracer [-h] [-v] [-t] [-p PID] [-N NETNS] [--cgroupmap MAPPATH] [--mntnsmap MAPPATH] [-4 | -6]</code></pre><h2>DESCRIPTION</h2>
<p>This tool traces established TCP connections that open and close while tracing, and prints a line of output per connect, accept and close events. This includes the type of event, PID, IP addresses and ports.</p>
<p>This tool works by using kernel dynamic tracing, and will need to be updated if the kernel implementation changes. Only established TCP connections are traced, so it is expected that the overhead of this tool is rather low.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-v</dt> 
<dd>Print full lines, with long event type names and network namespace numbers.</dd> 
<dt>-t</dt> 
<dd>Include timestamp on output</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only (filtered in-kernel).</dd> 
<dt>-N NETNS</dt> 
<dd>Trace this network namespace only (filtered in-kernel).</dd> 
<dt>--cgroupmap MAPPATH</dt> 
<dd>Trace cgroups in this BPF map only (filtered in-kernel).</dd> 
<dt>--mntnsmap MAPPATH</dt> 
<dd>Trace mount namespaces in the map (filtered in-kernel).</dd> 
<dt>-4</dt> 
<dd>Trace IPv4 family only.</dd> 
<dt>-6</dt> 
<dd>Trace IPv6 family only.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all TCP established connections:</dt> 
<dd># <b>tcptracer</b></dd> 
<dt>Trace all TCP established connections with verbose lines:</dt> 
<dd># <b>tcptracer -v</b></dd> 
<dt>Trace PID 181 only:</dt> 
<dd># <b>tcptracer -p 181</b></dd> 
<dt>Trace connections in network namespace 4026531969 only:</dt> 
<dd># <b>tcptracer -N 4026531969</b></dd> 
<dt>Trace a set of cgroups only (see special_filtering.md from bcc sources for more details):</dt> 
<dd># <b>tcptracer --cgroupmap /sys/fs/bpf/test01</b></dd> 
<dt>Trace IPv4 family only:</dt> 
<dd># <b>tcptracer -4</b></dd> 
<dt>Trace IPv6 family only:</dt> 
<dd># <b>tcptracer -6</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TYPE</dt> 
<dd>Type of event. In non-verbose mode: C for connect, A for accept, X for close.</dd> 
<dt>PID</dt> 
<dd>Process ID</dd> 
<dt>COMM</dt> 
<dd>Process name</dd> 
<dt>IP</dt> 
<dd>IP address family (4 or 6)</dd> 
<dt>SADDR</dt> 
<dd>Source IP address.</dd> 
<dt>DADDR</dt> 
<dd>Destination IP address.</dd> 
<dt>SPORT</dt> 
<dd>Source port.</dd> 
<dt>DPORT</dt> 
<dd>Destination port.</dd> 
<dt>NETNS</dt> 
<dd>Network namespace where the event originated.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel inet accept function, and the TCP connect, close, and set state functions. However, it only prints information for connections that are established, so it shouldn't have a huge overhead.</p>
<p>As always, test and understand this tools overhead for your types of workloads before production use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Iago López Galeiras</p> <h2>SEE ALSO</h2>
<p>tcpaccept(8), tcpconnect(8), tcptop(8), tcplife(8)</p>
