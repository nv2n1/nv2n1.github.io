---
title: "mtext_put_prop_values(3)"
name: "mtext_put_prop_values"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_put_prop_values/"
description: "mtext_put_prop_values –"
---

<p>mtext_put_prop_values –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_put_prop_values (MText * mt, int from, int to, MSymbol key, void ** values, int num)</code></pre><h2>DESCRIPTION</h2>
<p>Set multiple text properties with the same key. The <b>mtext_put_prop_values()</b> function sets a text property to the characters between <b>from</b> (inclusive) and <b>to</b> (exclusive) in M-text <b>mt</b>. <b>key</b> and <b>values</b> specify the key and the values of the text property. <b>num</b> specifies the number of property values to be set.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mtext_put_prop_values()</b> returns 0. Otherwise it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_RANGE<b>,</b> MERROR_SYMBOL</p> <h2>SEE ALSO</h2>
<p><b>mtext_put_prop()</b>, <b>mtext_get_prop()</b>, <b>mtext_get_prop_values()</b>, <b>mtext_push_prop()</b>, <b>mtext_pop_prop()</b>, <b>mtext_prop_range()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
