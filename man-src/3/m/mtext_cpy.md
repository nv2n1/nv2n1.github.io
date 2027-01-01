---
title: "mtext_cpy(3)"
name: "mtext_cpy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_cpy/"
description: "mtext_cpy –"
---

<p>mtext_cpy –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* mtext_cpy (MText * mt1, MText * mt2)</code></pre><h2>DESCRIPTION</h2>
<p>Copy an M-text to another. The <b>mtext_cpy()</b> function copies M-text <b>mt2</b> to M-text <b>mt1</b> while inheriting all the text properties. The old text in <b>mt1</b> is overwritten and the length of <b>mt1</b> is extended if necessary. <b>mt2</b> is not modified.</p> <h2>RETURN VALUE</h2>
<p>This function returns a pointer to the resulting M-text <b>mt1</b>.
</p> <h2>SEE ALSO</h2>
<p><b>mtext_ncpy()</b>, <b>mtext_copy()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
