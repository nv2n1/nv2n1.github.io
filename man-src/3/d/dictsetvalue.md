---
title: "dictsetvalue(3)"
name: "dictsetvalue"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dictsetvalue/"
description: "dictSetValue – set/reset an items value."
---

<p>dictSetValue – set/reset an items value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/dict.h&gt;
NEOERR *dictSetValue(dictCtx dict, const char *id, void *value);</code></pre><h2>ARGUMENTS</h2>
<p>dict - dictionary to add pair to. <br/> id - identifier to insert/update <br/> value - value to store (may NOT be NULL)</p>
 <h2>DESCRIPTION</h2>
<p>Updates the &lt;id&gt;/&lt;value&gt; pair into &lt;dict&gt;. If &lt;id&gt; is not in &lt;dict&gt;, it is created.</p>
<p>MT-Level: Safe if &lt;dict&gt; thread-safe.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dictdestroy/">dictDestroy</a></b>(3), <b><a href="/docs/linux/man/3-dictcleanup/">dictCleanup</a></b>(3), <b><a href="/docs/linux/man/3-dictreleaselock/">dictReleaseLock</a></b>(3), <b><a href="/docs/linux/man/3-dictremove/">dictRemove</a></b>(3), <b><a href="/docs/linux/man/3-dictnext/">dictNext</a></b>(3), <b><a href="/docs/linux/man/3-dictcreate/">dictCreate</a></b>(3), <b><a href="/docs/linux/man/3-dictsetvalue/">dictSetValue</a></b>(3), <b><a href="/docs/linux/man/3-dictmodifyvalue/">dictModifyValue</a></b>(3), <b>dictSearch</b></p>
