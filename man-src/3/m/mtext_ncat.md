---
title: "mtext_ncat(3)"
name: "mtext_ncat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_ncat/"
description: "mtext_ncat –"
---

<p>mtext_ncat –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* mtext_ncat (MText * mt1, MText * mt2, int n)</code></pre><h2>DESCRIPTION</h2>
<p>Append a part of an M-text to another. The <b>mtext_ncat()</b> function appends the first <b>n</b> characters of M-text <b>mt2</b> to the end of M-text <b>mt1</b> while inheriting all the text properties. If the length of <b>mt2</b> is less than <b>n</b>, all characters are copied. <b>mt2</b> is not modified.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mtext_ncat()</b> returns a pointer to the resulting M-text <b>mt1</b>. If an error is detected, it returns NULL and assigns an error code to the global variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_RANGE</p> <h2>SEE ALSO</h2>
<p><b>mtext_cat()</b>, <b>mtext_cat_char()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
