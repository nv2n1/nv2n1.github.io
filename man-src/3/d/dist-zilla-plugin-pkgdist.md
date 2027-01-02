---
title: "Dist::Zilla::Plugin::PkgDist(3)"
name: "dist-zilla-plugin-pkgdist"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-pkgdist/"
description: "Dist::Zilla::Plugin::PkgDist – add a $DIST to your packages"
---

<p>Dist::Zilla::Plugin::PkgDist – add a $DIST to your packages</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This plugin will add a line like the following to each package in each Perl module or program (more or less) within the distribution:</p>

<pre>  { our $DIST = 'My-CPAN-Dist'; } # where 'My-CPAN-Dist' is your dist name
</pre>
<p>It will skip any package declaration that includes a newline between the &quot;package&quot; keyword and the package name, like:</p>

<pre>  package
    Foo::Bar;
</pre>
<p>This sort of declaration is also ignored by the CPAN toolchain, and is typically used when doing monkey patching or other tricky things.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
