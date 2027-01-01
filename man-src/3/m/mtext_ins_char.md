---
title: "mtext_ins_char(3)"
name: "mtext_ins_char"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_ins_char/"
description: "mtext_ins_char –"
---

<p>mtext_ins_char –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_ins_char (MText * mt, int pos, int c, int n)</code></pre><h2>DESCRIPTION</h2>
<p>Insert a character into an M-text. The <b>mtext_ins_char()</b> function inserts <b>n</b> copies of character <b>c</b> into M-text <b>mt</b> at position <b>pos</b>. As a result, <b>mt</b> is lengthen by <b>n</b>.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mtext_ins()</b> returns 0. Otherwise, it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_RANGE</p> <h2>SEE ALSO</h2>
<p>mtext_ins, <b>mtext_del()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
