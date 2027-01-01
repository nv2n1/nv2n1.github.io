---
title: "mchar_get_prop_table(3)"
name: "mchar_get_prop_table"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mchar_get_prop_table/"
description: "mchar_get_prop_table –"
---

<p>mchar_get_prop_table –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MCharTable* mchar_get_prop_table (MSymbol key, MSymbol * type)</code></pre><h2>DESCRIPTION</h2>
<p>Get the char-table for a character property. The <b>mchar_get_prop_table()</b> function returns a char-table that contains the character property whose key is <b>key</b>. If <b>type</b> is not NULL, this function stores the type of the property in the place pointed by <b>type</b>. See <b>mchar_define_property()</b> for types of character property.</p> <h2>RETURN VALUE</h2>
<p>If <b>key</b> is a valid character property key, this function returns a char-table. Otherwise NULL is retuned.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
