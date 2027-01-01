---
title: "mfont_unparse_name(3)"
name: "mfont_unparse_name"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfont_unparse_name/"
description: "mfont_unparse_name –"
---

<p>mfont_unparse_name –</p>

 <h2>SYNOPSIS</h2>
<pre><code>char* mfont_unparse_name (MFont * font, MSymbol format)</code></pre><h2>DESCRIPTION</h2>
<p>Create a fontname from a font. The <b>mfont_unparse_name()</b> function creates a fontname string from font <b>font</b> according to <b>format</b>.</p>
<p><b>format</b> must be <b>Mx</b> or <b>Mfontconfig</b>. If it is <b>Mx</b>, the fontname is in XLFD (X Logical Font Description) format. If it is <b>Mfontconfig</b>, the fontname is in the style of Fontconfig's text representation.</p> <h2>RETURN VALUE</h2>
<p>This function returns a newly allocated fontname string, which is not freed unless the user explicitly does so by free().</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
