---
title: "dictmodifyvalue(3)"
name: "dictmodifyvalue"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dictmodifyvalue/"
description: "dictModifyValue – create/modify an item."
---

<p>dictModifyValue – create/modify an item.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/dict.h&gt;
NEOERR *dictModifyValue(dictCtx dict, const char *id, dictNewValueCB new_cb, 
                     dictUpdateValueCB update, void *rock);</code></pre><h2>ARGUMENTS</h2>
<p>dict - dictionary to add pair to. <br/> id - identifier of value <br/> new - function to call to create new value (may be NULL) <br/> update - function to call to modify value (if NULL, the old <br/> value is freed, and &lt;new&gt; is used) <br/> rock - context to pass to &lt;new&gt; or &lt;update&gt;.</p>
 <h2>DESCRIPTION</h2>
<p>Finds &lt;id&gt;'s value and calls &lt;update&gt;. If &lt;id&gt; is not in &lt;dict&gt;, calls &lt;new&gt; to obtain a new value.</p>
<p>MT-Level: Safe if &lt;dict&gt; thread-safe.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dictdestroy/">dictDestroy</a></b>(3), <b><a href="/docs/linux/man/3-dictcleanup/">dictCleanup</a></b>(3), <b><a href="/docs/linux/man/3-dictreleaselock/">dictReleaseLock</a></b>(3), <b><a href="/docs/linux/man/3-dictremove/">dictRemove</a></b>(3), <b><a href="/docs/linux/man/3-dictnext/">dictNext</a></b>(3), <b><a href="/docs/linux/man/3-dictcreate/">dictCreate</a></b>(3), <b><a href="/docs/linux/man/3-dictsetvalue/">dictSetValue</a></b>(3), <b><a href="/docs/linux/man/3-dictmodifyvalue/">dictModifyValue</a></b>(3), <b>dictSearch</b></p>
