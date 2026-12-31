---
title: "skipdelete(3)"
name: "skipdelete"
section: "3"
letter: "s"
url: "/docs/linux/man/3-skipdelete/"
description: "skipDelete – delete an item."
---

<p>skipDelete – delete an item.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/skiplist.h&gt;
void skipDelete(skipList list, UINT32 key);</code></pre><h2>ARGUMENTS</h2>
<p>list - list to delete item from. <br/> key - key identifying value to delete.</p>
 <h2>DESCRIPTION</h2>
<p>Delete the item associated with &lt;key&gt; from &lt;list&gt;.</p>
<p>MT-Level: Safe if &lt;list&gt; thread-safe.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-skipdelete/">skipDelete</a></b>(3), <b><a href="/docs/linux/man/3-skipfreelist/">skipFreeList</a></b>(3), <b><a href="/docs/linux/man/3-skiprelease/">skipRelease</a></b>(3), <b><a href="/docs/linux/man/3-skipinsert/">skipInsert</a></b>(3), <b><a href="/docs/linux/man/3-skipsearch/">skipSearch</a></b>(3), <b><a href="/docs/linux/man/3-skipnext/">skipNext</a></b>(3), <b>skipNewList</b></p>
