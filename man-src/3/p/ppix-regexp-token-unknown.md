---
title: "PPIx::Regexp::Token::Unknown(3)"
name: "ppix-regexp-token-unknown"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-unknown/"
description: "PPIx::Regexp::Token::Unknown – Represent an unknown token"
---

<p>PPIx::Regexp::Token::Unknown – Represent an unknown token</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'xyzzy' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::Unknown&quot; is a PPIx::Regexp::Token.</p>
<p>&quot;PPIx::Regexp::Token::Unknown&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This token represents something that could not be identified by the tokenizer. Sometimes the lexer can fix these up, but the presence of one of these in a finished parse represents something in the regular expression that was not understood.</p> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>is_matcher</h3>
<p>This method returns &quot;undef&quot; because, since we could not identify the token, we have no idea whether it matches anything.</p> <h3>ordinal</h3>
<p>This method returns the results of the ord built-in on the content (meaning, of course, the first character of the content). No attempt is made to interpret the content, since after all this <b>is</b> the unknown token.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
