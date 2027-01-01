---
title: "mtext_cat(3)"
name: "mtext_cat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_cat/"
description: "mtext_cat –"
---

<p>mtext_cat –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* mtext_cat (MText * mt1, MText * mt2)</code></pre><h2>DESCRIPTION</h2>
<p>Append an M-text to another. The <b>mtext_cat()</b> function appends M-text <b>mt2</b> to the end of M-text <b>mt1</b> while inheriting all the text properties. <b>mt2</b> itself is not modified.</p> <h2>RETURN VALUE</h2>
<p>This function returns a pointer to the resulting M-text <b>mt1</b>.
</p> <h2>SEE ALSO</h2>
<p><b>mtext_ncat()</b>, <b>mtext_cat_char()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
