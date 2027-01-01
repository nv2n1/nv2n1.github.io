---
title: "mtext_ref_char(3)"
name: "mtext_ref_char"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_ref_char/"
description: "mtext_ref_char –"
---

<p>mtext_ref_char –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_ref_char (MText * mt, int pos)</code></pre><h2>DESCRIPTION</h2>
<p>Return the character at the specified position in an M-text. The <b>mtext_ref_char()</b> function returns the character at <b>pos</b> in M-text <b>mt</b>. If an error is detected, it returns -1 and assigns an error code to the external variable <b>merror_code</b>.</p> <h2>ERRORS</h2>
<p>MERROR_RANGE</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
