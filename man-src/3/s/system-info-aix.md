---
title: "System::Info::AIX(3)"
name: "system-info-aix"
section: "3"
letter: "s"
url: "/docs/linux/man/3-system-info-aix/"
description: "System::Info::AIX – Object for specific AIX info."
---

<p>System::Info::AIX – Object for specific AIX info.</p> <h2>DESCRIPTION</h2> <h3>$si-&gt;prepare_sysinfo</h3>
<p>Use os-specific tools to find out more about the system.</p> <h3>$si-&gt;prepare_os</h3>
<p>Use os-specific tools to find out more about the operating system.</p>
<p>Abbreviations used in AIX OS version include</p>

<pre> ML   Maintenance Level
 TL   Technology Level
 SP   Service Pack
 CSP  Conclusive/Last SP
 RD   Release Date (YYWW)
</pre>
<p>When the OS version reports as &quot;AIX 5.3.0.0/TL12-05&quot;, the 05 is the &quot;SP&quot; number. Newer versions of AIX report using &quot;TL&quot;, where older AIX releases report using &quot;ML&quot;. See &quot;oslevel -?&quot;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>(c) 2016-2026, Abe Timmerman &amp; H.Merijn Brand, All rights reserved.</p>
<p>With contributions from Jarkko Hietaniemi, Campo Weijerman, Alan Burlison, Allen Smith, Alain Barbet, Dominic Dunlop, Rich Rauenzahn, David Cantrell.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See:</p>
<ul> <li>&lt;http://www.perl.com/perl/misc/Artistic.html&gt;</li> <li>&lt;http://www.gnu.org/copyleft/gpl.html&gt;</li>
</ul>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
