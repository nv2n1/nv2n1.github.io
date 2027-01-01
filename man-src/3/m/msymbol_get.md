---
title: "msymbol_get(3)"
name: "msymbol_get"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msymbol_get/"
description: "msymbol_get –"
---

<p>msymbol_get –</p>

 <h2>SYNOPSIS</h2>
<pre><code>void* msymbol_get (MSymbol symbol, MSymbol key)</code></pre><h2>DESCRIPTION</h2>
<p>Get the value of a symbol property. The <b>msymbol_get()</b> function searches for the value of the symbol property that belongs to <b>symbol</b> and whose key is <b>key</b>. If <b>symbol</b> has such a symbol property, its value is returned. Otherwise NULL is returned.</p> <h2>RETURN VALUE</h2>
<p>If an error is detected, <b>msymbol_get()</b> returns NULL and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_SYMBOL</p> <h2>SEE ALSO</h2>
<p><b>msymbol_put()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
