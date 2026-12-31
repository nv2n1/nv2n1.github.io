---
title: "dictdestroy(3)"
name: "dictdestroy"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dictdestroy/"
description: "dictDestroy – destroy dictionary."
---

<p>dictDestroy – destroy dictionary.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/dict.h&gt;
void dictDestroy(dictCtx dict);</code></pre><h2>ARGUMENTS</h2>
<p>dict - dictionary to destroy</p>
 <h2>DESCRIPTION</h2>
<p>Release all resources used by &lt;dict&gt;.</p>
<p>MT-Level: Safe for unique &lt;dict&gt;.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dictdestroy/">dictDestroy</a></b>(3), <b><a href="/docs/linux/man/3-dictcleanup/">dictCleanup</a></b>(3), <b><a href="/docs/linux/man/3-dictreleaselock/">dictReleaseLock</a></b>(3), <b><a href="/docs/linux/man/3-dictremove/">dictRemove</a></b>(3), <b><a href="/docs/linux/man/3-dictnext/">dictNext</a></b>(3), <b><a href="/docs/linux/man/3-dictcreate/">dictCreate</a></b>(3), <b><a href="/docs/linux/man/3-dictsetvalue/">dictSetValue</a></b>(3), <b><a href="/docs/linux/man/3-dictmodifyvalue/">dictModifyValue</a></b>(3), <b>dictSearch</b></p>
