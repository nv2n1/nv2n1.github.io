---
title: "mfont_close(3)"
name: "mfont_close"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfont_close/"
description: "mfont_close –"
---

<p>mfont_close –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mfont_close (MFont * font)</code></pre><h2>DESCRIPTION</h2>
<p>Close a font. The <b>mfont_close()</b> function close a realized font <b>font</b>. <b>font</b> must be opened previously by <b>mfont_open()</b> or mfont_encapsulate ().</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, 0 is returned. Otherwise, -1 is returned.</p> <h2>SEE ALSO</h2>
<p><b>mfont_open()</b>, <b>mfont_encapsulate()</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
