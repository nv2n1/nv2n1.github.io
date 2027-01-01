---
title: "Module::Install::Compiler(3)"
name: "module-install-compiler"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-compiler/"
description: "Module::Install::Compiler – Commands for interacting with the C compiler"
---

<p>Module::Install::Compiler – Commands for interacting with the C compiler</p> <h2>SYNOPSIS</h2>
<pre><code>  To be completed</code></pre><h2>DESCRIPTION</h2>
<p>Many Perl modules that contains C and XS code have fiendishly complex <i>Makefile.PL</i> files, because ExtUtils::MakeMaker doesn't itself provide a huge amount of assistance and automation in this area.</p>
<p><b>Module::Install::Compiler</b> provides a number of commands that take care of common utility tasks, and try to take some of intricacy out of creating C and XS modules.</p> <h2>COMMANDS</h2>
<p>To be completed</p> <h2>TO DO</h2>
<p>The current implementation is relatively fragile and minimalistic.</p>
<p>It only handles some very basic wrapper around ExtUtils::MakeMaker.</p>
<p>It is currently undergoing extensive refactoring to provide a more generic compiler flag generation capability. This may take some time, and if anyone who maintains a Perl module that makes use of the compiler would like to help out, your assistance would be greatly appreciated.</p> <h2>SEE ALSO</h2>
<p>Module::Install, ExtUtils::MakeMaker</p> <h2>AUTHORS</h2>
<p>Refactored by Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Mostly by Audrey Tang &lt;autrijus@autrijus.org&gt;</p>
<p>Based on original works by Brian Ingerson &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002, 2003, 2004, 2006 by Adam Kennedy, Audrey Tang, Brian Ingerson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
