---
title: "PPIx::Regexp::Structure::Modifier(3)"
name: "ppix-regexp-structure-modifier"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-structure-modifier/"
description: "PPIx::Regexp::Structure::Modifier – Represent modifying parentheses"
---

<p>PPIx::Regexp::Structure::Modifier – Represent modifying parentheses</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{(?i:foo)}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Structure::Modifier&quot; is a PPIx::Regexp::Structure.</p>
<p>&quot;PPIx::Regexp::Structure::Modifier&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This class represents parentheses that apply modifiers to their contents -- even if there are no modifiers. The latter is to say that &quot;(?:foo)&quot; also ends up as this class.</p> <h2>METHODS</h2>
<p>This class provides no public methods beyond those provided by its superclass.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
