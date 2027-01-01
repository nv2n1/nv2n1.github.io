---
title: "PPIx::Regexp::Token::Reference(3)"
name: "ppix-regexp-token-reference"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-reference/"
description: "PPIx::Regexp::Token::Reference – Represent a reference to a capture"
---

<p>PPIx::Regexp::Token::Reference – Represent a reference to a capture</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{\1}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::Reference&quot; is a PPIx::Regexp::Token.</p>
<p>&quot;PPIx::Regexp::Token::Reference&quot; is the parent of PPIx::Regexp::Token::Backreference, PPIx::Regexp::Token::Condition and PPIx::Regexp::Token::Recursion.</p> <h2>DESCRIPTION</h2>
<p>This abstract class represents a reference to a capture buffer, either numbered or named. It should never be instantiated, but it provides a number of methods to its subclasses.</p> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>absolute</h3>
<pre> print &quot;The absolute reference is &quot;, $ref-&gt;absolute(), &quot;\n&quot;;
</pre>
<p>This method returns the absolute number of the capture buffer referred to. This is the same as <b>number()</b> for unsigned numeric references. If the reference is to a named buffer, &quot;undef&quot; is returned.</p> <h3>is_named</h3>
<pre> $ref-&gt;is_named and print &quot;named reference\n&quot;;
</pre>
<p>This method returns true if the reference is named rather than numbered.</p> <h3>is_relative</h3>
<pre> $ref-&gt;is_relative()
     and print &quot;relative numbered reference\n&quot;;
</pre>
<p>This method returns true if the reference is numbered and it is a relative number (i.e. if it is signed).</p> <h3>is_matcher</h3>
<p>This method returns a true value because, although we do not actually perform an analysis on the referred-to entity, we presume it matches something.</p> <h3>name</h3>
<pre> print &quot;The name is &quot;, $ref-&gt;name(), &quot;\n&quot;;
</pre>
<p>This method returns the name of the capture buffer referred to. In the case of a reference to a numbered capture (i.e. &quot;is_named&quot; returns false), this method returns &quot;undef&quot;.</p> <h3>number</h3>
<pre> print &quot;The number is &quot;, $ref-&gt;number(), &quot;\n&quot;;
</pre>
<p>This method returns the number of the capture buffer referred to. In the case of a reference to a named capture (i.e. &quot;is_named&quot; returns true), this method returns &quot;undef&quot;.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
