---
title: "Inline::Support(3)"
name: "inline-support"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inline-support/"
description: "Inline-Support – Support Information for Inline.pm and related modules."
---

<p>Inline-Support – Support Information for Inline.pm and related modules.</p> <h2>DESCRIPTION</h2>
<p>This document contains all of the latest support information for &quot;Inline.pm&quot; and the recognized Inline Language Support Modules (ILSMs) available on CPAN.</p> <h2>SUPPORTED LANGUAGES</h2>
<p>The most important language that Inline supports is &quot;C&quot;. That is because Perl itself is written in &quot;C&quot;. By giving a your Perl scripts access to &quot;C&quot;, you in effect give them access to the entire glorious internals of Perl. (Caveat scriptor :-)</p>
<p>As of this writing, Inline also supports:</p>
<ul> <li>C++</li> <li>Java</li> <li>Python</li> <li>Tcl</li> <li>Assembly</li> <li>CPR</li> <li>And even Inline::Foo! :)</li>
</ul>
<p>Projects that I would most like to see happen in the year 2001 are:</p>
<ul> <li>Fortran</li> <li>Ruby</li> <li>Lisp</li> <li>Guile</li> <li>Bash</li> <li>Perl4</li>
</ul> <h2>SUPPORTED PLATFORMS</h2>
<p>&quot;Inline::C&quot; should work anywhere that CPAN extension modules (those that use XS) can be installed, using the typical install format of:</p>

<pre>    perl Makefile.PL
    make
    make test
    make install
</pre>
<p>It has been tested on many Unix and Windows variants.</p>
<p><b>NOTE</b>: &quot;Inline::C&quot; requires Perl 5.005 or higher because &quot;Parse::RecDescent&quot; requires it. (Something to do with the &quot;qr&quot; operator)</p>
<p>Inline has been successfully tested at one time or another on the following platforms:</p>
<ul> <li>Linux</li> <li>Solaris</li> <li>SunOS</li> <li>HPUX</li> <li>AIX</li> <li>FreeBSD</li> <li>OpenBSD</li> <li>BeOS</li> <li>OS X</li> <li>WinNT</li> <li>Win2K</li> <li>WinME</li> <li>Win98</li> <li>Cygwin</li>
</ul>
<p>The Microsoft tests deserve a little more explanation. I used the following:</p>
<ul> <li>Windows NT 4.0 (service pack 6)</li> <li>Perl 5.005_03 (ActiveState build 522)</li> <li>MS Visual C++ 6.0</li> <li>The &quot;nmake&quot; make utility (distributed w/ Visual C++)</li>
</ul>
<p>&quot;Inline::C&quot; pulls all of its base configuration (including which &quot;make&quot; utility to use) from &quot;Config.pm&quot;. Since your MSWin32 version of Perl probably came from ActiveState (as a binary distribution) the &quot;Config.pm&quot; will indicate that &quot;nmake&quot; is the system's &quot;make&quot; utility. That is because ActiveState uses Visual C++ to compile Perl.</p>
<p>To install &quot;Inline.pm&quot; (or any other CPAN module) on MSWin32 w/ Visual C++, use these:</p>

<pre>    perl Makefile.PL
    nmake
    nmake test
    nmake install
</pre>
<p>Inline has also been made to work with Mingw32/gcc on all Windows platforms. This is a free compiler for Windows. You must also use a perl built with that compiler.</p>
<p>The &quot;Cygwin&quot; test was done on a Windows 98 machine using the Cygwin Unix/Win32 porting layer software from Cygnus. The &quot;perl&quot; binary on this machine was also compiled using the Cygwin tool set (&quot;gcc&quot;). This software is freely available from &lt;http://sources.redhat.com/cygwin/&gt;</p>
<p>If you get Inline to work on a new platform, please send me email email. If it doesn't work, let me know as well and I'll see what can be done.</p> <h2>SEE ALSO</h2>
<p>For general information about Inline see Inline.</p>
<p>For information about using Inline with C see Inline::C.</p>
<p>For sample programs using Inline with C see Inline::C-Cookbook.</p>
<p>For information on writing your own Inline Language Support Module, see Inline-API.</p>
<p>Inline's mailing list is inline@perl.org</p>
<p>To subscribe, send email to inline-subscribe@perl.org</p> <h2>AUTHOR</h2>
<p>ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2019. Ingy döt Net.</p>
<p>Copyright 2008, 2010, 2011. Sisyphus.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
