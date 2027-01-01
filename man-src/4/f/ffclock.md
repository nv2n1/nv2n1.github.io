---
title: "ffclock(4)"
name: "ffclock"
section: "4"
letter: "f"
url: "/docs/linux/man/4-ffclock/"
description: "FFCLOCK – Feed-forward system clock"
---

<p><code>FFCLOCK</code> – Feed-forward system clock</p> <h2>SYNOPSIS</h2>
<pre><code>options FFCLOCK</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/8-ntpd/">ntpd</a>(8) daemon has been the dominant solution for system clock synchronisation for many years, which has in turn influenced the design of the system clock. The ntpd daemon implements a feedback control algorithm which has been demonstrated to perform poorly in common use cases.</p>
<p>Feed-forward clock synchronisation algorithms implemented by an appropriate daemon, in concert with the <code>FFCLOCK</code> kernel support, have been shown to provide highly robust and accurate clock synchronisation. In addition to time keeping, the <code>FFCLOCK</code> kernel mechanism provides new timestamping capabilities and the ability to use specialised clocks. Feed-forward synchronisation is also very well suited for virtualised environments, reducing the overhead of timekeeping in guests and ensuring continued smooth operation of the system clock during guest live migration.</p>
<p>The <code>FFCLOCK</code> kernel support provides feed-forward timestamping functions within the kernel and system calls to support feed-forward synchronisation daemons (see <a href="/docs/linux/man/2-ffclock/">ffclock</a>(2)).</p> <h3>Kernel Options</h3>
<p>The following kernel configuration options are related to <code>FFCLOCK</code>:</p>

<dl> 
<dt><code>FFCLOCK</code></dt> 
<dd>Enable feed-forward clock support.</dd>
</dl> <h3>Configuration</h3>
<p>When feed-forward clock support is compiled into the kernel, multiple system clocks become available to choose from. System clock configuration is possible via the <var>kern.sysclock</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) tree which provides the following variables:</p> <dl> 
<dt><var>kern.sysclock.active</var></dt> 
<dd>Name of the current active system clock which is serving time. Set to one of the names in <var>kern.sysclock.available</var> in order to change the default active system clock.</dd> 
<dt><var>kern.sysclock.available</var></dt> 
<dd>Lists the names of available system clocks (read-only).</dd>
</dl> <p>Feed-forward system clock configuration is possible via the <var>kern.sysclock.ffclock</var> sysctl tree which provides the following variables:</p> <dl> 
<dt><var>kern.sysclock.ffclock.version</var></dt> 
<dd>Feed-forward clock kernel version (read-only).</dd> 
<dt><var>kern.sysclock.ffclock.ffcounter_bypass</var></dt> 
<dd>Use reliable hardware timecounter as the feed-forward counter. Will eventually be useful for virtualised environment like xen(4), but currently does nothing.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a>(2), <a href="/docs/linux/man/2-ffclock/">ffclock</a>(2), bpf(4), timecounters(4), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>Feed-forward clock support first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The feed-forward clock support was written by Julien Ridoux &lt;<a href="mailto:jridoux@unimelb.edu.au">jridoux@unimelb.edu.au</a>&gt; in collaboration with Darryl Veitch &lt;<a href="mailto:dveitch@unimelb.edu.au">dveitch@unimelb.edu.au</a>&gt; at the University of Melbourne under sponsorship from the FreeBSD Foundation.</p>
<p>This manual page was written by Julien Ridoux &lt;<a href="mailto:jridoux@unimelb.edu.au">jridoux@unimelb.edu.au</a>&gt; and Lawrence Stewart &lt;<a href="mailto:lstewart@FreeBSD.org">lstewart@FreeBSD.org</a>&gt;.</p>
