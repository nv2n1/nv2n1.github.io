---
title: "mtext_del(3)"
name: "mtext_del"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_del/"
description: "mtext_del –"
---

<p>mtext_del –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_del (MText * mt, int from, int to)</code></pre><h2>DESCRIPTION</h2>
<p>Delete characters in the specified range destructively. The <b>mtext_del()</b> function deletes the characters in the range <b>from</b> (inclusive) and <b>to</b> (exclusive) from M-text <b>mt</b> destructively. As a result, the length of <b>mt</b> shrinks by (<b>to</b> - <b>from</b>) characters.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mtext_del()</b> returns 0. Otherwise, it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_RANGE</p> <h2>SEE ALSO</h2>
<p><b>mtext_ins()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
