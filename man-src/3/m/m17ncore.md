---
title: "m17nCore(3)"
name: "m17ncore"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17ncore/"
description: "m17nCore_-_CORE – – API provided by libm17n-core.so"
---

<p>m17nCore_-_CORE – - API provided by libm17n-core.so</p>

 <h2>SYNOPSIS</h2>
<h3>Modules</h3><p>Managed Object Objects managed by the reference count " Symbol Symbol objects and API for them. Property List Character Character objects and API for them. Chartable Chartable objects and API for them. M-text M-text objects and API for them. Text Property Function to handle text properties. Database The m17n database and API for it.</p><h3>Macros</h3><pre><code>#define M17N_FUNC(func) ((M17NFunc) (func))
Wrapper for a generic function type.</code></pre><h3>Typedefs</h3><pre><code>typedef void(* M17NFunc) (void)
Generic function type.</code></pre><h2>Detailed Description</h2>
<p>API provided by libm17n-core.so</p>

 <h2>Macro Definition Documentation</h2> <h3>#define M17N_FUNC(func) ((<b>M17NFunc</b>) (func))</h3>
<p>Wrapper for a generic function type. The macro <b>M17N_FUNC()</b> casts a function to the type <b>M17NFunc</b>.</p>
 <h2>Typedef Documentation</h2> <h3>typedef void(* M17NFunc) (void)</h3>
<p>Generic function type. <b>M17NFunc</b> is a generic function type for setting a function pointer as a value of #MSymbol property or <b>MPlist</b>. <br/>
</p>
<p><b>SEE ALSO</b></p>

<p><b>msymbol_put_func()</b>, <b>msymbol_get_func()</b>, <b>mplist_put_func()</b>, <b>mplist_get_func()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
