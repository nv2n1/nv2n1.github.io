---
title: "mtext_set_char(3)"
name: "mtext_set_char"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_set_char/"
description: "mtext_set_char –"
---

<p>mtext_set_char –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_set_char (MText * mt, int pos, int c)</code></pre><h2>DESCRIPTION</h2>
<p>Store a character into an M-text. The <b>mtext_set_char()</b> function sets character <b>c</b>, which has no text properties, at <b>pos</b> in M-text <b>mt</b>.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mtext_set_char()</b> returns 0. Otherwise it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_RANGE</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
