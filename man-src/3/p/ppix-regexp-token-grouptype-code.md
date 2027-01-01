---
title: "PPIx::Regexp::Token::GroupType::Code(3)"
name: "ppix-regexp-token-grouptype-code"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-grouptype-code/"
description: "PPIx::Regexp::Token::GroupType::Code – Represent one of the embedded code indicators"
---

<p>PPIx::Regexp::Token::GroupType::Code – Represent one of the embedded code indicators</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{(?{print "hello world!\n")}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::GroupType::Code&quot; is a PPIx::Regexp::Token::GroupType.</p>
<p>&quot;PPIx::Regexp::Token::GroupType::Code&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This method represents one of the embedded code indicators, either '?' or '??', in the zero-width assertion</p>

<pre> (?{ print &quot;Hello, world!\n&quot; })
</pre>
<p>or the old-style deferred expression syntax</p>

<pre> my $foo;
 $foo = qr{ foo (??{ $foo }) }smx;
</pre> <h2>METHODS</h2>
<p>This class provides no public methods beyond those provided by its superclass.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
