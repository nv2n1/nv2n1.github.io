---
title: "Package::Stash::PP(3)"
name: "package-stash-pp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-package-stash-pp/"
description: "Package::Stash::PP – Pure perl implementation of the Package::Stash API"
---

<p>Package::Stash::PP – Pure perl implementation of the Package::Stash API</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>SYNOPSIS</h2>
<pre><code>  use Package::Stash;</code></pre><h2>DESCRIPTION</h2>
<p>This is a backend for Package::Stash implemented in pure perl, for those without a compiler or who would like to use this inline in scripts.</p> <h2>BUGS</h2>
<ul> <li>remove_symbol also replaces the associated typeglob <p>This can cause unexpected behavior when doing manipulation at compile time - removing subroutines will still allow them to be called from within the package as subroutines (although they will not be available as methods). This can be considered a feature in some cases (this is how namespace::clean works, for instance), but should not be relied upon - use &quot;remove_glob&quot; directly if you want this behavior.</p> </li> <li>Some minor memory leaks <p>The pure perl implementation has a couple minor memory leaks (see the TODO tests in t/20-leaks.t) that I'm having a hard time tracking down - these may be core perl bugs, it's hard to tell.</p> </li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Class::MOP::Package <p>This module is a factoring out of code that used to live here</p> </dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Package-Stash&gt; (or bug-Package-Stash@rt.cpan.org &lt;mailto:bug-Package-Stash@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Mostly copied from code from Class::MOP::Package, by Stevan Little and the Moose Cabal.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Jesse Luehrs.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
