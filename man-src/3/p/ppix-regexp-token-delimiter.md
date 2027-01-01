---
title: "PPIx::Regexp::Token::Delimiter(3)"
name: "ppix-regexp-token-delimiter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-delimiter/"
description: "PPIx::Regexp::Token::Delimiter – Represent the delimiters of the regular expression"
---

<p>PPIx::Regexp::Token::Delimiter – Represent the delimiters of the regular expression</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{foo}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::Delimiter&quot; is a PPIx::Regexp::Token::Structure.</p>
<p>&quot;PPIx::Regexp::Token::Delimiter&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This token represents the delimiters of the regular expression. Since the tokenizer has to figure out where these are anyway, this class is used to give the lexer a hint about what is going on.</p> <h2>METHODS</h2>
<p>This class provides no public methods beyond those provided by its superclass.</p> <h3>perl_version_introduced</h3>
<p>Experimentation with weird delimiters shows that they did not actually work until Perl 5.8.3, so we return '5.008003' for such delimiters.</p> <h3>perl_version_removed</h3>
<p>Perl 5.29.0 made fatal the use of non-standalone graphemes as regular expression delimiters. Because non-characters and permanently unassigned code points are still allowed per <i>perldeprecation</i>, I take this to mean characters that match &quot;/\p{Mark}/&quot; (i.e. combining diacritical marks). But this regular expression does not compile under Perl 5.6.</p>
<p>So:</p>
<p>This method returns '5.029' for such delimiters <b>provided</b> the requisite regular expression compiles. Otherwise it return &quot;undef&quot;.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
