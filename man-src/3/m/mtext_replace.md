---
title: "mtext_replace(3)"
name: "mtext_replace"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_replace/"
description: "mtext_replace –"
---

<p>mtext_replace –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_replace (MText * mt1, int from1, int to1, MText * mt2, int from2, int to2)</code></pre><h2>DESCRIPTION</h2>
<p>Replace sub-text of M-text with another. The <b>mtext_replace()</b> function replaces sub-text of M-text <b>mt1</b> between <b>from1</b> (inclusive) and <b>to1</b> (exclusive) with the sub-text of M-text <b>mt2</b> between <b>from2</b> (inclusive) and <b>to2</b> (exclusive). The new sub-text inherits text properties of the old sub-text.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mtext_replace()</b> returns 0. Otherwise, it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_MTEXT<b>,</b> MERROR_RANGE</p> <h2>SEE ALSO</h2>
<p><b>mtext_insert()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
