---
title: "PS_get_opaque(3)"
name: "ps_get_opaque"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_get_opaque/"
description: "PS_get_opaque – Returns pointer which has been passed to PS_new2()"
---

<p>PS_get_opaque – Returns pointer which has been passed to PS_new2()</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void * PS_get_opaque(PSDoc *psdoc)</code></pre><h2>DESCRIPTION</h2>
<p>When creating a new document with PS_new2(3), one can pass user data which is stored internally and passed to every call of the errorhandler. This data can be later retrieved with this function.</p> <h2>RETURN VALUE</h2>
<p>The pointer which has been passed to PS_new2().</p> <h2>SEE ALSO</h2>
<p>PS_new2(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
