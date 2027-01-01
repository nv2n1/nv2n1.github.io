---
title: "mfont_resize_ratio(3)"
name: "mfont_resize_ratio"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfont_resize_ratio/"
description: "mfont_resize_ratio –"
---

<p>mfont_resize_ratio –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mfont_resize_ratio (MFont * font)</code></pre><h2>DESCRIPTION</h2>
<p>Get resize information of a font. The <b>mfont_resize_ratio()</b> function lookups the m17n database &lt;font, reisize&gt; and returns a resizing ratio (in percentage) of FONT. For instance, if the return value is 150, that means that the m17n library uses an 1.5 time bigger font than a specified size.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
