---
title: "PPIx::Regexp::Token::Operator(3)"
name: "ppix-regexp-token-operator"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-operator/"
description: "PPIx::Regexp::Token::Operator – Represent an operator."
---

<p>PPIx::Regexp::Token::Operator – Represent an operator.</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{foo|bar}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::Operator&quot; is a PPIx::Regexp::Token.</p>
<p>&quot;PPIx::Regexp::Token::Operator&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This class represents an operator. In a character class, it represents the negation (&quot;^&quot;) and range (&quot;-&quot;) operators. Outside a character class, it represents the alternation (&quot;|&quot;) operator.</p> <h2>METHODS</h2>
<p>This class provides no public methods beyond those provided by its superclass.</p> <h3>operation</h3>
<p>This method returns the name of the operation performed by the operator. This depends not only on the operator itself but its context:</p>
<dl> 
<dt>In a bracketed character class</dt> 
<dd> <pre>    '-' =&gt; 'range',
    '^' =&gt; 'inversion',
    </pre> </dd> 
<dt>In an extended bracketed character class</dt> 
<dd> <pre>    '&amp;' =&gt; 'intersection',
    '+' =&gt; 'union',
    '|' =&gt; 'union',
    '-' =&gt; 'subtraction',
    '^' =&gt; 'symmetric_difference',
    '!' =&gt; 'complement',
    </pre> </dd> 
<dt>Outside any sort of bracketed character class</dt> 
<dd> <pre>    '|' =&gt; 'alternation',
    </pre> </dd>
</dl> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
