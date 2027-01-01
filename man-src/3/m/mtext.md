---
title: "mtext(3)"
name: "mtext"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext/"
description: "mtext –"
---

<p>mtext –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* mtext ()</code></pre><h2>DESCRIPTION</h2>
<p>Allocate a new M-text. The <b>mtext()</b> function allocates a new M-text of length 0 and returns a pointer to it. The allocated M-text will not be freed unless the user explicitly does so with the <b>m17n_object_unref()</b> function.</p> <h2>SEE ALSO</h2>
<p><b>m17n_object_unref()</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
