---
title: "PPIx::Regexp::Token::Quantifier(3)"
name: "ppix-regexp-token-quantifier"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-quantifier/"
description: "PPIx::Regexp::Token::Quantifier – Represent an atomic quantifier."
---

<p>PPIx::Regexp::Token::Quantifier – Represent an atomic quantifier.</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{\w+}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::Quantifier&quot; is a PPIx::Regexp::Token.</p>
<p>&quot;PPIx::Regexp::Token::Quantifier&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This class represents an atomic quantifier; that is, one of the characters &quot;*&quot;, &quot;+&quot;, or &quot;?&quot;.</p>
<p><b>Note</b> that if they occur inside a variable-length look-behind, '?' implies a minimum Perl version of 5.29.9, and '+' and '*' are regarded as parse errors and reblessed into the unknown token.</p> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>could_be_quantifier</h3>
<pre> PPIx::Regexp::Token::Quantifier-&gt;could_be_quantifier( '*' );
</pre>
<p>This method returns true if the given string could be a quantifier; that is, if it is '*', '+', or '?'.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
