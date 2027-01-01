---
title: "PPIx::QuoteLike::Token::Delimiter(3)"
name: "ppix-quotelike-token-delimiter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-quotelike-token-delimiter/"
description: "PPIx::QuoteLike::Token::Delimiter – Represent a string delimiter"
---

<h3>perl_version_introduced</h3>
<p>Experimentation with weird delimiters shows that they did not actually work until Perl 5.8.3, so we return '5.008003' for such delimiters.</p> <h3>perl_version_removed</h3>
<p>Perl 5.29.0 made fatal the use of non-standalone graphemes as string delimiters. Because non-characters and permanently unassigned code points are still allowed per <i>perldeprecation</i>, I take this to mean characters that match &quot;/\p{Mark}/&quot; (i.e. combining diacritical marks). But this regular expression does not compile under Perl 5.6.</p>
<p>So:</p>
<p>This method returns '5.029' for such delimiters <b>provided</b> the requisite regular expression compiles. Otherwise it return &quot;undef&quot;.</p> <h2>NAME</h2>
<p>PPIx::QuoteLike::Token::Delimiter - Represent a string delimiter</p> <h2>SYNOPSIS</h2>
<p>This class should not be instantiated by the user. See below for public methods.</p><h2>INHERITANCE</h2>
<p>&quot;PPIx::QuoteLike::Token::Delimiter&quot; is a PPIx::QuoteLike::Token.</p>
<p>&quot;PPIx::QuoteLike::Token::Delimiter&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This token represents the delimiters of the string.</p> <h2>METHODS</h2>
<p>This class supports no public methods in addition to those of its superclass.</p> <h2>SEE ALSO</h2>
<p>PPIx::QuoteLike::Token.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-QuoteLike/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2016-2022, 2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the files <i>LICENSE-Artistic</i> and <i>LICENSE-GPL</i>.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
