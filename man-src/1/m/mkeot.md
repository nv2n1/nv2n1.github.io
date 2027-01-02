---
title: "mkeot(1)"
name: "mkeot"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkeot/"
description: "mkeot – generate Embedded OpenType"
---

<p>mkeot – generate Embedded OpenType</p> <h2>SYNOPSIS</h2>
<pre><code>mkeot font-file [ URL [ URL ... ] ] &gt; EOT-file</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mkeot</b> command writes an EOT (Embedded OpenType) file on standard output that contains the given font file (OpenType or TrueType) and the given URLs.</p>
<p><b>mkeot</b> handles TrueType files, OpenType files with TrueType outlines, and OpenType files with Postscript outlines. (Technically: all files with the &quot;sfnt&quot; format.) However, Microsoft's Web browser <i>Internet Explorer</i> (version 8) cannot handle Postscript outlines. To use EOT files with that browser, OpenType files with Postscript outlines must be converted to TrueType files first. Several prgrams are able to do that, including the free <b>fontforge</b>.</p>
<p>The URLs that are added to the EOT file list the Web pages on which the EOT font may be used. They act as prefixes, which means that, e.g., a URL such as http://example.org/foo enables a font not only for that precise page, but also for http://example.org/foo2 or http://example.org/foo/bar or any other pages whose URL starts with the prefix.</p>
<p>The EOT specification allows EOT files without any URLs, but is not clear on the meaning of such a file. In practice, at least in Microsoft's Internet Explorer (version 8), an empty list of URLs means the font applies to no Web page at all.</p>
<p>EOT font are typically used for Web pages. To that end, a link (URL) to the EOT file must appear in the Web page's style sheet. A typical rule in CSS looks like this:</p>

<pre>@font-face {
  font-family: My Fancy Font;
  font-style: normal;
  font-weight: normal;
  src: url(http://example.org/fonts/fancy-roman.eot);
}
body {
  font-family: My Fancy Font, serif;
}
</pre>
<p>This downloads the EOT file from the given URL and declares it to be a font of normal weight and roman style with the family name &quot;My Fancy Font.&quot; That font can then be used in style rules, such as, in this example, to set the font of body text. See the &quot;CSS Fonts Module level 3&quot; for details on CSS.</p>
<p>TrueType files typically have the extension <b>.ttf</b>, OpenType files typically have the extension <b>.otf</b> and EOT files typically end in <b>.eot</b>.</p> <h2>SEE ALSO</h2>
<p><b>eotinfo</b>(1), <b><a href="/docs/linux/man/1-fontforge/">fontforge</a></b>(1), <b>WEFT</b> (http://www.microsoft.com/typography/web/embedding/weft3/default.htm), <b>EOT</b> (http://www.w3.org/Submission/2008/01/) <b>CSS Fonts Module level 3</b> (see http://www.w3.org/TR/css3-fonts/)</p> <h2>BUGS</h2>
<p><b>mkeot</b> does not apply the optional MicroType Express compression.</p>
<p><b>mkeot</b> may fail with fonts that have non-ASCII characters in their names.</p>
<p><b>mkeot</b> cannot handle fonts that use (only) language tags instead of traditional Microsoft/Apple language numbers in their names table. (Luckily, this feature of OpenType version 1.6 appears to be little used.)</p>
<p><b>mkeot</b> does not subset the font, unlike Microsoft's graphical WEFT tool. To make a EOT file with a reduced set of glyphs, you must first create a subsetted TrueType font with a font editor.</p>
