---
title: "queue(7)"
name: "queue"
section: "7"
letter: "q"
url: "/docs/linux/man/7-queue/"
description: "queue – implementations of linked lists and queues"
---

<p>queue – implementations of linked lists and queues</p> <h2>DESCRIPTION</h2>
<p>The <i>&lt;sys/queue.h&gt;</i> header file provides a set of macros that define and operate on the following data structures:</p>
<dl> 
<dt>SLIST</dt> 
<dd>singly linked lists</dd> 
<dt>LIST</dt> 
<dd>doubly linked lists</dd> 
<dt>STAILQ</dt> 
<dd>singly linked tail queues</dd> 
<dt>TAILQ</dt> 
<dd>doubly linked tail queues</dd> 
<dt>CIRCLEQ</dt> 
<dd>doubly linked circular queues</dd>
</dl>
<p>All structures support the following functionality:</p>
<dl> 
<dt>•</dt> 
<dd>Insertion of a new entry at the head of the list.</dd> 
<dt>•</dt> 
<dd>Insertion of a new entry after any element in the list.</dd> 
<dt>•</dt> 
<dd>O(1) removal of an entry from the head of the list.</dd> 
<dt>•</dt> 
<dd>Forward traversal through the list.</dd>
</dl>
<p>Code size and execution time depend on the complexity of the data structure being used, so programmers should take care to choose the appropriate one.</p> <h3>Singly linked lists (SLIST)</h3>
<p>Singly linked lists are the simplest and support only the above functionality. Singly linked lists are ideal for applications with large datasets and few or no removals, or for implementing a LIFO queue. Singly linked lists add the following functionality:</p>
<dl> 
<dt>•</dt> 
<dd>O(n) removal of any entry in the list.</dd>
</dl> <h3>Singly linked tail queues (STAILQ)</h3>
<p>Singly linked tail queues add the following functionality:</p>
<dl> 
<dt>•</dt> 
<dd>Entries can be added at the end of a list.</dd> 
<dt>•</dt> 
<dd>O(n) removal of any entry in the list.</dd> 
<dt>•</dt> 
<dd>They may be concatenated.</dd>
</dl>
<p>However:</p>
<dl> 
<dt>•</dt> 
<dd>All list insertions must specify the head of the list.</dd> 
<dt>•</dt> 
<dd>Each head entry requires two pointers rather than one.</dd>
</dl>
<p>Singly linked tail queues are ideal for applications with large datasets and few or no removals, or for implementing a FIFO queue.</p> <h3>Doubly linked data structures</h3>
<p>All doubly linked types of data structures (lists and tail queues) additionally allow:</p>
<dl> 
<dt>•</dt> 
<dd>Insertion of a new entry before any element in the list.</dd> 
<dt>•</dt> 
<dd>O(1) removal of any entry in the list.</dd>
</dl>
<p>However:</p>
<dl> 
<dt>•</dt> 
<dd>Each element requires two pointers rather than one.</dd>
</dl> <h3>Doubly linked lists (LIST)</h3>
<p>Linked lists are the simplest of the doubly linked data structures. They add the following functionality over the above:</p>
<dl> 
<dt>•</dt> 
<dd>They may be traversed backwards.</dd>
</dl>
<p>However:</p>
<dl> 
<dt>•</dt> 
<dd>To traverse backwards, an entry to begin the traversal and the list in which it is contained must be specified.</dd>
</dl> <h3>Doubly linked tail queues (TAILQ)</h3>
<p>Tail queues add the following functionality:</p>
<dl> 
<dt>•</dt> 
<dd>Entries can be added at the end of a list.</dd> 
<dt>•</dt> 
<dd>They may be traversed backwards, from tail to head.</dd> 
<dt>•</dt> 
<dd>They may be concatenated.</dd>
</dl>
<p>However:</p>
<dl> 
<dt>•</dt> 
<dd>All list insertions and removals must specify the head of the list.</dd> 
<dt>•</dt> 
<dd>Each head entry requires two pointers rather than one.</dd>
</dl> <h3>Doubly linked circular queues (CIRCLEQ)</h3>
<p>Circular queues add the following functionality over the above:</p>
<dl> 
<dt>•</dt> 
<dd>The first and last entries are connected.</dd>
</dl>
<p>However:</p>
<dl> 
<dt>•</dt> 
<dd>The termination condition for traversal is more complex.</dd>
</dl> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>HISTORY</h2>
<p><i>&lt;sys/queue.h&gt;</i> macros first appeared in 4.4BSD.</p> <h2>NOTES</h2>
<p>Some BSDs provide SIMPLEQ instead of STAILQ. They are identical, but for historical reasons they were named differently on different BSDs. STAILQ originated on FreeBSD, and SIMPLEQ originated on NetBSD. For compatibility reasons, some systems provide both sets of macros. glibc provides both STAILQ and SIMPLEQ, which are identical except for a missing SIMPLEQ equivalent to <b>STAILQ_CONCAT</b>().</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-circleq/">circleq</a></b>(3), <b><a href="/docs/linux/man/3-insque/">insque</a></b>(3), <b><a href="/docs/linux/man/3-list/">list</a></b>(3), <b><a href="/docs/linux/man/3-slist/">slist</a></b>(3), <b><a href="/docs/linux/man/3-stailq/">stailq</a></b>(3), <b><a href="/docs/linux/man/3-tailq/">tailq</a></b>(3)</p>
