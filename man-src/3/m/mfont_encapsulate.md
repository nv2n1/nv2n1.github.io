---
title: "mfont_encapsulate(3)"
name: "mfont_encapsulate"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfont_encapsulate/"
description: "mfont_encapsulate –"
---

<p>mfont_encapsulate –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MFont* mfont_encapsulate (MFrame * frame, MSymbol data_type, void * data)</code></pre><h2>DESCRIPTION</h2>
<p>Encapusulate a font. The <b>mfont_encapsulate()</b> functions realizes a font by encapusulating data <b>data</b> or type <b>data_type</b> on <b>frame</b>. Currently <b>data_tape</b> is <b>Mfontconfig</b> or <b>Mfreetype</b>, and <b>data</b> points to an object of FcPattern or FT_Face respectively.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, a realized font is returned. Otherwise NULL is return.</p> <h2>SEE ALSO</h2>
<p><b>mfont_close()</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
