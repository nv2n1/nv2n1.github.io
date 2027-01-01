---
title: "mtext_copy(3)"
name: "mtext_copy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_copy/"
description: "mtext_copy –"
---

<p>mtext_copy –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* mtext_copy (MText * mt1, int pos, MText * mt2, int from, int to)</code></pre><h2>DESCRIPTION</h2>
<p>Copy characters in the specified range into an M-text. The <b>mtext_copy()</b> function copies the text between <b>from</b> (inclusive) and <b>to</b> (exclusive) in M-text <b>mt2</b> to the region starting at <b>pos</b> in M-text <b>mt1</b> while inheriting the text properties. The old text in <b>mt1</b> is overwritten and the length of <b>mt1</b> is extended if necessary. <b>mt2</b> is not modified.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mtext_copy()</b> returns a pointer to the modified <b>mt1</b>. Otherwise, it returns NULL and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_RANGE</p> <h2>SEE ALSO</h2>
<p><b>mtext_cpy()</b>, <b>mtext_ncpy()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
