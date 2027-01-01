---
title: "mtext_insert(3)"
name: "mtext_insert"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_insert/"
description: "mtext_insert –"
---

<p>mtext_insert –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_insert (MText * mt1, int pos, MText * mt2, int from, int to)</code></pre><h2>DESCRIPTION</h2>
<p>Insert sub-text of an M-text into another M-text. The <b>mtext_insert()</b> function inserts sub-text of M-text <b>mt2</b> between <b>from</b> (inclusive) and <b>to</b> (exclusive) into M-text <b>mt1</b>, at position <b>pos</b>. As a result, <b>mt1</b> is lengthen by (<b>to</b> - <b>from</b>). On insertion, all the text properties of the sub-text of <b>mt2</b> are inherited.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mtext_insert()</b> returns 0. Otherwise, it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_MTEXT<b>,</b> MERROR_RANGE</p> <h2>SEE ALSO</h2>
<p><b>mtext_ins()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
