---
title: "mchar_define_property(3)"
name: "mchar_define_property"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mchar_define_property/"
description: "mchar_define_property –"
---

<p>mchar_define_property –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MSymbol mchar_define_property (const char * name, MSymbol type)</code></pre><h2>DESCRIPTION</h2>
<p>Define a character property. The <b>mchar_define_property()</b> function searches the m17n database for a data whose tags are &lt;<b>Mchar_table</b>, <b>type</b>, <b>sym</b>&gt;. Here, <b>sym</b> is a symbol whose name is <b>name</b>. <b>type</b> must be <b>Mstring</b>, <b>Mtext</b>, <b>Msymbol</b>, <b>Minteger</b>, or <b>Mplist</b>.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mchar_define_property()</b> returns <b>sym</b>. Otherwise it returns <b>Mnil</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_DB</p> <h2>SEE ALSO</h2>
<p><b>mchar_get_prop()</b>, <b>mchar_put_prop()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
