---
title: "System::Info::Base(3)"
name: "system-info-base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-system-info-base/"
description: "System::Info::Base – Baseclass for system information."
---

<p>System::Info::Base – Baseclass for system information.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>cpu</dt> 
 
<dt>cpu_type</dt> 
 
<dt>ncpu</dt> 
 
<dt>os</dt> 
 
<dt>host</dt> 

</dl> <h2>DESCRIPTION</h2> <h3>System::Info::Base-&gt;<b>new()</b></h3>
<p>Return a new instance for $^O</p> <h3>$si-&gt;prepare_sysinfo</h3>
<p>This method should be overridden by platform specific subclasses.</p>
<p>The generic information is taken from POSIX::uname().</p>
<dl> 
<dt>$self-&gt;_hostname =&gt; (POSIX::uname)[1]</dt> 
 
<dt>$self-&gt;_os =&gt; join &quot; - &quot; =&gt; (POSIX::uname)[0,2]</dt> 
 
<dt>$self-&gt;_osname =&gt; (POSIX::uname)[0]</dt> 
 
<dt>$self-&gt;_osvers =&gt; (POSIX::uname)[2]</dt> 
 
<dt>$self-&gt;_cpu_type =&gt; (POSIX::uname)[4]</dt> 
 
<dt>$self-&gt;_cpu =&gt; (POSIX::uname)[4]</dt> 
 
<dt>$self-&gt;_cpu_count =&gt; &quot;&quot;</dt> 

</dl> <h3>$si-&gt;get_os</h3>
<p>Returns $self-&gt;_os</p> <h3>$si-&gt;get_hostname</h3>
<p>Returns $self-&gt;_hostname</p> <h3>$si-&gt;get_cpu_type</h3>
<p>Returns $self-&gt;_cpu_type</p> <h3>$si-&gt;get_cpu</h3>
<p>Returns $self-&gt;_cpu</p> <h3>$si-&gt;get_cpu_count</h3>
<p>Returns $self-&gt;_cpu_count</p> <h3>$si-&gt;get_core_count</h3>
<p>Returns $self-&gt;get_cpu_count as a number</p>
<p>If &quot;get_cpu_count&quot; returns &quot;2 [8 cores]&quot;, &quot;get_core_count&quot; returns 8</p> <h3>$si-&gt;get_dist_name</h3>
<p>Returns the name of the distribution.</p> <h3>si_uname (@args)</h3>
<p>This class gathers most of the <a href="/docs/linux/man/1-uname/">uname</a>(1) info, make a comparable version. Takes almost the same arguments:</p>

<pre>    a for all (can be omitted)
    n for nodename
    s for os name and version
    m for cpu name
    c for cpu count
    p for cpu_type
</pre> <h3>$si-&gt;old_dump</h3>
<p>Just a backward compatible way to dump the object (for test suite).</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>(c) 2016-2026, Abe Timmerman &amp; H.Merijn Brand, All rights reserved.</p>
<p>With contributions from Jarkko Hietaniemi, Campo Weijerman, Alan Burlison, Allen Smith, Alain Barbet, Dominic Dunlop, Rich Rauenzahn, David Cantrell.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See:</p>
<ul> <li>&lt;http://www.perl.com/perl/misc/Artistic.html&gt;</li> <li>&lt;http://www.gnu.org/copyleft/gpl.html&gt;</li>
</ul>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
