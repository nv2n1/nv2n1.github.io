---
title: "mtext_lowercase(3)"
name: "mtext_lowercase"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_lowercase/"
description: "mtext_lowercase –"
---

<p>mtext_lowercase –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_lowercase (MText * mt)</code></pre><h2>DESCRIPTION</h2>
<p>Lowercase an M-text. The <b>mtext_lowercase()</b> function destructively converts each character in M-text <b>mt</b> to lowercase. Adjacent characters in <b>mt</b> may affect the case conversion. If the Mlanguage text property is attached to <b>mt</b>, it may also affect the conversion. The length of <b>mt</b> may change. Characters that cannot be converted to lowercase is left unchanged. All the text properties are inherited.</p> <h2>RETURN VALUE</h2>
<p>This function returns the length of the updated <b>mt</b>.</p> <h2>SEE ALSO</h2>
<p><b>mtext_titlecase()</b>, <b>mtext_uppercase()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
