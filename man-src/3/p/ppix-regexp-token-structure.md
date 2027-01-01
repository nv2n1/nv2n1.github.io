---
title: "PPIx::Regexp::Token::Structure(3)"
name: "ppix-regexp-token-structure"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-structure/"
description: "PPIx::Regexp::Token::Structure – Represent structural elements."
---

<p>PPIx::Regexp::Token::Structure – Represent structural elements.</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{(foo)}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::Structure&quot; is a PPIx::Regexp::Token.</p>
<p>&quot;PPIx::Regexp::Token::Structure&quot; is the parent of PPIx::Regexp::Token::Delimiter.</p> <h2>DESCRIPTION</h2>
<p>This class represents things that define the structure of the regular expression. This typically means brackets of various sorts, but to prevent proliferation of token classes the type of the regular expression is stored here.</p> <h2>METHODS</h2>
<p>This class provides no public methods beyond those provided by its superclass.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
