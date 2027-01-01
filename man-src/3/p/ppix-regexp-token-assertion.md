---
title: "PPIx::Regexp::Token::Assertion(3)"
name: "ppix-regexp-token-assertion"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-assertion/"
description: "PPIx::Regexp::Token::Assertion – Represent a simple assertion."
---

<p>PPIx::Regexp::Token::Assertion – Represent a simple assertion.</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{\bfoo\b}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::Assertion&quot; is a PPIx::Regexp::Token.</p>
<p>&quot;PPIx::Regexp::Token::Assertion&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This class represents one of the simple assertions; that is, those that are not defined via parentheses. This includes the zero-width assertions &quot;^&quot;, &quot;$&quot;, &quot;\b&quot;, &quot;\B&quot;, &quot;\A&quot;, &quot;\Z&quot;, &quot;\z&quot; and &quot;\G&quot;, as well as:</p>
<ul> <li>The &quot;\z&quot; assertion added in Perl 5.005,</li> <li>The &quot;\K&quot; assertion added in Perl 5.009005,</li> <li>The &quot;\b{gcb}&quot; assertion (and friends) added in Perl 5.021009. Similar braced constructions (like &quot;\b{foo}&quot;) are unknown tokens.</li>
</ul> <h2>METHODS</h2>
<p>This class provides no public methods beyond those provided by its superclass.</p> <h3>is_matcher</h3>
<p>This method returns a true value because an assertion actually matches something.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
