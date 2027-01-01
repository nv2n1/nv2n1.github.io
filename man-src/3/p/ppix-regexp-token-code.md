---
title: "PPIx::Regexp::Token::Code(3)"
name: "ppix-regexp-token-code"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-code/"
description: "PPIx::Regexp::Token::Code – Represent a chunk of Perl embedded in a regular expression."
---

<p>PPIx::Regexp::Token::Code – Represent a chunk of Perl embedded in a regular expression.</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new(
     'qr{(?{print "hello sailor\n"})}smx')-&gt;print;</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::Code&quot; is a PPIx::Regexp::Token.</p>
<p>&quot;PPIx::Regexp::Token::Code&quot; is the parent of PPIx::Regexp::Token::Interpolation.</p> <h2>DESCRIPTION</h2>
<p>This class represents a chunk of Perl code embedded in a regular expression. Specifically, it results from parsing things like</p>

<pre> (?{ code })
 (??{ code })
</pre>
<p>or from the replacement side of an s///e. Technically, interpolations are also code, but they parse differently and therefore end up in a different token.</p>
<p>This token may not appear inside a regex set (i.e. &quot;(?[ ... ])&quot;. If found, it will become a &quot;PPIx::Regexp::Token::Unknown&quot;.</p> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>is_matcher</h3>
<p>This method returns &quot;undef&quot; because a static analysis can not in general tell whether an interpolated value matches anything.</p> <h3>ppi</h3>
<p>This convenience method returns the PPI::Document representing the content. This document should be considered read only.</p>
<p><b>Note</b> that if the location of the invocant is available the PPI document will have stuff prefixed to it to make the location of the tokens in the new document consistent with the location. This &quot;stuff&quot; will include at least a &quot;#line&quot; directive, and maybe leading white space.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
