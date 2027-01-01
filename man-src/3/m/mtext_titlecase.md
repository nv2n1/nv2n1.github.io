---
title: "mtext_titlecase(3)"
name: "mtext_titlecase"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_titlecase/"
description: "mtext_titlecase –"
---

<p>mtext_titlecase –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_titlecase (MText * mt)</code></pre><h2>DESCRIPTION</h2>
<p>Titlecase an M-text. The <b>mtext_titlecase()</b> function destructively converts the first character with the cased property in M-text <b>mt</b> to titlecase and the others to lowercase. The length of <b>mt</b> may change. If the character cannot be converted to titlecase, it is left unchanged. All the text properties are inherited.</p> <h2>RETURN VALUE</h2>
<p>This function returns the length of the updated <b>mt</b>.</p> <h2>SEE ALSO</h2>
<p><b>mtext_lowercase()</b>, <b>mtext_uppercase()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
