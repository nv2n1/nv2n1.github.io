---
title: "mtext_duplicate(3)"
name: "mtext_duplicate"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_duplicate/"
description: "mtext_duplicate –"
---

<p>mtext_duplicate –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* mtext_duplicate (MText * mt, int from, int to)</code></pre><h2>DESCRIPTION</h2>
<p>Create a new M-text from a part of an existing M-text. The <b>mtext_duplicate()</b> function creates a copy of sub-text of M-text <b>mt</b>, starting at <b>from</b> (inclusive) and ending at <b>to</b> (exclusive) while inheriting all the text properties of <b>mt</b>. <b>mt</b> itself is not modified.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mtext_duplicate()</b> returns a pointer to the created M-text. If an error is detected, it returns NULL and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_RANGE</p> <h2>SEE ALSO</h2>
<p><b>mtext_dup()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
