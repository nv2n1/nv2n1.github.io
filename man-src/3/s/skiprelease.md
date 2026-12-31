---
title: "skiprelease(3)"
name: "skiprelease"
section: "3"
letter: "s"
url: "/docs/linux/man/3-skiprelease/"
description: "skipRelease – release lock on value."
---

<p>skipRelease – release lock on value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/skiplist.h&gt;
void skipRelease(skipList list, void *lock);</code></pre><h2>ARGUMENTS</h2>
<p>list - list containing value to release. <br/> lock - lock to release.</p>
 <h2>DESCRIPTION</h2>
<p>Releases the lock on the value associated with &lt;lock&gt;. Once the lock is released, the freeValue callback can be called and the item freed (see skipNewList()).</p>
<p>MT-Level: Safe if &lt;list&gt; thread-safe.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-skipdelete/">skipDelete</a></b>(3), <b><a href="/docs/linux/man/3-skipfreelist/">skipFreeList</a></b>(3), <b><a href="/docs/linux/man/3-skiprelease/">skipRelease</a></b>(3), <b><a href="/docs/linux/man/3-skipinsert/">skipInsert</a></b>(3), <b><a href="/docs/linux/man/3-skipsearch/">skipSearch</a></b>(3), <b><a href="/docs/linux/man/3-skipnext/">skipNext</a></b>(3), <b>skipNewList</b></p>
