---
title: "Pod::Perldoc::ToRtf(3)"
name: "pod-perldoc-tortf"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-perldoc-tortf/"
description: "Pod::Perldoc::ToRtf – let Perldoc render Pod as RTF"
---

<p>Pod::Perldoc::ToRtf – let Perldoc render Pod as RTF</p> <h2>SYNOPSIS</h2>
<pre><code>  perldoc -o rtf Some::Modulename</code></pre><h2>DESCRIPTION</h2>
<p>This is a &quot;plug-in&quot; class that allows Perldoc to use Pod::Simple::RTF as a formatter class.</p>
<p>This is actually a Pod::Simple::RTF subclass, and inherits all its options.</p>
<p>You have to have Pod::Simple::RTF installed (from the Pod::Simple dist), or this module won't work.</p>
<p>If Perldoc is running under MSWin and uses this class as a formatter, the output will be opened with <i>write.exe</i> or whatever program is specified in the environment variable &quot;RTFREADER&quot;. For example, to specify that RTF files should be opened the same as they are when you double-click them, you would do &quot;set RTFREADER=start.exe&quot; in your <i>autoexec.bat</i>.</p>
<p>Handy tip: put &quot;set PERLDOC=-ortf&quot; in your <i>autoexec.bat</i> and that will set this class as the default formatter to run when you do &quot;perldoc whatever&quot;.</p> <h2>SEE ALSO</h2>
<p>Pod::Simple::RTF, Pod::Simple, Pod::Perldoc</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002 Sean M. Burke. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Current maintainer: Mark Allen &quot;&lt;mallen@cpan.org&gt;&quot;</p>
<p>Past contributions from: brian d foy &quot;&lt;bdfoy@cpan.org&gt;&quot; Adriano R. Ferreira &quot;&lt;ferreira@cpan.org&gt;&quot;, Sean M. Burke &quot;&lt;sburke@cpan.org&gt;&quot;</p>
