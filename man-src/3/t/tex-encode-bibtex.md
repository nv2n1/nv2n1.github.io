---
title: "TeX::Encode::BibTeX(3)"
name: "tex-encode-bibtex"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tex-encode-bibtex/"
description: "TeX::Encode::BibTeX – Encode/decode Perl utf-8 strings into BibTeX"
---

<p>TeX::Encode::BibTeX – Encode/decode Perl utf-8 strings into BibTeX</p> <h2>SYNOPSIS</h2>
<pre><code>  use TeX::Encode;
  use Encode;
  $tex = encode('bibtex', "This will encode an e-acute (".chr(0xe9).") as \'e");
  $str = decode('bibtex', $tex); # Will decode the \'e too!</code></pre><h2>DESCRIPTION</h2>
<p>This module provides encoding to LaTeX escapes from utf8 using mapping tables. This covers only a subset of the Unicode character table (undef warnings will occur for non-mapped chars). This module is intentionally vague about what it will handle, see Caveats below.</p>
<p>Mileage will vary when decoding (converting TeX to utf8), as TeX is in essence a programming language, and this module does not implement TeX.</p>
<p>I use this module to encode author names in BibTeX and to do a rough job at presenting LaTeX abstracts in HTML. Using decode rather than seeing $\sqrt{\Omega^2\zeta_n}$ you get something that looks like the formula.</p>
<p>The next logical step for this module is to integrate some level of TeX grammar to improve the decoding, in particular to handle fractions and font changes (which should probably be dropped).</p> <h2>METHODS</h2>
<dl> 
<dt>TeX::Encode::BibTeX::encode STRING [, CHECK]</dt> 
<dd>Encodes a utf8 string into TeX. CHECK isn't implemented.</dd> 
<dt>TeX::Encode::BibTeX::encode_url STRING</dt> 
<dd>Make a URL safe for inclusion in BibTeX.</dd> 
<dt>TeX::Encode::BibTeX::decode STRING [, CHECK]</dt> 
<dd>Decodes a TeX string into utf8. CHECK isn't implemented.</dd> 
<dt>TeX::Encode::perlio_ok</dt> 
<dd>Returns 0. PerlIO isn't implemented.</dd>
</dl> <h2>CAVEATS</h2>
<p>Proper Encode checking is not implemented.</p>
<p>LaTeX comments (% ...) are ignored because chopping a lot of text may not be what you actually want.</p> <h3><b>encode()</b></h3>
<p>Converts non-ASCII Unicode characters to their equivalent TeX symbols (unTeXable characters will result in undef warnings).</p> <h3><b>decode()</b></h3>
<p>Attempts to convert TeX symbols (e.g. \ae) to Unicode characters. As an experimental feature this also handles Math-mode TeX by inserting HTML into the resulting string (so you end up with an HTML approximation of the maths - NOT MathML).</p> <h2>SEE ALSO</h2>
<p>Encode::Encoding, Pod::LaTeX, Encode</p> <h2>AUTHOR</h2>
<p>Timothy D Brody, &lt;tdb01r@ecs.soton.ac.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2007 by Timothy D Brody</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
