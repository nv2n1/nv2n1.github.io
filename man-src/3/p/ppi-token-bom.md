---
title: "PPI::Token::BOM(3)"
name: "ppi-token-bom"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-bom/"
description: "PPI::Token::BOM – Tokens representing Unicode byte order marks"
---

<p>PPI::Token::BOM – Tokens representing Unicode byte order marks</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::BOM
  isa PPI::Token
      isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>This is a special token in that it can only occur at the beginning of documents. If a BOM byte mark occurs elsewhere in a file, it should be treated as PPI::Token::Whitespace. We recognize the byte order marks identified at this URL: &lt;https://web.archive.org/web/https://www.unicode.org/faq/utf_bom.html#BOM&gt;</p>

<pre>    UTF-32, big-endian     00 00 FE FF
    UTF-32, little-endian  FF FE 00 00
    UTF-16, big-endian     FE FF
    UTF-16, little-endian  FF FE
    UTF-8                  EF BB BF
</pre>
<p>Note that as of this writing, PPI only has support for UTF-8 (namely, in POD and strings) and no support for UTF-16 or UTF-32. We support the BOMs of the latter two for completeness only.</p>
<p>The BOM is considered non-significant, like white space.</p> <h2>METHODS</h2>
<p>There are no additional methods beyond those provided by the parent PPI::Token and PPI::Element classes.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
