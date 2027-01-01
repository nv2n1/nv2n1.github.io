---
title: "mdatabase_define(3)"
name: "mdatabase_define"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdatabase_define/"
description: "mdatabase_define –"
---

<p>mdatabase_define –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MDatabase* mdatabase_define (MSymbol tag0, MSymbol tag1, MSymbol tag2, MSymbol tag3, void *(*)(MSymbol *, void *) loader, void * extra_info)</code></pre><h2>DESCRIPTION</h2>
<p>Define a data of the m17n database. The <b>mdatabase_define()</b> function defines a data that has tags <b>tag0</b> through <b>tag3</b> and additional information <b>extra_info</b>.</p>
<p><b>loader</b> is a pointer to a function that loads the data from the database. This function is called from the <b>mdatabase_load()</b> function with the two arguments <b>tags</b> and <b>extra_info</b>. Here, <b>tags</b> is the array of <b>tag0</b> through <b>tag3</b>.</p>
<p>If <b>loader</b> is NULL, the default loader of the m17n library is used. In this case, <b>extra_info</b> must be a string specifying a filename that contains the data.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mdatabase_define()</b> returns a pointer to the defined data, which can be used as an argument to <b>mdatabase_load()</b>. Otherwise, it returns NULL<b>.</b>
</p> <h2>SEE ALSO</h2>
<p><b>mdatabase_load()</b>, <b>mdatabase_define()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
