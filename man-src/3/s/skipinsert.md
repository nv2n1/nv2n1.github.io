---
title: "skipinsert(3)"
name: "skipinsert"
section: "3"
letter: "s"
url: "/docs/linux/man/3-skipinsert/"
description: "skipInsert – insert an item."
---

<p>skipInsert – insert an item.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/skiplist.h&gt;
NEOERR *skipInsert(skipList list, UINT32 key, void *value, int allowUpdate);</code></pre><h2>ARGUMENTS</h2>
<p>list - list to add pair to. <br/> key - key identifying &lt;value&gt;. <br/> value - value to store (may NOT be NULL)</p>
 <h2>DESCRIPTION</h2>
<p>Inserts the &lt;key&gt;/&lt;value&gt; pair into the &lt;list&gt;. Key values 0 and -1 are reserved (and illegal). If key is already in list, and &lt;allowUpdate&gt; is true, value is updated, otherwise SKIPERR_EXISTS is returned.</p>
<p>MT-Level: Safe if &lt;list&gt; thread-safe.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-skipdelete/">skipDelete</a></b>(3), <b><a href="/docs/linux/man/3-skipfreelist/">skipFreeList</a></b>(3), <b><a href="/docs/linux/man/3-skiprelease/">skipRelease</a></b>(3), <b><a href="/docs/linux/man/3-skipinsert/">skipInsert</a></b>(3), <b><a href="/docs/linux/man/3-skipsearch/">skipSearch</a></b>(3), <b><a href="/docs/linux/man/3-skipnext/">skipNext</a></b>(3), <b>skipNewList</b></p>
