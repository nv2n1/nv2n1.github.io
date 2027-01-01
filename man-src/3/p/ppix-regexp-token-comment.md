---
title: "PPIx::Regexp::Token::Comment(3)"
name: "ppix-regexp-token-comment"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-comment/"
description: "PPIx::Regexp::Token::Comment – Represent a comment."
---

<p>PPIx::Regexp::Token::Comment – Represent a comment.</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{foo(?#bar)}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::Comment&quot; is a PPIx::Regexp::Token.</p>
<p>&quot;PPIx::Regexp::Token::Comment&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This class represents a comment - both parenthesized comments (i.e. &quot;(?# this is a comment )&quot; and the /x mode end-of-line comments.</p> <h2>METHODS</h2>
<p>This class provides no public methods beyond those provided by its superclass.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
