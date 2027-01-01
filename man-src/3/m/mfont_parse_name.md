---
title: "mfont_parse_name(3)"
name: "mfont_parse_name"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfont_parse_name/"
description: "mfont_parse_name –"
---

<p>mfont_parse_name –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MFont* mfont_parse_name (const char * name, MSymbol format)</code></pre><h2>DESCRIPTION</h2>
<p>Create a font by parsing a fontname. The <b>mfont_parse_name()</b> function creates a new font object. The properties are extracted fontname <b>name</b>.</p>
<p><b>format</b> specifies the format of <b>name</b>. If <b>format</b> is <b>Mx</b>, <b>name</b> is parsed as XLFD (X Logical Font Description). If <b>format</b> is <b>Mfontconfig</b>, <b>name</b> is parsed as Fontconfig's textual representation of font. If <b>format</b> is <b>Mnil</b>, <b>name</b> is at first parsed as XLFD, and it it fails, parsed as Fontconfig's representation.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, this function returns a pointer to the created font. Otherwise it returns NULL.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
