---
title: "System::Info::Linux(3)"
name: "system-info-linux"
section: "3"
letter: "s"
url: "/docs/linux/man/3-system-info-linux/"
description: "System::Info::Linux – Object for specific Linux info."
---

<p>System::Info::Linux – Object for specific Linux info.</p> <h2>DESCRIPTION</h2> <h3>$si-&gt;prepare_sysinfo</h3>
<p>Use os-specific tools to find out more about the system.</p> <h3>$si-&gt;prepare_os</h3>
<p>Use os-specific tools to find out more about the operating system.</p> <h3>$si-&gt;linux_generic</h3>
<p>Check &quot;/proc/cpuinfo&quot; for these keys:</p>
<dl> 
<dt>&quot;processor&quot; (count occurrence for __cpu_count)</dt> 
 
<dt>&quot;model name&quot; (part of __cpu)</dt> 
 
<dt>&quot;vendor_id&quot; (part of __cpu)</dt> 
 
<dt>&quot;cpu mhz&quot; (part of __cpu)</dt> 
 
<dt>&quot;cpu cores&quot; (add values to add to __cpu_count)</dt> 

</dl> <h3>$si-&gt;linux_arm</h3>
<p>Check &quot;/proc/cpuinfo&quot; for these keys:</p>
<dl> 
<dt>&quot;processor&quot; (count occurrence for __cpu_count)</dt> 
 
<dt>&quot;Processor&quot; (part of __cpu)</dt> 
 
<dt>&quot;BogoMIPS&quot; (part of __cpu)</dt> 

</dl> <h3>$si-&gt;linux_ppc</h3>
<p>Check &quot;/proc/cpuinfo&quot; for these keys:</p>
<dl> 
<dt>&quot;processor&quot; (count occurrence for __cpu_count)</dt> 
 
<dt>&quot;cpu&quot; (part of __cpu)</dt> 
 
<dt>&quot;machine&quot; (part of __cpu)</dt> 
 
<dt>&quot;clock&quot; (part of __cpu)</dt> 
 
<dt>&quot;detected&quot; (alters machine if present)</dt> 

</dl> <h3>$si-&gt;linux_sparc</h3>
<p>Check &quot;/proc/cpuinfo&quot; for these keys:</p>
<dl> 
<dt>&quot;processor&quot; (count occurrence for __cpu_count)</dt> 
 
<dt>&quot;cpu&quot; (part of __cpu)</dt> 
 
<dt>&quot;Cpu0ClkTck&quot; (part of __cpu)</dt> 

</dl> <h3>$si-&gt;linux_s390x</h3>
<p>Check &quot;/proc/cpuinfo&quot; for these keys:</p>
<dl> 
<dt>&quot;processor&quot; (count occurrence for __cpu_count)</dt> 
 
<dt>&quot;Processor&quot; (part of __cpu)</dt> 
 
<dt>&quot;BogoMIPS&quot; (part of __cpu)</dt> 

</dl> <h3>$si-&gt;prepare_proc_cpuinfo</h3>
<p>Read the complete &quot;/proc/cpuinfo&quot;.</p> <h3>$si-&gt;count_in_cpuinfo ($regex)</h3>
<p>Returns the number of lines $regex matches for.</p> <h3>$si-&gt;count_unique_in_cpuinfo ($regex)</h3>
<p>Returns the number of lines $regex matches for.</p> <h3>$si-&gt;from_cpuinfo ($key)</h3>
<p>Returns the first value of that key in &quot;/proc/cpuinfo&quot;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>(c) 2016-2026, Abe Timmerman &amp; H.Merijn Brand, All rights reserved.</p>
<p>With contributions from Jarkko Hietaniemi, Campo Weijerman, Alan Burlison, Allen Smith, Alain Barbet, Dominic Dunlop, Rich Rauenzahn, David Cantrell.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See:</p>
<ul> <li>&lt;http://www.perl.com/perl/misc/Artistic.html&gt;</li> <li>&lt;http://www.gnu.org/copyleft/gpl.html&gt;</li>
</ul>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
