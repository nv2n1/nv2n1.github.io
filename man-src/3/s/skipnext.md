---
title: "skipnext(3)"
name: "skipnext"
section: "3"
letter: "s"
url: "/docs/linux/man/3-skipnext/"
description: "skipNext – find next item."
---

<p>skipNext – find next item.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/skiplist.h&gt;
void *skipNext(skipList list, UINT32 *pkey, void **plock);</code></pre><h2>ARGUMENTS</h2>
<p>list - list to search in. <br/> pkey - pointer to previous key (0 to start). <br/> plock - place for value lock (or NULL).</p>
 <h2>DESCRIPTION</h2>
<p>Searches in list &lt;list&gt; for item with key next larger that the one in &lt;pkey&gt;, and returns its value if found, or NULL if not. If &lt;plock&gt; is non-NULL, then the lock returned in &lt;plock&gt; will be associated with the returned value. Until this lock is passed to skipRelease(), the value will not be freed with the freeValue callback (see skipNewList()).</p>
<p>MT-Level: Safe if &lt;list&gt; thread-safe.</p>
 <h2>RETURN VALUE</h2>
<p>pkey - set to new key. <br/> plock - set to value lock.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-skipdelete/">skipDelete</a></b>(3), <b><a href="/docs/linux/man/3-skipfreelist/">skipFreeList</a></b>(3), <b><a href="/docs/linux/man/3-skiprelease/">skipRelease</a></b>(3), <b><a href="/docs/linux/man/3-skipinsert/">skipInsert</a></b>(3), <b><a href="/docs/linux/man/3-skipsearch/">skipSearch</a></b>(3), <b><a href="/docs/linux/man/3-skipnext/">skipNext</a></b>(3), <b>skipNewList</b></p>
