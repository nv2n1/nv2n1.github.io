---
title: "msymbol_as_managing_key(3)"
name: "msymbol_as_managing_key"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msymbol_as_managing_key/"
description: "msymbol_as_managing_key –"
---

<p>msymbol_as_managing_key –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MSymbol msymbol_as_managing_key (const char * name)</code></pre><h2>DESCRIPTION</h2>
<p>Create a managing key. The <b>msymbol_as_managing_key()</b> function returns a newly created managing key whose name is <b>name</b>. It there already exists a symbol of name <b>name</b>, it returns <b>Mnil</b>.</p>
<p>Symbols whose name starts by two spaces are reserved by the m17n library, and are used by the library only internally.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, this function returns the created symbol. Otherwise, it returns <b>Mnil</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_SYMBOL</p> <h2>SEE ALSO</h2>
<p><b>msymbol()</b>, <b>msymbol_exist()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
