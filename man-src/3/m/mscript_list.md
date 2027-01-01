---
title: "mscript_list(3)"
name: "mscript_list"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mscript_list/"
description: "mscript_list –"
---

<p>mscript_list –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist* mscript_list (void)</code></pre><h2>DESCRIPTION</h2>
<p>List script names. The <b>mscript_list()</b> funciton returns a well-formed plist whose keys are <b>Msymbol</b> and values are symbols whose names are script names.</p> <h2>RETURN VALUE</h2>
<p>This function returns a plist. The caller should free it by <b>m17n_object_unref()</b>.</p> <h2>SEE ALSO</h2>
<p><b>mscript_language_list()</b>, <b>mlanguage_list()</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
