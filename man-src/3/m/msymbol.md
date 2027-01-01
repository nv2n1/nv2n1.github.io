---
title: "msymbol(3)"
name: "msymbol"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msymbol/"
description: "msymbol –"
---

<p>msymbol –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MSymbol msymbol (const char * name)</code></pre><h2>DESCRIPTION</h2>
<p>Get a symbol. The <b>msymbol()</b> function returns the canonical symbol whose name is <b>name</b>. If there is none, one is created. The created one is not a managing key.</p>
<p>Symbols whose name starts by two spaces are reserved by the m17n library, and are used by the library only internally.</p> <h2>RETURN VALUE</h2>
<p>This function returns the found or created symbol.</p> <h2>ERRORS</h2>
<p>This function never fails.
</p> <h2>SEE ALSO</h2>
<p><b>msymbol_as_managing_key()</b>, <b>msymbol_name()</b>, <b>msymbol_exist()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
