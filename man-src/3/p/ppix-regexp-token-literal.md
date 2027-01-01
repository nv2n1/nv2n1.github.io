---
title: "PPIx::Regexp::Token::Literal(3)"
name: "ppix-regexp-token-literal"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-literal/"
description: "PPIx::Regexp::Token::Literal – Represent a literal character"
---

<p>PPIx::Regexp::Token::Literal – Represent a literal character</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{foo}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::Literal&quot; is a PPIx::Regexp::Token.</p>
<p>&quot;PPIx::Regexp::Token::Literal&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This class represents a literal character, no matter how specified.</p> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>is_matcher</h3>
<p>This method returns a true value because a literal matches itself.</p> <h3>ordinal</h3>
<pre> print 'The ordinal of ', $token-&gt;content(),
     ' is ', $token-&gt;ordinal(), &quot;\n&quot;;
</pre>
<p>This method returns the ordinal of the literal if it can figure it out. It is analogous to the &quot;ord&quot; built-in.</p>
<p>It will not attempt to determine the ordinal of a unicode name (&quot;\N{...}&quot;) unless charnames has been loaded, and supports the <b>vianame()</b> function. Instead, it will return &quot;undef&quot;. Users of Perl 5.6.2 and older may be out of luck here.</p>
<p>Unicode code points (e.g. &quot;\N{U+abcd}&quot;) should work independently of charnames, and just return the value of &quot;abcd&quot;.</p>
<p>It will never attempt to return the ordinal of an octet (&quot;\C{...}&quot;) because I don't understand the syntax.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
