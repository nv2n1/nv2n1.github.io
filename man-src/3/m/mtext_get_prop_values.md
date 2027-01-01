---
title: "mtext_get_prop_values(3)"
name: "mtext_get_prop_values"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_get_prop_values/"
description: "mtext_get_prop_values –"
---

<p>mtext_get_prop_values –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_get_prop_values (MText * mt, int pos, MSymbol key, void ** values, int num)</code></pre><h2>DESCRIPTION</h2>
<p>Get multiple values of a text property. The <b>mtext_get_prop_values()</b> function searches the character at <b>pos</b> in M-text <b>mt</b> for the property whose key is <b>key</b>. If such a property is found, its values are stored in the memory area pointed to by <b>values</b>. <b>num</b> limits the maximum number of stored values.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mtext_get_prop_values()</b> returns the number of actually stored values. If the character at <b>pos</b> does not have a property whose key is <b>key</b>, the return value is 0. If an error is detected, <b>mtext_get_prop_values()</b> returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_RANGE<b>,</b> MERROR_SYMBOL</p> <h2>SEE ALSO</h2>
<p><b>mtext_get_prop()</b>, <b>mtext_put_prop()</b>, <b>mtext_put_prop_values()</b>, <b>mtext_push_prop()</b>, <b>mtext_pop_prop()</b>, <b>mtext_prop_range()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
