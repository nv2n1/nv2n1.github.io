---
title: "mtext_get_properties(3)"
name: "mtext_get_properties"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_get_properties/"
description: "mtext_get_properties –"
---

<p>mtext_get_properties –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_get_properties (MText * mt, int pos, MSymbol key, MTextProperty ** props, int num)</code></pre><h2>DESCRIPTION</h2>
<p>Get multiple text properties. The <b>mtext_get_properties()</b> function searches the character at <b>pos</b> in M-text <b>mt</b> for properties whose key is <b>key</b>. If such properties are found, they are stored in the memory area pointed to by <b>props</b>. <b>num</b> limits the maximum number of stored properties.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mtext_get_properties()</b> returns the number of actually stored properties. If the character at <b>pos</b> does not have a property whose key is <b>key</b>, the return value is 0. If an error is detected, <b>mtext_get_properties()</b> returns -1 and assigns an error code to the external variable <b>merror_code</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
