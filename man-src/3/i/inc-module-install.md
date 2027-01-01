---
title: "inc::Module::Install(3)"
name: "inc-module-install"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inc-module-install/"
description: "inc::Module::Install – Module::Install configuration system"
---

<p>inc::Module::Install – Module::Install configuration system</p> <h2>SYNOPSIS</h2>
<pre><code>  use inc::Module::Install;</code></pre><h2>DESCRIPTION</h2>
<p>This module first checks whether the <i>inc/.author</i> directory exists, and removes the whole <i>inc/</i> directory if it does, so the module author always get a fresh <i>inc</i> every time they run <i>Makefile.PL</i>. Next, it unshifts &quot;inc&quot; into @INC, then loads <b>Module::Install</b> from there.</p>
<p>Below is an explanation of the reason for using a <i>loader module</i>:</p>
<p>The original implementation of <b>CPAN::MakeMaker</b> introduces subtle problems for distributions ending with &quot;CPAN&quot; (e.g. <b>CPAN.pm</b>, <b>WAIT::Format::CPAN</b>), because its placement in <i>./CPAN/</i> duplicates the real libraries that will get installed; also, the directory name <i>./CPAN/</i> may confuse users.</p>
<p>On the other hand, putting included, for-build-time-only libraries in <i>./inc/</i> is a normal practice, and there is little chance that a CPAN distribution will be called &quot;Something::inc&quot;, so it's much safer to use.</p>
<p>Also, it allows for other helper modules like <b>Module::AutoInstall</b> to reside also in <i>inc/</i>, and to make use of them.</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;autrijus@autrijus.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003, 2004 Audrey Tang &lt;autrijus@autrijus.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
