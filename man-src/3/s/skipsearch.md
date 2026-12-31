---
title: "skipsearch(3)"
name: "skipsearch"
section: "3"
letter: "s"
url: "/docs/linux/man/3-skipsearch/"
description: "skipSearch – search a skip list."
---

<p>skipSearch – search a skip list.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/skiplist.h&gt;
void *skipSearch(skipList list, UINT32 key, void **plock);</code></pre><h2>ARGUMENTS</h2>
<p>list - list to search in. <br/> key - key to look for. <br/> plock - place for value lock (or NULL).</p>
 <h2>DESCRIPTION</h2>
<p>Searches for &lt;key&gt; in &lt;list&gt;, and returns value if found, or NULL if not. If &lt;plock&gt; is non-NULL, then the lock returned in &lt;plock&gt; will be associated with the returned value. Until this lock is passed to skipRelease(), the value will not be freed with the freeValue callback (see skipNewList()).</p>
<p>MT-Level: Safe if &lt;list&gt; thread-safe.</p>
 <h2>RETURN VALUE</h2>
<p>plock - set to value lock.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-skipdelete/">skipDelete</a></b>(3), <b><a href="/docs/linux/man/3-skipfreelist/">skipFreeList</a></b>(3), <b><a href="/docs/linux/man/3-skiprelease/">skipRelease</a></b>(3), <b><a href="/docs/linux/man/3-skipinsert/">skipInsert</a></b>(3), <b><a href="/docs/linux/man/3-skipsearch/">skipSearch</a></b>(3), <b><a href="/docs/linux/man/3-skipnext/">skipNext</a></b>(3), <b>skipNewList</b></p>
