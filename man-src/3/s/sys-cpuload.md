---
title: "Sys::CpuLoad(3)"
name: "sys-cpuload"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-cpuload/"
description: "Sys::CpuLoad – retrieve system load averages"
---

<p>Sys::CpuLoad – retrieve system load averages</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>SYNOPSIS</h2>
<pre><code> use Sys::CpuLoad 'load';
 print '1 min, 5 min, 15 min load average: ',
       join(',', load()), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module retrieves the 1 minute, 5 minute, and 15 minute load average of a machine.</p> <h2>EXPORTS</h2> <h3>load</h3>
<p>This method returns the load average for 1 minute, 5 minutes and 15 minutes as an array.</p>
<p>On Linux, Solaris, FreeBSD, NetBSD and OpenBSD systems, it will make a call to &quot;getloadavg&quot;.</p>
<p>If <i>/proc/loadavg</i> is available on non-Cygwin systems, it will call &quot;proc_loadavg&quot;.</p>
<p>Otherwise, it will attempt to parse the output of &quot;uptime&quot;.</p>
<p>On error, it will return an array of &quot;undef&quot; values.</p>
<p>As of v0.29, you can override the default function by changing $Sys::CpuLoad::LOAD:</p>

<pre>  use Sys::CpuLoad 'load';
  no warnings 'once';
  $Sys::CpuLoad::LOAD = 'uptimr';
  @load = load();
</pre>
<p>If you are writing code to work on multiple systems, you should use the &quot;load&quot; function. But if your code is intended for specific systems, then you should use the appropriate function.</p> <h3>getloadavg</h3>
<p>This is a wrapper around the system call to &quot;getloadavg&quot;.</p>
<p>If this call is unavailable, or it is fails, it will return &quot;undef&quot;.</p>
<p>Added in v0.22.</p> <h3>proc_loadavg</h3>
<p>If <i>/proc/loadavg</i> is available, it will be used.</p>
<p>If the data cannot be parsed, it will return &quot;undef&quot;.</p>
<p>Added in v0.22.</p> <h3>uptime</h3>
<p>Parse the output of uptime.</p>
<p>If the uptime executable cannot be found, or the output cannot be parsed, it will return &quot;undef&quot;.</p>
<p>Added in v0.22.</p>
<p>As of v0.24, you can override the executable path by setting $Sys::CpuLoad::UPTIME, e.g.</p>

<pre>  use Sys::CpuLoad 'uptime';
  no warnings 'once';
  $Sys::CpuLoad::UPTIME = '/usr/bin/w';
  @load = uptime();
</pre> <h2>SEE ALSO</h2>
<p>Sys::CpuLoadX</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://github.com/robrwo/Sys-CpuLoad&gt; and may be cloned from &lt;git://github.com/robrwo/Sys-CpuLoad.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/robrwo/Sys-CpuLoad/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHORS</h2>
<ul> <li>Robert Rothenberg &lt;rrwo@cpan.org&gt;</li> <li>Clinton Wong &lt;clintdw@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Slaven Rezić &lt;slaven@rezic.de&gt;</li> <li>Victor Wagner</li> <li>Dmitry Dorofeev &lt;dima@yasp.com&gt;</li> <li>Vincent Lefèvre &lt;vincent@vinc17.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1999-2002, 2020, 2025 by Clinton Wong &lt;clintdw@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
