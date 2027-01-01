---
title: "mflt_find(3)"
name: "mflt_find"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mflt_find/"
description: "mflt_find –"
---

<p>mflt_find –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MFLT * mflt_find (int c, MFLTFont * font)</code></pre><h2>DESCRIPTION</h2>
<p>Find an FLT suitable for the specified character and font. The <b>mflt_find()</b> function returns the most appropriate FLT for layouting character <b>c</b> with font <b>font</b>.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mflt_find()</b> returns a pointer to the found FLT object. Otherwise, it returns NULL.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
