---

title: "ck_queue(3)"
name: "ck_queue"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_queue/"
description: "ck_queue – multi-reader single-writer singly-linked lists, singly-linked tail queues and lists"
---

<p><code>CK_LIST_EMPTY</code>, <code>CK_LIST_ENTRY</code>, <code>CK_LIST_FIRST</code>, <code>CK_LIST_FOREACH</code>, <code>CK_LIST_FOREACH_FROM</code>, <code>CK_LIST_FOREACH_SAFE</code>, <code>CK_LIST_HEAD</code>, <code>CK_LIST_HEAD_INITIALIZER</code>, <code>CK_LIST_INIT</code>, <code>CK_LIST_INSERT_AFTER</code>, <code>CK_LIST_INSERT_BEFORE</code>, <code>CK_LIST_INSERT_HEAD</code>, <code>CK_LIST_MOVE</code>, <code>CK_LIST_NEXT</code>, <code>CK_LIST_REMOVE</code>, <code>CK_LIST_SWAP</code>, <code>CK_SLIST_EMPTY</code>, <code>CK_SLIST_ENTRY</code>, <code>CK_SLIST_FIRST</code>, <code>CK_SLIST_FOREACH</code>, <code>CK_SLIST_FOREACH_FROM</code>, <code>CK_SLIST_FOREACH_PREVPTR</code>, <code>CK_SLIST_FOREACH_SAFE</code>, <code>CK_SLIST_HEAD</code>, <code>CK_SLIST_HEAD_INITIALIZER</code>, <code>CK_SLIST_INIT</code>, <code>CK_SLIST_INSERT_AFTER</code>, <code>CK_SLIST_INSERT_HEAD</code>, <code>CK_SLIST_MOVE</code>, <code>CK_SLIST_NEXT</code>, <code>CK_SLIST_REMOVE</code>, <code>CK_SLIST_REMOVE_AFTER</code>, <code>CK_SLIST_REMOVE_HEAD</code>, <code>CK_SLIST_SWAP</code>, <code>CK_STAILQ_CONCAT</code>, <code>CK_STAILQ_EMPTY</code>, <code>CK_STAILQ_ENTRY</code>, <code>CK_STAILQ_FIRST</code>, <code>CK_STAILQ_FOREACH</code>, <code>CK_STAILQ_FOREACH_FROM</code>, <code>CK_STAILQ_FOREACH_SAFE</code>, <code>CK_STAILQ_HEAD</code>, <code>CK_STAILQ_HEAD_INITIALIZER</code>, <code>CK_STAILQ_INIT</code>, <code>CK_STAILQ_INSERT_AFTER</code>, <code>CK_STAILQ_INSERT_HEAD</code>, <code>CK_STAILQ_INSERT_TAIL</code>, <code>CK_STAILQ_MOVE</code>, <code>CK_STAILQ_NEXT</code>, <code>CK_STAILQ_REMOVE</code>, <code>CK_STAILQ_REMOVE_AFTER</code>, <code>CK_STAILQ_REMOVE_HEAD</code>, <code>CK_STAILQ_SWAP</code> – multi-reader single-writer singly-linked lists, singly-linked tail queues and lists</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_queue.h&gt;
CK_LIST_EMPTY();
CK_LIST_ENTRY();
CK_LIST_FIRST();
CK_LIST_FOREACH();
CK_LIST_FOREACH_FROM();
CK_LIST_FOREACH_SAFE();
CK_LIST_HEAD();
CK_LIST_HEAD_INITIALIZER();
CK_LIST_INIT();
CK_LIST_INSERT_AFTER();
CK_LIST_INSERT_BEFORE();
CK_LIST_INSERT_HEAD();
CK_LIST_MOVE();
CK_LIST_NEXT();
CK_LIST_REMOVE();
CK_LIST_SWAP();
CK_SLIST_EMPTY();
CK_SLIST_ENTRY();
CK_SLIST_FIRST();
CK_SLIST_FOREACH();
CK_SLIST_FOREACH_FROM();
CK_SLIST_FOREACH_PREVPTR();
CK_SLIST_FOREACH_SAFE();
CK_SLIST_HEAD();
CK_SLIST_HEAD_INITIALIZER();
CK_SLIST_INIT();
CK_SLIST_INSERT_AFTER();
CK_SLIST_INSERT_HEAD();
CK_SLIST_MOVE();
CK_SLIST_NEXT();
CK_SLIST_REMOVE();
CK_SLIST_REMOVE_AFTER();
CK_SLIST_REMOVE_HEAD();
CK_SLIST_SWAP();
CK_STAILQ_CONCAT();
CK_STAILQ_EMPTY();
CK_STAILQ_ENTRY();
CK_STAILQ_FIRST();
CK_STAILQ_FOREACH();
CK_STAILQ_FOREACH_FROM();
CK_STAILQ_FOREACH_SAFE();
CK_STAILQ_HEAD();
CK_STAILQ_HEAD_INITIALIZER();
CK_STAILQ_INIT();
CK_STAILQ_INSERT_AFTER();
CK_STAILQ_INSERT_HEAD();
CK_STAILQ_INSERT_TAIL();
CK_STAILQ_MOVE();
CK_STAILQ_NEXT();
CK_STAILQ_REMOVE();
CK_STAILQ_REMOVE_AFTER();
CK_STAILQ_REMOVE_HEAD();
CK_STAILQ_SWAP();</code></pre><h2>DESCRIPTION</h2>
<p>See your system's manual page for queue for additional information. ck_queue is a queue.h-compatible implementation of many-reader-single-writer queues. It allows for safe concurrent iteration, peeking and read-side access in the presence of a single concurrent writer without any usage of locks. In many cases, adoption of ck_queue will simply require prefixing all queue operations with CK_.</p> <h2>SEE ALSO</h2>
<p>queue</p>
<p>Additional information available at http://concurrencykit.org/</p>
