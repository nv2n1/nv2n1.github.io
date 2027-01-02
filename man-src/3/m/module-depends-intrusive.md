---
title: "Module::Depends::Intrusive(3)"
name: "module-depends-intrusive"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-depends-intrusive/"
description: "Module::Depends::Intrusive – intrusive discovery of distribution dependencies."
---

<p>Module::Depends::Intrusive – intrusive discovery of distribution dependencies.</p> <h2>SYNOPSIS</h2>
<pre><code> # Just like Module::Depends, only use the Intrusive class instead</code></pre><h2>DESCRIPTION</h2>
<p>This module devines dependencies by running the distributions Makefile.PL/Build.PL in a faked up environment and intercepting the calls to Module::Build-&gt;new and ExtUtils::MakeMaker::WriteMakefile.</p>
<p>You may now freak out about security.</p>
<p>While you're doing that please remember that what we're doing is much the same that CPAN.pm does in order to discover prerequisites.</p> <h2>AUTHOR</h2>
<p>Richard Clamp, based on code extracted from the Fotango build system originally by James Duncan and Arthur Bergman.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004 Fotango. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Module::Depends</p>
