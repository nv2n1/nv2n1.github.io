---
title: "mtext_ins(3)"
name: "mtext_ins"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_ins/"
description: "mtext_ins –"
---

<p>mtext_ins –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_ins (MText * mt1, int pos, MText * mt2)</code></pre><h2>DESCRIPTION</h2>
<p>Insert an M-text into another M-text. The <b>mtext_ins()</b> function inserts M-text <b>mt2</b> into M-text <b>mt1</b>, at position <b>pos</b>. As a result, <b>mt1</b> is lengthen by the length of <b>mt2</b>. On insertion, all the text properties of <b>mt2</b> are inherited. The original <b>mt2</b> is not modified.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mtext_ins()</b> returns 0. Otherwise, it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_RANGE<b>,</b> MERROR_MTEXT</p> <h2>SEE ALSO</h2>
<p><b>mtext_del()</b>, <b>mtext_insert()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
