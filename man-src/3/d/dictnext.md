---
title: "dictnext(3)"
name: "dictnext"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dictnext/"
description: "dictNext – search for next value in dictionary."
---

<p>dictNext – search for next value in dictionary.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/dict.h&gt;
void *dictNext(dictCtx dict, char **id, void **plock);</code></pre><h2>ARGUMENTS</h2>
<p>dict - dictionary to iterate over. <br/> id - pointer to identifier of last item found, or <br/> pointer to NULL to retrieve first. <br/> plock - place for value lock (or NULL).</p>
 <h2>DESCRIPTION</h2>
<p>Can be used to iterate through values in the dictionary. The order is the order of the hash of the ids, which isn't usefully externally. Will return the value if found, or NULL if not. If &lt;plock&gt; is non-NULL, then the lock returned in &lt;plock&gt; will be associated with the returned value. Until this lock is passed to dictReleaseLock(), the value will not be passed to the dictCleanupFunc callback (see dictCleanup()).</p>
<p>MT-Level: Safe if &lt;dict&gt; thread-safe.</p>
 <h2>RETURN VALUE</h2>
<p>plock - set to value lock. <br/> id - pointer to id of found value</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dictdestroy/">dictDestroy</a></b>(3), <b><a href="/docs/linux/man/3-dictcleanup/">dictCleanup</a></b>(3), <b><a href="/docs/linux/man/3-dictreleaselock/">dictReleaseLock</a></b>(3), <b><a href="/docs/linux/man/3-dictremove/">dictRemove</a></b>(3), <b><a href="/docs/linux/man/3-dictnext/">dictNext</a></b>(3), <b><a href="/docs/linux/man/3-dictcreate/">dictCreate</a></b>(3), <b><a href="/docs/linux/man/3-dictsetvalue/">dictSetValue</a></b>(3), <b><a href="/docs/linux/man/3-dictmodifyvalue/">dictModifyValue</a></b>(3), <b>dictSearch</b></p>
