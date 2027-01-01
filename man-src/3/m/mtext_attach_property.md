---
title: "mtext_attach_property(3)"
name: "mtext_attach_property"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_attach_property/"
description: "mtext_attach_property –"
---

<p>mtext_attach_property –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_attach_property (MText * mt, int from, int to, MTextProperty * prop)</code></pre><h2>DESCRIPTION</h2>
<p>Attach a text property to an M-text. The <b>mtext_attach_property()</b> function attaches text property <b>prop</b> to the range between <b>from</b> and <b>to</b> in M-text <b>mt</b>. If <b>prop</b> is already attached to an M-text, it is detached before attached to <b>mt</b>.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mtext_attach_property()</b> returns 0. Otherwise it returns -1 and assigns an error code to the external variable <b>merror_code</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
