---
title: "Sys::CpuAffinity(3)"
name: "sys-cpuaffinity"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-cpuaffinity/"
description: "Sys::CpuAffinity – Set CPU affinity for processes"
---

<p>Sys::CpuAffinity – Set CPU affinity for processes</p> <h2>VERSION</h2>
<p>Version 1.13_03</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sys::CpuAffinity;
    $num_cpus = Sys::CpuAffinity::getNumCpus();
    $mask = 1 | 4 | 8 | 16;   # prefer CPU's # 0, 2, 3, 4
    $success = Sys::CpuAffinity::setAffinity($pid,$mask);
    $success = Sys::CpuAffinity::setAffinity($pid, \@preferred_cpus);
    $mask = Sys::CpuAffinity::getAffinity($pid);
    @cpus = Sys::CpuAffinity::getAffinity($pid);</code></pre><h2>DESCRIPTION</h2>
<p>The details of getting and setting process CPU affinities varies greatly from system to system. Even among the different flavors of Unix there is very little in the way of a common interface to CPU affinities. The existing tools and libraries for setting CPU affinities are not very standardized, so that a technique for setting CPU affinities on one system may not work on another system with the same architecture.</p>
<p>This module seeks to do one thing and do it well: manipulate CPU affinities through a common interface on as many systems as possible, by any means necessary.</p>
<p>The module is composed of several subroutines, each one implementing a different technique to perform a CPU affinity operation. A technique might try to import a Perl module, run an external program that might be installed on your system, or invoke some C code to access your system libraries. Usually, a technique is applicable to only a single or small group of operating systems, and on any particular system, most of the techniques would fail. Regardless of your particular system and configuration, it is hoped that at least one of the techniques will work and you will be able to get and set the CPU affinities of your processes.</p> <h2>DEPENDENCIES</h2>
<p>No modules are required by Sys::CpuAffinity, but there are techniques for manipulating CPU affinities in other existing modules, and Sys::CpuAffinity will use these modules if they are available:</p>

<pre>    Win32::API, Win32::Process   [MSWin32, cygwin]
    BSD::Process::Affinity       [FreeBSD]
</pre> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>It is important that your &quot;PATH&quot; variable is set correctly so that this module can find any external programs on your system that can help it to manipulate CPU affinities (for example, &quot;taskset&quot; on Linux, &quot;cpuset&quot; on FreeBSD).</p>
<p>If $ENV{DEBUG} is set to a true value, this module will produce some output that may or may not be good for debugging.</p> <h2>SUPPORTED SYSTEMS</h2>
<p>The techniques for manipulating CPU affinities for Windows (including Cygwin) and Linux have been refined and tested pretty well. Some techniques applicable to BSD systems (particularly FreeBSD) and Solaris have been tested a little bit. The hope is that this module will include more techniques for more systems in future releases. See the &quot;NOTE TO DEVELOPERS&quot; below for information about how you can help.</p>
<p>MacOS, OpenBSD are explicitly not supported, as there does not appear to be any public interface for specifying the CPU affinity of a process directly on those platforms.</p>
<p>On NetBSD, getting and setting CPU affinity is supported <b>only for</b> <b>the calling process</b>, and, AFAICT, <b>only when run as the super-user</b>. Which is to say, you can do this:</p>

<pre>    use Sys::CpuAffinity;
    # run this process on CPUs 0, 1, 3
    Sys::CpuAffinity::setAffinity($$, [0, 1, 3]);
</pre>
<p>but not this:</p>

<pre>    use Sys::CpuAffinity;
    $pid = `ps | grep emacs` + 0;
    # run another process on CPUs 0, 1, 3
    Sys::CpuAffinity::setAffinity($pid, [0, 1, 3]);
</pre> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>&quot;$bitmask = Sys::CpuAffinity::getAffinity($pid)&quot;</dt> 
 
<dt>&quot;@preferred_cpus = Sys::CpuAffinity::getAffinity($pid)&quot;</dt> 
<dd>Retrieves the current CPU affinity for the process with the specified process ID. In scalar context, returns a bit-mask of the CPUs that the process has affinity for, with the least significant bit denoting CPU #0. The return value is actually a Math::BigInt value, so it can store a bit mask on systems with an arbitrarily high number of CPUs. <p>In list context, returns a list of integers indicating the indices of the CPU that the process has affinity for.</p> <p>So for example, if a process in an 8 core machine had affinity for cores # 2, 6, and 7, then in scalar context, getAffinity() would return</p>  <pre>    (1 &lt;&lt; 2) | (1 &lt;&lt; 6) | (1 &lt;&lt; 7) ==&gt; 196
    </pre> <p>and in list context, it would return</p>  <pre>    (2, 6, 7)
    </pre> <p>A return value of 0 or &quot;undef&quot; indicates an error such as an invalid process ID.</p> </dd> 
<dt>&quot;$success = Sys::CpuAffinity::setAffinity($pid, $bitmask)&quot;</dt> 
 
<dt>&quot;$success = Sys::CpuAffinity::setAffinity($pid, \@preferred_cpus)&quot;</dt> 
<dd>Sets the CPU affinity of a process to the specified processors. First argument is the process ID. The second argument is either a bitmask of the desired processors to assign to the PID, or an array reference with the index values of processors to assign to the PID.  <pre>    # two ways to assign to CPU #'s 1 and 4:
    Sys::CpuAffinity::setAffinity($pid, 0x12); # 0x12 = (1&lt;&lt;1) | (1&lt;&lt;4)
    Sys::CpuAffinity::setAffinity($pid, [1,4]);
    </pre> <p>As a special case, using a $bitmask value of -1 will clear the CPU affinities of a process -- setting the affinity to all available processors.</p> <p>On some platforms, notably AIX and Irix, it is only possible to bind a process to a single CPU. If the processor mask argument to &quot;setAffinity&quot; specifies more than one processor (but less than the total number of processors in your system), then this function might only bind the process to one of the specified processors.</p> </dd> 
<dt>&quot;$ncpu = Sys::CpuAffinity::getNumCpus()&quot;</dt> 
<dd>Returns the module's best guess about the number of processors on this system.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>This module may not work or produce undefined results on systems with more than 32 CPUs, though support for these larger systems has improved with v1.07.</p>
<p>For some systems (darwin, OpenBSD) there are no currently known ways to affect process CPU affinity.</p>
<p>On some systems (aix, irix, Solaris &lt; 11.2), it may only be possible to bind a process to either a single processor or to all processors, and not to an arbitrary subset of processors.</p>
<p>On NetBSD, it is believed that it is only possible to get/set the CPU affinity on the calling process, and only by the root user.</p>
<p>On Windows, updating CPU affinity of a thread can generally only be done on threads within the calling process, but not with an arbitrary Win32 thread.</p>
<p>Please report any bugs or feature requests to &quot;bug-sys-cpuaffinity at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Sys-CpuAffinity&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>INCOMPATIBILITIES</h2>
<p>None known, but they are likely to arise as this module makes a lot of assumptions about how to provide input and interpret output for many different system utilities on many different platforms. Please report a bug if you suspect this module of misusing any system utilities.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Sys::CpuAffinity
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Sys-CpuAffinity&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Sys-CpuAffinity&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Sys-CpuAffinity&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Sys-CpuAffinity/&gt;</p> </li>
</ul> <h2>NOTE TO DEVELOPERS</h2>
<p>This module seeks to work for as many systems in as many configurations as possible. If you know of a tool, a function, a technique to set CPU affinities on a system -- any system, -- then let's include it in this module.</p>
<p>Feel free to submit code through this module's request tracker:</p>
<p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Sys-CpuAffinity&gt;</p>
<p>or directly to me at &quot;&lt;mob at cpan.org&gt;&quot; and it will be included in the next release.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>BSD::Process::Affinity for demonstrating how to get/set affinities on BSD systems.</p>
<p>Test::Smoke::SysInfo has some fairly portable code for detecting the number of processors.</p>
<p>&lt;http://devio.us/&gt; provided a free OpenBSD account that allowed this module to be tested on that platform.</p> <h2>AUTHOR</h2>
<p>Marty O'Brien, &quot;&lt;mob at cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2010-2020 Marty O'Brien.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
