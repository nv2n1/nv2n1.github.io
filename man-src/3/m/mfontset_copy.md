---
title: "mfontset_copy(3)"
name: "mfontset_copy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfontset_copy/"
description: "mfontset_copy –"
---

<p>mfontset_copy –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MFontset * mfontset_copy (MFontset * fontset, char * name)</code></pre><h2>DESCRIPTION</h2>
<p>Make a copy of a fontset. The <b>mfontset_copy()</b> function makes a copy of fontset <b>fontset</b>, gives it a name <b>name</b>, and returns a pointer to the created copy. <b>name</b> must not be a name of existing fontset. In such case, this function returns NULL without making a copy.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
