---
title: "mtext_get_prop_keys(3)"
name: "mtext_get_prop_keys"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_get_prop_keys/"
description: "mtext_get_prop_keys –"
---

<p>mtext_get_prop_keys –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_get_prop_keys (MText * mt, int pos, MSymbol ** keys)</code></pre><h2>DESCRIPTION</h2>
<p>Get a list of text property keys at a position of an M-text. The <b>mtext_get_prop_keys()</b> function creates an array whose elements are the keys of text properties found at position <b>pos</b> in M-text <b>mt</b>, and sets *<b>keys</b> to the address of the created array. The user is responsible to free the memory allocated for the array.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mtext_get_prop_keys()</b> returns the length of the key list. Otherwise it returns -1 and assigns an error code to the external variable <b>merror_code</b>.</p> <h2>ERRORS</h2>
<p>MERROR_RANGE</p> <h2>SEE ALSO</h2>
<p><b>mtext_get_prop()</b>, <b>mtext_put_prop()</b>, <b>mtext_put_prop_values()</b>, <b>mtext_get_prop_values()</b>, <b>mtext_push_prop()</b>, <b>mtext_pop_prop()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
