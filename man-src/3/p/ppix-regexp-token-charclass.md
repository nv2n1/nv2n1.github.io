---
title: "PPIx::Regexp::Token::CharClass(3)"
name: "ppix-regexp-token-charclass"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-charclass/"
description: "PPIx::Regexp::Token::CharClass – Represent a character class"
---

<p>PPIx::Regexp::Token::CharClass – Represent a character class</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{\w}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::CharClass&quot; is a PPIx::Regexp::Token.</p>
<p>&quot;PPIx::Regexp::Token::CharClass&quot; is the parent of PPIx::Regexp::Token::CharClass::POSIX and PPIx::Regexp::Token::CharClass::Simple.</p> <h2>DESCRIPTION</h2>
<p>This class represents a character class. It is not intended that this class be instantiated; it simply serves to identify a character class in the class hierarchy, and provide any common methods that might become useful.</p> <h2>METHODS</h2>
<p>This class provides the following public methods beyond those provided by its superclass.</p> <h3>is_matcher</h3>
<p>This method returns a true value because a character class actually matches something.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
