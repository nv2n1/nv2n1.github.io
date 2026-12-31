---
title: "dictcreate(3)"
name: "dictcreate"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dictcreate/"
description: "dictCreate – create new dictionary."
---

<p>dictCreate – create new dictionary.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/dict.h&gt;
NEOERR *dictCreate(dictCtx *dict, BOOL threaded, UINT32 root, UINT32 maxLevel, 
    UINT32 flushLimit, BOOL useCase, 
    dictFreeValueFunc freeValue, void *freeRock);</code></pre><h2>ARGUMENTS</h2>
<p>threaded - true if list should be thread-safe. <br/> root - performance parameter (see above). <br/> maxLevel - performance parameter (see above). <br/> flushLimit - max deleted items to keep cached before <br/> forcing a flush. <br/> useCase - true to be case sensitive in identifiers <br/> freeValue - callback when freeing a value <br/> freeRock - context for freeValue callback</p>
 <h2>DESCRIPTION</h2>
<p>Returns a dictionary. If &lt;threaded&gt; is true, list is multi-thread safe. &lt;root&gt;, &lt;maxLevel&gt;, and &lt;flushLimit&gt; act as for skipNewList() (see skiplist.h)</p>
<p>MT-Level: Safe.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dictdestroy/">dictDestroy</a></b>(3), <b><a href="/docs/linux/man/3-dictcleanup/">dictCleanup</a></b>(3), <b><a href="/docs/linux/man/3-dictreleaselock/">dictReleaseLock</a></b>(3), <b><a href="/docs/linux/man/3-dictremove/">dictRemove</a></b>(3), <b><a href="/docs/linux/man/3-dictnext/">dictNext</a></b>(3), <b><a href="/docs/linux/man/3-dictcreate/">dictCreate</a></b>(3), <b><a href="/docs/linux/man/3-dictsetvalue/">dictSetValue</a></b>(3), <b><a href="/docs/linux/man/3-dictmodifyvalue/">dictModifyValue</a></b>(3), <b>dictSearch</b></p>
