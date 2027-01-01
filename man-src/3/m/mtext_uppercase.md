---
title: "mtext_uppercase(3)"
name: "mtext_uppercase"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_uppercase/"
description: "mtext_uppercase –"
---

<p>mtext_uppercase –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_uppercase (MText * mt)</code></pre><h2>DESCRIPTION</h2>
<p>Uppercase an M-text. The <b>mtext_uppercase()</b> function destructively converts each character in M-text <b>mt</b> to uppercase. Adjacent characters in <b>mt</b> may affect the case conversion. If the Mlanguage text property is attached to <b>mt</b>, it may also affect the conversion. The length of <b>mt</b> may change. Characters that cannot be converted to uppercase is left unchanged. All the text properties are inherited.</p> <h2>RETURN VALUE</h2>
<p>This function returns the length of the updated <b>mt</b>.</p> <h2>SEE ALSO</h2>
<p><b>mtext_lowercase()</b>, <b>mtext_titlecase()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
