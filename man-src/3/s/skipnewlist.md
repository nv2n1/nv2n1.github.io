---
title: "skipnewlist(3)"
name: "skipnewlist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-skipnewlist/"
description: "skipNewList – create a skip list."
---

<p>skipNewList – create a skip list.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/skiplist.h&gt;
NEOERR *skipNewList(skipList *skip, int threaded, int root, int maxLevel,
                     int flushLimit, skipFreeValue freeValue, void *ctx);</code></pre><h2>ARGUMENTS</h2>
<p>threaded - true if list should be thread-safe. <br/> root - performance parameter (see above). <br/> maxLevel - performance parameter (see above). <br/> flushLimit - max deleted items to keep cached before <br/> forcing a flush. <br/> freeValue - callback made whenever a value is flushed. <br/> ctx - context to pass to &lt;freeValue&gt;.</p>
 <h2>DESCRIPTION</h2>
<p>Returns a new skip list. If &lt;threaded&gt; is true, list is multi-thread safe. &lt;root&gt; and &lt;maxLevel&gt; determine performance and expected size (see discussion above). &lt;flushLimit&gt; is for threaded lists and determines the maximum number of deleted items to keep cached during concurrent searches. Once the limit is reached, new concurrent reads are blocked until all deleted items are flushed.</p>
<p>MT-Level: Safe.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-skipdelete/">skipDelete</a></b>(3), <b><a href="/docs/linux/man/3-skipfreelist/">skipFreeList</a></b>(3), <b><a href="/docs/linux/man/3-skiprelease/">skipRelease</a></b>(3), <b><a href="/docs/linux/man/3-skipinsert/">skipInsert</a></b>(3), <b><a href="/docs/linux/man/3-skipsearch/">skipSearch</a></b>(3), <b><a href="/docs/linux/man/3-skipnext/">skipNext</a></b>(3), <b>skipNewList</b></p>
