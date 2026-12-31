---
title: "dictreleaselock(3)"
name: "dictreleaselock"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dictreleaselock/"
description: "dictReleaseLock – release lock on value."
---

<p>dictReleaseLock – release lock on value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/dict.h&gt;
void dictReleaseLock(dictCtx dict, void *lock);</code></pre><h2>ARGUMENTS</h2>
<p>dict - dictionary containing value to release. <br/> lock - lock to release.</p>
 <h2>DESCRIPTION</h2>
<p>Releases the lock on the value associated with &lt;lock&gt;. Once the lock is released, the dictCleanupFunc callback can be called for the value (see dictCleanup()).</p>
<p>MT-Level: Safe if &lt;dict&gt; thread-safe.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dictdestroy/">dictDestroy</a></b>(3), <b><a href="/docs/linux/man/3-dictcleanup/">dictCleanup</a></b>(3), <b><a href="/docs/linux/man/3-dictreleaselock/">dictReleaseLock</a></b>(3), <b><a href="/docs/linux/man/3-dictremove/">dictRemove</a></b>(3), <b><a href="/docs/linux/man/3-dictnext/">dictNext</a></b>(3), <b><a href="/docs/linux/man/3-dictcreate/">dictCreate</a></b>(3), <b><a href="/docs/linux/man/3-dictsetvalue/">dictSetValue</a></b>(3), <b><a href="/docs/linux/man/3-dictmodifyvalue/">dictModifyValue</a></b>(3), <b>dictSearch</b></p>
