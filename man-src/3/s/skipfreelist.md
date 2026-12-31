---
title: "skipfreelist(3)"
name: "skipfreelist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-skipfreelist/"
description: "skipFreeList – free a skip list."
---

<p>skipFreeList – free a skip list.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/skiplist.h&gt;
void skipFreeList(skipList list);</code></pre><h2>ARGUMENTS</h2>
<p>list - list to free.</p>
 <h2>DESCRIPTION</h2>
<p>Release all resources used by &lt;list&gt; including all key/value pairs.</p>
<p>MT-Level: Safe for unique &lt;list&gt;.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-skipdelete/">skipDelete</a></b>(3), <b><a href="/docs/linux/man/3-skipfreelist/">skipFreeList</a></b>(3), <b><a href="/docs/linux/man/3-skiprelease/">skipRelease</a></b>(3), <b><a href="/docs/linux/man/3-skipinsert/">skipInsert</a></b>(3), <b><a href="/docs/linux/man/3-skipsearch/">skipSearch</a></b>(3), <b><a href="/docs/linux/man/3-skipnext/">skipNext</a></b>(3), <b>skipNewList</b></p>
