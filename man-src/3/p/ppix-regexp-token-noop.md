---
title: "PPIx::Regexp::Token::NoOp(3)"
name: "ppix-regexp-token-noop"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-noop/"
description: "PPIx::Regexp::Token::NoOp – Represent a token that does nothing."
---

<p>PPIx::Regexp::Token::NoOp – Represent a token that does nothing.</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr&lt; \N{} &gt;smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::NoOp&quot; is a PPIx::Regexp::Token.</p>
<p>&quot;PPIx::Regexp::Token::NoOp&quot; is the parent of PPIx::Regexp::Token::Whitespace.</p> <h2>DESCRIPTION</h2>
<p>This class represents a token the does nothing.</p> <h2>METHODS</h2>
<p>This class provides no public methods beyond those provided by its superclass.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2016-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
