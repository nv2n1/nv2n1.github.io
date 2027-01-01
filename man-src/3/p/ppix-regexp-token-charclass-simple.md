---
title: "PPIx::Regexp::Token::CharClass::Simple(3)"
name: "ppix-regexp-token-charclass-simple"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-charclass-simple/"
description: "PPIx::Regexp::Token::CharClass::Simple – This class represents a simple character class"
---

<p>PPIx::Regexp::Token::CharClass::Simple – This class represents a simple character class</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{\w}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::CharClass::Simple&quot; is a PPIx::Regexp::Token::CharClass.</p>
<p>&quot;PPIx::Regexp::Token::CharClass::Simple&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This class represents one of the simple character classes that can occur anywhere in a regular expression. This includes not only the truly simple things like \w, but also Unicode properties, including properties with wildcard values.</p> <h2>METHODS</h2>
<p>This class provides no public methods beyond those provided by its superclass.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
