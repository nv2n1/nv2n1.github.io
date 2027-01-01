---
title: "mfontset(3)"
name: "mfontset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfontset/"
description: "mfontset –"
---

<p>mfontset –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MFontset * mfontset (char * name)</code></pre><h2>DESCRIPTION</h2>
<p>Return a fontset. The <b>mfontset()</b> function returns a pointer to a fontset object of name <b>name</b>. If <b>name</b> is NULL, it returns a pointer to the default fontset.</p>
<p>If no fontset has the name <b>name</b>, a new one is created. At that time, if there exists a data &lt;fontset, <b>name&gt;</b> in the m17n database, the fontset contents are initialized according to the data. If no such data exists, the fontset contents are left vacant.</p>
<p>The macro <b>M17N_INIT()</b> creates the default fontset. An application program can modify it before the first call of <b>mframe()</b>.</p> <h2>RETURN VALUE</h2>
<p>This function returns a pointer to the found or newly created fontset.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
