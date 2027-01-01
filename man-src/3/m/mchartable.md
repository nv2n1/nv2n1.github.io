---
title: "mchartable(3)"
name: "mchartable"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mchartable/"
description: "mchartable –"
---

<p>mchartable –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MCharTable* mchartable (MSymbol key, void * default_value)</code></pre><h2>DESCRIPTION</h2>
<p>Create a new chartable. The <b>mchartable()</b> function creates a new chartable object with symbol <b>key</b> and the default value <b>default_value</b>. If <b>key</b> is a managing key, the elements of the table (including the default value) are managed objects or NULL.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mchartable()</b> returns a pointer to the created chartable. Otherwise it returns NULL and assigns an error code to the external variable <b>merror_code</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
