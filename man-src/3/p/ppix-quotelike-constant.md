---
title: "PPIx::QuoteLike::Constant(3)"
name: "ppix-quotelike-constant"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-quotelike-constant/"
description: "PPIx::QuoteLike::Constant – Constants needed by PPIx-QuoteLike"
---

<p>PPIx::QuoteLike::Constant – Constants needed by PPIx-QuoteLike</p> <h2>SYNOPSIS</h2>
<pre><code>This package is private to the "PPIx-QuoteLike" distribution.</code></pre><h2>DESCRIPTION</h2>
<p>This module is private to the &quot;PPIx-QuoteLike&quot; package. Documentation is for the benefit of the author, who reserves the right to change or revoke anything here, including the entire module, without notice.</p>
<p>This module provides importable manifest constants used by multiple modules in the &quot;PPIx-QuoteLike&quot; package. Nothing is exported by default.</p> <h2>CONSTANTS</h2>
<p>The following importable constants are provided:</p> <h3>@CARP_NOT</h3>
<p>This global variable contains the names of all modules in the package. It's not a constant in the sense of &quot;use constant&quot;, but needs to live here for heredity reasons.</p> <h3>ARRAY_REF</h3>
<p>This manifest constant contains the value of &quot;ref []&quot;, i.e. 'ARRAY'.</p> <h3>MINIMUM_PERL</h3>
<p>The minimum version of Perl understood by this parser, as a string. It is currently set to '5.000', since that is the minimum version of Perl accessible to the author.</p> <h3>SUFFICIENT_UTF8_SUPPORT_FOR_WEIRD_DELIMITERS</h3>
<p>A Boolean which is true if the running version of Perl has UTF-8 support sufficient for our purposes.</p>
<p>Currently that means 5.8.3 or greater, with the specific requirements being &quot;use open qw{ :std :encoding(utf-8) }&quot;, &quot;/\p{Mark}/&quot;, and the ability to parse things like &quot;qr \N{U+FFFF}foo\N{U+FFFF}&quot;.</p> <h3>VARIABLE_RE</h3>
<p>This constant is a regular expression object that matches Perl variable names, without the leading sigil. Nothing is captured.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-QuoteLike/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2016-2022, 2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the files <i>LICENSE-Artistic</i> and <i>LICENSE-GPL</i>.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
