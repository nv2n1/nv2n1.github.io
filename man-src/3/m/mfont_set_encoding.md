---
title: "mfont_set_encoding(3)"
name: "mfont_set_encoding"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfont_set_encoding/"
description: "mfont_set_encoding –"
---

<p>mfont_set_encoding –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mfont_set_encoding (MFont * font, MSymbol encoding_name, MSymbol repertory_name)</code></pre><h2>DESCRIPTION</h2>
<p>Set encoding of a font. The <b>mfont_set_encoding()</b> function sets the encoding information of font <b>font</b>.</p>
<p><b>encoding_name</b> is a symbol representing a charset that has the same encoding as the font.</p>
<p><b>repertory_name</b> is Mnil or a symbol representing a charset that has the same repertory as the font. If it is Mnil, whether a specific character is supported by the font is asked to each font driver.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, this function returns 0. Otherwise it returns -1 and assigns an error code to the external variable <b>merror_code</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
