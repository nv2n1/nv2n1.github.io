---
title: "msymbol_exist(3)"
name: "msymbol_exist"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msymbol_exist/"
description: "msymbol_exist –"
---

<p>msymbol_exist –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MSymbol msymbol_exist (const char * name)</code></pre><h2>DESCRIPTION</h2>
<pre>@brief Search for a symbol that has a specified name.
The msymbol_exist() function searches for the symbol whose name
is @b name.
@par Return value:
If such a symbol exists, msymbol_exist() returns that symbol.
Otherwise it returns the predefined symbol #Mnil.
@par Errors:
This function never fails.   
</pre> <h2>SEE ALSO</h2>
<p><b>msymbol_name()</b>, <b>msymbol()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
