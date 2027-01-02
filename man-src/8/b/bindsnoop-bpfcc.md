---
title: "bindsnoop-bpfcc(8)"
name: "bindsnoop-bpfcc"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bindsnoop-bpfcc/"
description: "bindsnoop – Trace bind() system calls."
---

<p>bindsnoop – Trace bind() system calls.</p> <h2>SYNOPSIS</h2>
<pre><code>bindsnoop [-h] [-w] [-t] [-p PID] [-P PORT] [-E] [-U] [-u UID] [--count] [--cgroupmap MAP] [--mntnsmap MNTNSMAP]</code></pre><h2>DESCRIPTION</h2>
<p>bindsnoop reports socket options set before the bind call that would impact this system call behavior.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS:</h2> <dl> 
<dt>Show help message and exit:</dt> 
 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
 
<dt>Include timestamp on output:</dt> 
 
<dt><b><b>-t</b>, <b>--timestamp</b></b></dt> 
 
<dt>Wider columns (fit IPv6):</dt> 
 
<dt><b><b>-w</b>, <b>--wide</b></b></dt> 
 
<dt>Trace this PID only:</dt> 
 
<dt><b><b>-p</b> PID, <b>--pid</b> PID</b></dt> 
 
<dt>Comma-separated list of ports to trace:</dt> 
 
<dt><b><b>-P</b> PORT, <b>--port</b> PORT</b></dt> 
 
<dt>Trace cgroups in this BPF map:</dt> 
 
<dt><b><b>--cgroupmap</b> MAP</b></dt> 
 
<dt>Trace mount namespaces in this BPF map:</dt> 
 
<dt><b><b>--mntnsmap</b> MNTNSMAP</b></dt> 
 
<dt>Include errors in the output:</dt> 
 
<dt><b><b>-E</b>, <b>--errors</b></b></dt> 
 
<dt>Include UID on output:</dt> 
 
<dt><b><b>-U</b>, <b>--print-uid</b></b></dt> 
 
<dt>Trace this UID only:</dt> 
 
<dt><b><b>-u</b> UID, <b>--uid</b> UID</b></dt> 
 
<dt>Count binds per src ip and port:</dt> 
 
<dt><b><b>--count</b></b></dt> 

</dl> <h2>EXAMPLES:</h2> <dl> 
<dt>Trace all IPv4 and IPv6 <b>bind</b>()s</dt> 
 
<dt><b>bindsnoop</b></dt> 
 
<dt>Include timestamps</dt> 
 
<dt><b>bindsnoop <b>-t</b></b></dt> 
 
<dt>Trace PID 181</dt> 
 
<dt><b>bindsnoop <b>-p</b> 181</b></dt> 
 
<dt>Trace port 80</dt> 
 
<dt><b>bindsnoop <b>-P</b> 80</b></dt> 
 
<dt>Trace port 80 and 81</dt> 
 
<dt><b>bindsnoop <b>-P</b> 80,81</b></dt> 
 
<dt>Include UID</dt> 
 
<dt><b>bindsnoop <b>-U</b></b></dt> 
 
<dt>Trace UID 1000</dt> 
 
<dt><b>bindsnoop <b>-u</b> 1000</b></dt> 
 
<dt>Report bind errors</dt> 
 
<dt><b>bindsnoop <b>-E</b></b></dt> 
 
<dt>Count bind per src ip</dt> 
 
<dt><b>bindsnoop <b>--count</b></b></dt> 

</dl> <p>Trace IPv4 and IPv6 bind system calls and report socket options that would impact bind call behavior:</p> <dl> 
<dt>SOL_IP IP_FREEBIND F....</dt> 
 
<dt>SOL_IP IP_TRANSPARENT .T...</dt> 
 
<dt>SOL_IP IP_BIND_ADDRESS_NO_PORT ..N..</dt> 
 
<dt>SOL_SOCKET SO_REUSEADDR ...R.</dt> 
 
<dt>SOL_SOCKET SO_REUSEPORT ....r</dt> 

</dl>
<p>SO_BINDTODEVICE interface is reported as &quot;IF&quot; index</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Pavel Dubovitsky</p> <h2>SEE ALSO</h2>
<p>tcpaccept(8)</p>
