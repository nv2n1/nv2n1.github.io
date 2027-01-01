---
title: "msymbol_put(3)"
name: "msymbol_put"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msymbol_put/"
description: "msymbol_put –"
---

<p>msymbol_put –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int msymbol_put (MSymbol symbol, MSymbol key, void * val)</code></pre><h2>DESCRIPTION</h2>
<p>Set the value of a symbol property. The <b>msymbol_put()</b> function assigns <b>val</b> to the value of the symbol property that belongs to <b>symbol</b> and whose key is <b>key</b>. If the symbol property already has a value, <b>val</b> overwrites the old one. Both <b>symbol</b> and <b>key</b> must not be <b>Mnil</b>.</p>
<p>If <b>key</b> is a managing key, <b>val</b> must be a managed object. In this case, the reference count of the old value, if not NULL, is decremented by one, and that of <b>val</b> is incremented by one.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>msymbol_put()</b> returns 0. Otherwise it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_SYMBOL</p> <h2>SEE ALSO</h2>
<p><b>msymbol_get()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
