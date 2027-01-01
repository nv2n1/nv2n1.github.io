---
title: "msymbol_put_func(3)"
name: "msymbol_put_func"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msymbol_put_func/"
description: "msymbol_put_func –"
---

<p>msymbol_put_func –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int msymbol_put_func (MSymbol symbol, MSymbol key, M17NFunc func)</code></pre><h2>DESCRIPTION</h2>
<p>Set the value (function pointer) of a symbol property. The <b>msymbol_put_func()</b> function is similar to <b>msymbol_put()</b> but for setting function pointer <b>func</b> as the property value of <b>symbol</b> for key <b>key</b>.</p> <h2>SEE ALSO</h2>
<p><b>msymbol_put()</b>, <b>M17N_FUNC()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
