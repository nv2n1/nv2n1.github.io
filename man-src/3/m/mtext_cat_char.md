---
title: "mtext_cat_char(3)"
name: "mtext_cat_char"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_cat_char/"
description: "mtext_cat_char –"
---

<p>mtext_cat_char –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* mtext_cat_char (MText * mt, int c)</code></pre><h2>DESCRIPTION</h2>
<p>Append a character to an M-text. The <b>mtext_cat_char()</b> function appends character <b>c</b>, which has no text properties, to the end of M-text <b>mt</b>.</p> <h2>RETURN VALUE</h2>
<p>This function returns a pointer to the resulting M-text <b>mt</b>. If <b>c</b> is an invalid character, it returns NULL.
</p> <h2>SEE ALSO</h2>
<p><b>mtext_cat()</b>, <b>mtext_ncat()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
