---
title: "mlanguage_list(3)"
name: "mlanguage_list"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlanguage_list/"
description: "mlanguage_list –"
---

<p>mlanguage_list –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist* mlanguage_list (void)</code></pre><h2>DESCRIPTION</h2>
<p>List 3-letter language codes. The <b>mlanguage_list()</b> funciton returns a well-formed plist whose keys are <b>Msymbol</b> and values are symbols whose names are ISO639-2 3-letter language codes.</p> <h2>RETURN VALUE</h2>
<p>This function returns a plist. The caller should free it by <b>m17n_object_unref()</b>.</p> <h2>SEE ALSO</h2>
<p><b>mscript_list()</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
