---
title: "TAILQ_FOREACH_REVERSE_FROM_SAFE(3)"
name: "tailq_foreach_reverse_from_safe"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tailq_foreach_reverse_from_safe/"
description: "SLIST_CLASS_ENTRY, SLIST_CLASS_HEAD, SLIST_CONCAT, SLIST_EMPTY, SLIST_ENTRY, SLIST_FIRST, SLIST_FOREACH, SLIST_FOREACH_FROM, SLIST_FOREACH_FROM_SAFE, SLIST_FOREACH_SAFE, SLIST_HEAD, SLIST_HEAD_INITIALIZER, SLIST_INIT, SLIST_INSERT_AFTER, SLIST_INSERT_HEAD, SLIST_NEXT, SLIST_REMOVE, SLIST_REMOVE_AFTER, SLIST_REMOVE_HEAD, SLIST_SWAP, STAILQ_CLASS_ENTRY, STAILQ_CLASS_HEAD, STAILQ_CONCAT, STAILQ_EMPTY, STAILQ_ENTRY, STAILQ_FIRST, STAILQ_FOREACH, STAILQ_FOREACH_FROM, STAILQ_FOREACH_FROM_SAFE, STAILQ_FOREACH_SAFE, STAILQ_HEAD, STAILQ_HEAD_INITIALIZER, STAILQ_INIT, STAILQ_INSERT_AFTER, STAILQ_INSERT_HEAD, STAILQ_INSERT_TAIL, STAILQ_LAST, STAILQ_NEXT, STAILQ_REMOVE, STAILQ_REMOVE_AFTER, STAILQ_REMOVE_HEAD, STAILQ_SWAP, LIST_CLASS_ENTRY, LIST_CLASS_HEAD, LIST_CONCAT, LIST_EMPTY, LIST_ENTRY, LIST_FIRST, LIST_FOREACH, LIST_FOREACH_FROM, LIST_FOREACH_FROM_SAFE, LIST_FOREACH_SAFE, LIST_HEAD, LIST_HEAD_INITIALIZER, LIST_INIT, LIST_INSERT_AFTER, LIST_INSERT_BEFORE, LIST_INSERT_HEAD, LIST_NEXT, LIST_PREV, LIST_REMOVE, LIST_SWAP, TAILQ_CLASS_ENTRY, TAILQ_CLASS_HEAD, TAILQ_CONCAT, TAILQ_EMPTY, TAILQ_ENTRY, TAILQ_FIRST, TAILQ_FOREACH, TAILQ_FOREACH_FROM, TAILQ_FOREACH_FROM_SAFE, TAILQ_FOREACH_REVERSE, TAILQ_FOREACH_REVERSE_FROM, TAILQ_FOREACH_REVERSE_FROM_SAFE, TAILQ_FOREACH_REVERSE_SAFE, TAILQ_FOREACH_SAFE, TAILQ_HEAD, TAILQ_HEAD_INITIALIZER, TAILQ_INIT, TAILQ_INSERT_AFTER, TAILQ_INSERT_BEFORE, TAILQ_INSERT_HEAD, TAILQ_INSERT_TAIL, TAILQ_LAST, TAILQ_NEXT, TAILQ_PREV, TAILQ_REMOVE, TAILQ_SWAP – implementations of singly-linked lists, singly-linked tail queues, lists and tail queues"
---

<p><code>SLIST_CLASS_ENTRY</code>, <code>SLIST_CLASS_HEAD</code>, <code>SLIST_CONCAT</code>, <code>SLIST_EMPTY</code>, <code>SLIST_ENTRY</code>, <code>SLIST_FIRST</code>, <code>SLIST_FOREACH</code>, <code>SLIST_FOREACH_FROM</code>, <code>SLIST_FOREACH_FROM_SAFE</code>, <code>SLIST_FOREACH_SAFE</code>, <code>SLIST_HEAD</code>, <code>SLIST_HEAD_INITIALIZER</code>, <code>SLIST_INIT</code>, <code>SLIST_INSERT_AFTER</code>, <code>SLIST_INSERT_HEAD</code>, <code>SLIST_NEXT</code>, <code>SLIST_REMOVE</code>, <code>SLIST_REMOVE_AFTER</code>, <code>SLIST_REMOVE_HEAD</code>, <code>SLIST_SWAP</code>, <code>STAILQ_CLASS_ENTRY</code>, <code>STAILQ_CLASS_HEAD</code>, <code>STAILQ_CONCAT</code>, <code>STAILQ_EMPTY</code>, <code>STAILQ_ENTRY</code>, <code>STAILQ_FIRST</code>, <code>STAILQ_FOREACH</code>, <code>STAILQ_FOREACH_FROM</code>, <code>STAILQ_FOREACH_FROM_SAFE</code>, <code>STAILQ_FOREACH_SAFE</code>, <code>STAILQ_HEAD</code>, <code>STAILQ_HEAD_INITIALIZER</code>, <code>STAILQ_INIT</code>, <code>STAILQ_INSERT_AFTER</code>, <code>STAILQ_INSERT_HEAD</code>, <code>STAILQ_INSERT_TAIL</code>, <code>STAILQ_LAST</code>, <code>STAILQ_NEXT</code>, <code>STAILQ_REMOVE</code>, <code>STAILQ_REMOVE_AFTER</code>, <code>STAILQ_REMOVE_HEAD</code>, <code>STAILQ_SWAP</code>, <code>LIST_CLASS_ENTRY</code>, <code>LIST_CLASS_HEAD</code>, <code>LIST_CONCAT</code>, <code>LIST_EMPTY</code>, <code>LIST_ENTRY</code>, <code>LIST_FIRST</code>, <code>LIST_FOREACH</code>, <code>LIST_FOREACH_FROM</code>, <code>LIST_FOREACH_FROM_SAFE</code>, <code>LIST_FOREACH_SAFE</code>, <code>LIST_HEAD</code>, <code>LIST_HEAD_INITIALIZER</code>, <code>LIST_INIT</code>, <code>LIST_INSERT_AFTER</code>, <code>LIST_INSERT_BEFORE</code>, <code>LIST_INSERT_HEAD</code>, <code>LIST_NEXT</code>, <code>LIST_PREV</code>, <code>LIST_REMOVE</code>, <code>LIST_SWAP</code>, <code>TAILQ_CLASS_ENTRY</code>, <code>TAILQ_CLASS_HEAD</code>, <code>TAILQ_CONCAT</code>, <code>TAILQ_EMPTY</code>, <code>TAILQ_ENTRY</code>, <code>TAILQ_FIRST</code>, <code>TAILQ_FOREACH</code>, <code>TAILQ_FOREACH_FROM</code>, <code>TAILQ_FOREACH_FROM_SAFE</code>, <code>TAILQ_FOREACH_REVERSE</code>, <code>TAILQ_FOREACH_REVERSE_FROM</code>, <code>TAILQ_FOREACH_REVERSE_FROM_SAFE</code>, <code>TAILQ_FOREACH_REVERSE_SAFE</code>, <code>TAILQ_FOREACH_SAFE</code>, <code>TAILQ_HEAD</code>, <code>TAILQ_HEAD_INITIALIZER</code>, <code>TAILQ_INIT</code>, <code>TAILQ_INSERT_AFTER</code>, <code>TAILQ_INSERT_BEFORE</code>, <code>TAILQ_INSERT_HEAD</code>, <code>TAILQ_INSERT_TAIL</code>, <code>TAILQ_LAST</code>, <code>TAILQ_NEXT</code>, <code>TAILQ_PREV</code>, <code>TAILQ_REMOVE</code>, <code>TAILQ_SWAP</code> – implementations of singly-linked lists, singly-linked tail queues, lists and tail queues</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt; (See libbsd(7) for include usage.)
SLIST_CLASS_ENTRY(CLASSTYPE);
SLIST_CLASS_HEAD(HEADNAME, CLASSTYPE);
SLIST_CONCAT(SLIST_HEAD *head1, SLIST_HEAD *head2, TYPE, SLIST_ENTRY NAME);
SLIST_EMPTY(SLIST_HEAD *head);
SLIST_ENTRY(TYPE);
SLIST_FIRST(SLIST_HEAD *head);
SLIST_FOREACH(TYPE *var, SLIST_HEAD *head, SLIST_ENTRY NAME);
SLIST_FOREACH_FROM(TYPE *var, SLIST_HEAD *head, SLIST_ENTRY NAME);
SLIST_FOREACH_FROM_SAFE(TYPE *var, SLIST_HEAD *head, SLIST_ENTRY NAME, TYPE *temp_var);
SLIST_FOREACH_SAFE(TYPE *var, SLIST_HEAD *head, SLIST_ENTRY NAME, TYPE *temp_var);
SLIST_HEAD(HEADNAME, TYPE);
SLIST_HEAD_INITIALIZER(SLIST_HEAD head);
SLIST_INIT(SLIST_HEAD *head);
SLIST_INSERT_AFTER(TYPE *listelm, TYPE *elm, SLIST_ENTRY NAME);
SLIST_INSERT_HEAD(SLIST_HEAD *head, TYPE *elm, SLIST_ENTRY NAME);
SLIST_NEXT(TYPE *elm, SLIST_ENTRY NAME);
SLIST_REMOVE(SLIST_HEAD *head, TYPE *elm, TYPE, SLIST_ENTRY NAME);
SLIST_REMOVE_AFTER(TYPE *elm, SLIST_ENTRY NAME);
SLIST_REMOVE_HEAD(SLIST_HEAD *head, SLIST_ENTRY NAME);
SLIST_SWAP(SLIST_HEAD *head1, SLIST_HEAD *head2, TYPE);
STAILQ_CLASS_ENTRY(CLASSTYPE);
STAILQ_CLASS_HEAD(HEADNAME, CLASSTYPE);
STAILQ_CONCAT(STAILQ_HEAD *head1, STAILQ_HEAD *head2);
STAILQ_EMPTY(STAILQ_HEAD *head);
STAILQ_ENTRY(TYPE);
STAILQ_FIRST(STAILQ_HEAD *head);
STAILQ_FOREACH(TYPE *var, STAILQ_HEAD *head, STAILQ_ENTRY NAME);
STAILQ_FOREACH_FROM(TYPE *var, STAILQ_HEAD *head, STAILQ_ENTRY NAME);
STAILQ_FOREACH_FROM_SAFE(TYPE *var, STAILQ_HEAD *head, STAILQ_ENTRY NAME, TYPE *temp_var);
STAILQ_FOREACH_SAFE(TYPE *var, STAILQ_HEAD *head, STAILQ_ENTRY NAME, TYPE *temp_var);
STAILQ_HEAD(HEADNAME, TYPE);
STAILQ_HEAD_INITIALIZER(STAILQ_HEAD head);
STAILQ_INIT(STAILQ_HEAD *head);
STAILQ_INSERT_AFTER(STAILQ_HEAD *head, TYPE *listelm, TYPE *elm, STAILQ_ENTRY NAME);
STAILQ_INSERT_HEAD(STAILQ_HEAD *head, TYPE *elm, STAILQ_ENTRY NAME);
STAILQ_INSERT_TAIL(STAILQ_HEAD *head, TYPE *elm, STAILQ_ENTRY NAME);
STAILQ_LAST(STAILQ_HEAD *head, TYPE *elm, STAILQ_ENTRY NAME);
STAILQ_NEXT(TYPE *elm, STAILQ_ENTRY NAME);
STAILQ_REMOVE(STAILQ_HEAD *head, TYPE *elm, TYPE, STAILQ_ENTRY NAME);
STAILQ_REMOVE_AFTER(STAILQ_HEAD *head, TYPE *elm, STAILQ_ENTRY NAME);
STAILQ_REMOVE_HEAD(STAILQ_HEAD *head, STAILQ_ENTRY NAME);
STAILQ_SWAP(STAILQ_HEAD *head1, STAILQ_HEAD *head2, TYPE);
LIST_CLASS_ENTRY(CLASSTYPE);
LIST_CLASS_HEAD(HEADNAME, CLASSTYPE);
LIST_CONCAT(LIST_HEAD *head1, LIST_HEAD *head2, TYPE, LIST_ENTRY NAME);
LIST_EMPTY(LIST_HEAD *head);
LIST_ENTRY(TYPE);
LIST_FIRST(LIST_HEAD *head);
LIST_FOREACH(TYPE *var, LIST_HEAD *head, LIST_ENTRY NAME);
LIST_FOREACH_FROM(TYPE *var, LIST_HEAD *head, LIST_ENTRY NAME);
LIST_FOREACH_FROM_SAFE(TYPE *var, LIST_HEAD *head, LIST_ENTRY NAME, TYPE *temp_var);
LIST_FOREACH_SAFE(TYPE *var, LIST_HEAD *head, LIST_ENTRY NAME, TYPE *temp_var);
LIST_HEAD(HEADNAME, TYPE);
LIST_HEAD_INITIALIZER(LIST_HEAD head);
LIST_INIT(LIST_HEAD *head);
LIST_INSERT_AFTER(TYPE *listelm, TYPE *elm, LIST_ENTRY NAME);
LIST_INSERT_BEFORE(TYPE *listelm, TYPE *elm, LIST_ENTRY NAME);
LIST_INSERT_HEAD(LIST_HEAD *head, TYPE *elm, LIST_ENTRY NAME);
LIST_NEXT(TYPE *elm, LIST_ENTRY NAME);
LIST_PREV(TYPE *elm, LIST_HEAD *head, TYPE, LIST_ENTRY NAME);
LIST_REMOVE(TYPE *elm, LIST_ENTRY NAME);
LIST_SWAP(LIST_HEAD *head1, LIST_HEAD *head2, TYPE, LIST_ENTRY NAME);
TAILQ_CLASS_ENTRY(CLASSTYPE);
TAILQ_CLASS_HEAD(HEADNAME, CLASSTYPE);
TAILQ_CONCAT(TAILQ_HEAD *head1, TAILQ_HEAD *head2, TAILQ_ENTRY NAME);
TAILQ_EMPTY(TAILQ_HEAD *head);
TAILQ_ENTRY(TYPE);
TAILQ_FIRST(TAILQ_HEAD *head);
TAILQ_FOREACH(TYPE *var, TAILQ_HEAD *head, TAILQ_ENTRY NAME);
TAILQ_FOREACH_FROM(TYPE *var, TAILQ_HEAD *head, TAILQ_ENTRY NAME);
TAILQ_FOREACH_FROM_SAFE(TYPE *var, TAILQ_HEAD *head, TAILQ_ENTRY NAME, TYPE *temp_var);
TAILQ_FOREACH_REVERSE(TYPE *var, TAILQ_HEAD *head, HEADNAME, TAILQ_ENTRY NAME);
TAILQ_FOREACH_REVERSE_FROM(TYPE *var, TAILQ_HEAD *head, HEADNAME, TAILQ_ENTRY NAME);
TAILQ_FOREACH_REVERSE_FROM_SAFE(TYPE *var, TAILQ_HEAD *head, HEADNAME, TAILQ_ENTRY NAME, TYPE *temp_var);
TAILQ_FOREACH_REVERSE_SAFE(TYPE *var, TAILQ_HEAD *head, HEADNAME, TAILQ_ENTRY NAME, TYPE *temp_var);
TAILQ_FOREACH_SAFE(TYPE *var, TAILQ_HEAD *head, TAILQ_ENTRY NAME, TYPE *temp_var);
TAILQ_HEAD(HEADNAME, TYPE);
TAILQ_HEAD_INITIALIZER(TAILQ_HEAD head);
TAILQ_INIT(TAILQ_HEAD *head);
TAILQ_INSERT_AFTER(TAILQ_HEAD *head, TYPE *listelm, TYPE *elm, TAILQ_ENTRY NAME);
TAILQ_INSERT_BEFORE(TYPE *listelm, TYPE *elm, TAILQ_ENTRY NAME);
TAILQ_INSERT_HEAD(TAILQ_HEAD *head, TYPE *elm, TAILQ_ENTRY NAME);
TAILQ_INSERT_TAIL(TAILQ_HEAD *head, TYPE *elm, TAILQ_ENTRY NAME);
TAILQ_LAST(TAILQ_HEAD *head, HEADNAME);
TAILQ_NEXT(TYPE *elm, TAILQ_ENTRY NAME);
TAILQ_PREV(TYPE *elm, HEADNAME, TAILQ_ENTRY NAME);
TAILQ_REMOVE(TAILQ_HEAD *head, TYPE *elm, TAILQ_ENTRY NAME);
TAILQ_SWAP(TAILQ_HEAD *head1, TAILQ_HEAD *head2, TYPE, TAILQ_ENTRY NAME);</code></pre><h2>DESCRIPTION</h2>
<p>These macros define and operate on four types of data structures which can be used in both C and C++ source code:</p>
<ol> <li>Lists</li> <li>Singly-linked lists</li> <li>Singly-linked tail queues</li> <li>Tail queues</li>
</ol><p>All four structures support the following functionality:</p><ol> <li>Insertion of a new entry at the head of the list.</li> <li>Insertion of a new entry after any element in the list.</li> <li>O(1) removal of an entry from the head of the list.</li> <li>Forward traversal through the list.</li> <li>Swapping the contents of two lists.</li>
</ol>
<p>Singly-linked lists are the simplest of the four data structures and support only the above functionality. Singly-linked lists are ideal for applications with large datasets and few or no removals, or for implementing a LIFO queue. Singly-linked lists add the following functionality:</p>
<ol> <li>O(n) removal of any entry in the list.</li> <li>O(n) concatenation of two lists.</li>
</ol>
<p>Singly-linked tail queues add the following functionality:</p>
<ol> <li>Entries can be added at the end of a list.</li> <li>O(n) removal of any entry in the list.</li> <li>They may be concatenated.</li>
</ol><p>However:</p><ol> <li>All list insertions must specify the head of the list.</li> <li>Each head entry requires two pointers rather than one.</li> <li>Code size is about 15% greater and operations run about 20% slower than singly-linked lists.</li>
</ol>
<p>Singly-linked tail queues are ideal for applications with large datasets and few or no removals, or for implementing a FIFO queue.</p>
<p>All doubly linked types of data structures (lists and tail queues) additionally allow:</p>
<ol> <li>Insertion of a new entry before any element in the list.</li> <li>O(1) removal of any entry in the list.</li>
</ol><p>However:</p><ol> <li>Each element requires two pointers rather than one.</li> <li>Code size and execution time of operations (except for removal) is about twice that of the singly-linked data-structures.</li>
</ol>
<p>Linked lists are the simplest of the doubly linked data structures. They add the following functionality over the above:</p>
<ol> <li>O(n) concatenation of two lists.</li> <li>They may be traversed backwards.</li>
</ol><p>However:</p><ol> <li>To traverse backwards, an entry to begin the traversal and the list in which it is contained must be specified.</li>
</ol>
<p>Tail queues add the following functionality:</p>
<ol> <li>Entries can be added at the end of a list.</li> <li>They may be traversed backwards, from tail to head.</li> <li>They may be concatenated.</li>
</ol><p>However:</p><ol> <li>All list insertions and removals must specify the head of the list.</li> <li>Each head entry requires two pointers rather than one.</li> <li>Code size is about 15% greater and operations run about 20% slower than singly-linked lists.</li>
</ol>
<p>In the macro definitions, <var>TYPE</var> is the name of a user defined structure. The structure must contain a field called <var>NAME</var> which is of type <code>SLIST_ENTRY</code>, <code>STAILQ_ENTRY</code>, <code>LIST_ENTRY</code>, or <code>TAILQ_ENTRY</code>. In the macro definitions, <var>CLASSTYPE</var> is the name of a user defined class. The class must contain a field called <var>NAME</var> which is of type <code>SLIST_CLASS_ENTRY</code>, <code>STAILQ_CLASS_ENTRY</code>, <code>LIST_CLASS_ENTRY</code>, or <code>TAILQ_CLASS_ENTRY</code>. The argument <var>HEADNAME</var> is the name of a user defined structure that must be declared using the macros <code>SLIST_HEAD</code>, <code>SLIST_CLASS_HEAD</code>, <code>STAILQ_HEAD</code>, <code>STAILQ_CLASS_HEAD</code>, <code>LIST_HEAD</code>, <code>LIST_CLASS_HEAD</code>, <code>TAILQ_HEAD</code>, or <code>TAILQ_CLASS_HEAD</code>. See the examples below for further explanation of how these macros are used.</p> <h2>SINGLY-LINKED LISTS</h2>
<p>A singly-linked list is headed by a structure defined by the <code>SLIST_HEAD</code> macro. This structure contains a single pointer to the first element on the list. The elements are singly linked for minimum space and pointer manipulation overhead at the expense of O(n) removal for arbitrary elements. New elements can be added to the list after an existing element or at the head of the list. An <var>SLIST_HEAD</var> structure is declared as follows:</p> <pre>SLIST_HEAD(HEADNAME, TYPE) head;</pre> <p>where <var>HEADNAME</var> is the name of the structure to be defined, and <var>TYPE</var> is the type of the elements to be linked into the list. A pointer to the head of the list can later be declared as:</p> <pre>struct HEADNAME *headp;</pre> <p>(The names <code>head</code> and <code>headp</code> are user selectable.)</p>
<p>The macro <code>SLIST_HEAD_INITIALIZER</code> evaluates to an initializer for the list <var>head</var>.</p>
<p>The macro <code>SLIST_CONCAT</code> concatenates the list headed by <var>head2</var> onto the end of the one headed by <var>head1</var> removing all entries from the former. Use of this macro should be avoided as it traverses the entirety of the <var>head1</var> list. A singly-linked tail queue should be used if this macro is needed in high-usage code paths or to operate on long lists.</p>
<p>The macro <code>SLIST_EMPTY</code> evaluates to true if there are no elements in the list.</p>
<p>The macro <code>SLIST_ENTRY</code> declares a structure that connects the elements in the list.</p>
<p>The macro <code>SLIST_FIRST</code> returns the first element in the list or NULL if the list is empty.</p>
<p>The macro <code>SLIST_FOREACH</code> traverses the list referenced by <var>head</var> in the forward direction, assigning each element in turn to <var>var</var>.</p>
<p>The macro <code>SLIST_FOREACH_FROM</code> behaves identically to <code>SLIST_FOREACH</code> when <var>var</var> is NULL, else it treats <var>var</var> as a previously found SLIST element and begins the loop at <var>var</var> instead of the first element in the SLIST referenced by <var>head</var>.</p>
<p>The macro <code>SLIST_FOREACH_SAFE</code> traverses the list referenced by <var>head</var> in the forward direction, assigning each element in turn to <var>var</var>. However, unlike <code>SLIST_FOREACH</code>() here it is permitted to both remove <var>var</var> as well as free it from within the loop safely without interfering with the traversal.</p>
<p>The macro <code>SLIST_FOREACH_FROM_SAFE</code> behaves identically to <code>SLIST_FOREACH_SAFE</code> when <var>var</var> is NULL, else it treats <var>var</var> as a previously found SLIST element and begins the loop at <var>var</var> instead of the first element in the SLIST referenced by <var>head</var>.</p>
<p>The macro <code>SLIST_INIT</code> initializes the list referenced by <var>head</var>.</p>
<p>The macro <code>SLIST_INSERT_HEAD</code> inserts the new element <var>elm</var> at the head of the list.</p>
<p>The macro <code>SLIST_INSERT_AFTER</code> inserts the new element <var>elm</var> after the element <var>listelm</var>.</p>
<p>The macro <code>SLIST_NEXT</code> returns the next element in the list.</p>
<p>The macro <code>SLIST_REMOVE_AFTER</code> removes the element after <var>elm</var> from the list. Unlike <var>SLIST_REMOVE</var>, this macro does not traverse the entire list.</p>
<p>The macro <code>SLIST_REMOVE_HEAD</code> removes the element <var>elm</var> from the head of the list. For optimum efficiency, elements being removed from the head of the list should explicitly use this macro instead of the generic <var>SLIST_REMOVE</var> macro.</p>
<p>The macro <code>SLIST_REMOVE</code> removes the element <var>elm</var> from the list. Use of this macro should be avoided as it traverses the entire list. A doubly-linked list should be used if this macro is needed in high-usage code paths or to operate on long lists.</p>
<p>The macro <code>SLIST_SWAP</code> swaps the contents of <var>head1</var> and <var>head2</var>.</p> <h2>SINGLY-LINKED LIST EXAMPLE</h2> <pre>SLIST_HEAD(slisthead, entry) head =
    SLIST_HEAD_INITIALIZER(head);
struct slisthead *headp;		/* Singly-linked List head. */
struct entry {
	...
	SLIST_ENTRY(entry) entries;	/* Singly-linked List. */
	...
} *n1, *n2, *n3, *np;

SLIST_INIT(&amp;head);			/* Initialize the list. */

n1 = malloc(sizeof(struct entry));	/* Insert at the head. */
SLIST_INSERT_HEAD(&amp;head, n1, entries);

n2 = malloc(sizeof(struct entry));	/* Insert after. */
SLIST_INSERT_AFTER(n1, n2, entries);

SLIST_REMOVE(&amp;head, n2, entry, entries);/* Deletion. */
free(n2);

n3 = SLIST_FIRST(&amp;head);
SLIST_REMOVE_HEAD(&amp;head, entries);	/* Deletion from the head. */
free(n3);
					/* Forward traversal. */
SLIST_FOREACH(np, &amp;head, entries)
	np-&gt; ...
					/* Safe forward traversal. */
SLIST_FOREACH_SAFE(np, &amp;head, entries, np_temp) {
	np-&gt;do_stuff();
	...
	SLIST_REMOVE(&amp;head, np, entry, entries);
	free(np);
}

while (!SLIST_EMPTY(&amp;head)) {		/* List Deletion. */
	n1 = SLIST_FIRST(&amp;head);
	SLIST_REMOVE_HEAD(&amp;head, entries);
	free(n1);
}</pre> <h2>SINGLY-LINKED TAIL QUEUES</h2>
<p>A singly-linked tail queue is headed by a structure defined by the <code>STAILQ_HEAD</code> macro. This structure contains a pair of pointers, one to the first element in the tail queue and the other to the last element in the tail queue. The elements are singly linked for minimum space and pointer manipulation overhead at the expense of O(n) removal for arbitrary elements. New elements can be added to the tail queue after an existing element, at the head of the tail queue, or at the end of the tail queue. A <var>STAILQ_HEAD</var> structure is declared as follows:</p> <pre>STAILQ_HEAD(HEADNAME, TYPE) head;</pre> <p>where <code>HEADNAME</code> is the name of the structure to be defined, and <code>TYPE</code> is the type of the elements to be linked into the tail queue. A pointer to the head of the tail queue can later be declared as:</p> <pre>struct HEADNAME *headp;</pre> <p>(The names <code>head</code> and <code>headp</code> are user selectable.)</p>
<p>The macro <code>STAILQ_HEAD_INITIALIZER</code> evaluates to an initializer for the tail queue <var>head</var>.</p>
<p>The macro <code>STAILQ_CONCAT</code> concatenates the tail queue headed by <var>head2</var> onto the end of the one headed by <var>head1</var> removing all entries from the former.</p>
<p>The macro <code>STAILQ_EMPTY</code> evaluates to true if there are no items on the tail queue.</p>
<p>The macro <code>STAILQ_ENTRY</code> declares a structure that connects the elements in the tail queue.</p>
<p>The macro <code>STAILQ_FIRST</code> returns the first item on the tail queue or NULL if the tail queue is empty.</p>
<p>The macro <code>STAILQ_FOREACH</code> traverses the tail queue referenced by <var>head</var> in the forward direction, assigning each element in turn to <var>var</var>.</p>
<p>The macro <code>STAILQ_FOREACH_FROM</code> behaves identically to <code>STAILQ_FOREACH</code> when <var>var</var> is NULL, else it treats <var>var</var> as a previously found STAILQ element and begins the loop at <var>var</var> instead of the first element in the STAILQ referenced by <var>head</var>.</p>
<p>The macro <code>STAILQ_FOREACH_SAFE</code> traverses the tail queue referenced by <var>head</var> in the forward direction, assigning each element in turn to <var>var</var>. However, unlike <code>STAILQ_FOREACH</code>() here it is permitted to both remove <var>var</var> as well as free it from within the loop safely without interfering with the traversal.</p>
<p>The macro <code>STAILQ_FOREACH_FROM_SAFE</code> behaves identically to <code>STAILQ_FOREACH_SAFE</code> when <var>var</var> is NULL, else it treats <var>var</var> as a previously found STAILQ element and begins the loop at <var>var</var> instead of the first element in the STAILQ referenced by <var>head</var>.</p>
<p>The macro <code>STAILQ_INIT</code> initializes the tail queue referenced by <var>head</var>.</p>
<p>The macro <code>STAILQ_INSERT_HEAD</code> inserts the new element <var>elm</var> at the head of the tail queue.</p>
<p>The macro <code>STAILQ_INSERT_TAIL</code> inserts the new element <var>elm</var> at the end of the tail queue.</p>
<p>The macro <code>STAILQ_INSERT_AFTER</code> inserts the new element <var>elm</var> after the element <var>listelm</var>.</p>
<p>The macro <code>STAILQ_LAST</code> returns the last item on the tail queue. If the tail queue is empty the return value is <code>NULL</code>.</p>
<p>The macro <code>STAILQ_NEXT</code> returns the next item on the tail queue, or NULL this item is the last.</p>
<p>The macro <code>STAILQ_REMOVE_AFTER</code> removes the element after <var>elm</var> from the tail queue. Unlike <var>STAILQ_REMOVE</var>, this macro does not traverse the entire tail queue.</p>
<p>The macro <code>STAILQ_REMOVE_HEAD</code> removes the element at the head of the tail queue. For optimum efficiency, elements being removed from the head of the tail queue should use this macro explicitly rather than the generic <var>STAILQ_REMOVE</var> macro.</p>
<p>The macro <code>STAILQ_REMOVE</code> removes the element <var>elm</var> from the tail queue. Use of this macro should be avoided as it traverses the entire list. A doubly-linked tail queue should be used if this macro is needed in high-usage code paths or to operate on long tail queues.</p>
<p>The macro <code>STAILQ_SWAP</code> swaps the contents of <var>head1</var> and <var>head2</var>.</p> <h2>SINGLY-LINKED TAIL QUEUE EXAMPLE</h2> <pre>STAILQ_HEAD(stailhead, entry) head =
    STAILQ_HEAD_INITIALIZER(head);
struct stailhead *headp;		/* Singly-linked tail queue head. */
struct entry {
	...
	STAILQ_ENTRY(entry) entries;	/* Tail queue. */
	...
} *n1, *n2, *n3, *np;

STAILQ_INIT(&amp;head);			/* Initialize the queue. */

n1 = malloc(sizeof(struct entry));	/* Insert at the head. */
STAILQ_INSERT_HEAD(&amp;head, n1, entries);

n1 = malloc(sizeof(struct entry));	/* Insert at the tail. */
STAILQ_INSERT_TAIL(&amp;head, n1, entries);

n2 = malloc(sizeof(struct entry));	/* Insert after. */
STAILQ_INSERT_AFTER(&amp;head, n1, n2, entries);
					/* Deletion. */
STAILQ_REMOVE(&amp;head, n2, entry, entries);
free(n2);
					/* Deletion from the head. */
n3 = STAILQ_FIRST(&amp;head);
STAILQ_REMOVE_HEAD(&amp;head, entries);
free(n3);
					/* Forward traversal. */
STAILQ_FOREACH(np, &amp;head, entries)
	np-&gt; ...
					/* Safe forward traversal. */
STAILQ_FOREACH_SAFE(np, &amp;head, entries, np_temp) {
	np-&gt;do_stuff();
	...
	STAILQ_REMOVE(&amp;head, np, entry, entries);
	free(np);
}
					/* TailQ Deletion. */
while (!STAILQ_EMPTY(&amp;head)) {
	n1 = STAILQ_FIRST(&amp;head);
	STAILQ_REMOVE_HEAD(&amp;head, entries);
	free(n1);
}
					/* Faster TailQ Deletion. */
n1 = STAILQ_FIRST(&amp;head);
while (n1 != NULL) {
	n2 = STAILQ_NEXT(n1, entries);
	free(n1);
	n1 = n2;
}
STAILQ_INIT(&amp;head);</pre> <h2>LISTS</h2>
<p>A list is headed by a structure defined by the <code>LIST_HEAD</code> macro. This structure contains a single pointer to the first element on the list. The elements are doubly linked so that an arbitrary element can be removed without traversing the list. New elements can be added to the list after an existing element, before an existing element, or at the head of the list. A <var>LIST_HEAD</var> structure is declared as follows:</p> <pre>LIST_HEAD(HEADNAME, TYPE) head;</pre> <p>where <var>HEADNAME</var> is the name of the structure to be defined, and <var>TYPE</var> is the type of the elements to be linked into the list. A pointer to the head of the list can later be declared as:</p> <pre>struct HEADNAME *headp;</pre> <p>(The names <code>head</code> and <code>headp</code> are user selectable.)</p>
<p>The macro <code>LIST_HEAD_INITIALIZER</code> evaluates to an initializer for the list <var>head</var>.</p>
<p>The macro <code>LIST_CONCAT</code> concatenates the list headed by <var>head2</var> onto the end of the one headed by <var>head1</var> removing all entries from the former. Use of this macro should be avoided as it traverses the entirety of the <var>head1</var> list. A tail queue should be used if this macro is needed in high-usage code paths or to operate on long lists.</p>
<p>The macro <code>LIST_EMPTY</code> evaluates to true if there are no elements in the list.</p>
<p>The macro <code>LIST_ENTRY</code> declares a structure that connects the elements in the list.</p>
<p>The macro <code>LIST_FIRST</code> returns the first element in the list or NULL if the list is empty.</p>
<p>The macro <code>LIST_FOREACH</code> traverses the list referenced by <var>head</var> in the forward direction, assigning each element in turn to <var>var</var>.</p>
<p>The macro <code>LIST_FOREACH_FROM</code> behaves identically to <code>LIST_FOREACH</code> when <var>var</var> is NULL, else it treats <var>var</var> as a previously found LIST element and begins the loop at <var>var</var> instead of the first element in the LIST referenced by <var>head</var>.</p>
<p>The macro <code>LIST_FOREACH_SAFE</code> traverses the list referenced by <var>head</var> in the forward direction, assigning each element in turn to <var>var</var>. However, unlike <code>LIST_FOREACH</code>() here it is permitted to both remove <var>var</var> as well as free it from within the loop safely without interfering with the traversal.</p>
<p>The macro <code>LIST_FOREACH_FROM_SAFE</code> behaves identically to <code>LIST_FOREACH_SAFE</code> when <var>var</var> is NULL, else it treats <var>var</var> as a previously found LIST element and begins the loop at <var>var</var> instead of the first element in the LIST referenced by <var>head</var>.</p>
<p>The macro <code>LIST_INIT</code> initializes the list referenced by <var>head</var>.</p>
<p>The macro <code>LIST_INSERT_HEAD</code> inserts the new element <var>elm</var> at the head of the list.</p>
<p>The macro <code>LIST_INSERT_AFTER</code> inserts the new element <var>elm</var> after the element <var>listelm</var>.</p>
<p>The macro <code>LIST_INSERT_BEFORE</code> inserts the new element <var>elm</var> before the element <var>listelm</var>.</p>
<p>The macro <code>LIST_NEXT</code> returns the next element in the list, or NULL if this is the last.</p>
<p>The macro <code>LIST_PREV</code> returns the previous element in the list, or NULL if this is the first. List <var>head</var> must contain element <var>elm</var>.</p>
<p>The macro <code>LIST_REMOVE</code> removes the element <var>elm</var> from the list.</p>
<p>The macro <code>LIST_SWAP</code> swaps the contents of <var>head1</var> and <var>head2</var>.</p> <h2>LIST EXAMPLE</h2> <pre>LIST_HEAD(listhead, entry) head =
    LIST_HEAD_INITIALIZER(head);
struct listhead *headp;			/* List head. */
struct entry {
	...
	LIST_ENTRY(entry) entries;	/* List. */
	...
} *n1, *n2, *n3, *np, *np_temp;

LIST_INIT(&amp;head);			/* Initialize the list. */

n1 = malloc(sizeof(struct entry));	/* Insert at the head. */
LIST_INSERT_HEAD(&amp;head, n1, entries);

n2 = malloc(sizeof(struct entry));	/* Insert after. */
LIST_INSERT_AFTER(n1, n2, entries);

n3 = malloc(sizeof(struct entry));	/* Insert before. */
LIST_INSERT_BEFORE(n2, n3, entries);

LIST_REMOVE(n2, entries);		/* Deletion. */
free(n2);
					/* Forward traversal. */
LIST_FOREACH(np, &amp;head, entries)
	np-&gt; ...

					/* Safe forward traversal. */
LIST_FOREACH_SAFE(np, &amp;head, entries, np_temp) {
	np-&gt;do_stuff();
	...
	LIST_REMOVE(np, entries);
	free(np);
}

while (!LIST_EMPTY(&amp;head)) {		/* List Deletion. */
	n1 = LIST_FIRST(&amp;head);
	LIST_REMOVE(n1, entries);
	free(n1);
}

n1 = LIST_FIRST(&amp;head);			/* Faster List Deletion. */
while (n1 != NULL) {
	n2 = LIST_NEXT(n1, entries);
	free(n1);
	n1 = n2;
}
LIST_INIT(&amp;head);</pre> <h2>TAIL QUEUES</h2>
<p>A tail queue is headed by a structure defined by the <code>TAILQ_HEAD</code> macro. This structure contains a pair of pointers, one to the first element in the tail queue and the other to the last element in the tail queue. The elements are doubly linked so that an arbitrary element can be removed without traversing the tail queue. New elements can be added to the tail queue after an existing element, before an existing element, at the head of the tail queue, or at the end of the tail queue. A <var>TAILQ_HEAD</var> structure is declared as follows:</p> <pre>TAILQ_HEAD(HEADNAME, TYPE) head;</pre> <p>where <code>HEADNAME</code> is the name of the structure to be defined, and <code>TYPE</code> is the type of the elements to be linked into the tail queue. A pointer to the head of the tail queue can later be declared as:</p> <pre>struct HEADNAME *headp;</pre> <p>(The names <code>head</code> and <code>headp</code> are user selectable.)</p>
<p>The macro <code>TAILQ_HEAD_INITIALIZER</code> evaluates to an initializer for the tail queue <var>head</var>.</p>
<p>The macro <code>TAILQ_CONCAT</code> concatenates the tail queue headed by <var>head2</var> onto the end of the one headed by <var>head1</var> removing all entries from the former.</p>
<p>The macro <code>TAILQ_EMPTY</code> evaluates to true if there are no items on the tail queue.</p>
<p>The macro <code>TAILQ_ENTRY</code> declares a structure that connects the elements in the tail queue.</p>
<p>The macro <code>TAILQ_FIRST</code> returns the first item on the tail queue or NULL if the tail queue is empty.</p>
<p>The macro <code>TAILQ_FOREACH</code> traverses the tail queue referenced by <var>head</var> in the forward direction, assigning each element in turn to <var>var</var>. <var>var</var> is set to <code>NULL</code> if the loop completes normally, or if there were no elements.</p>
<p>The macro <code>TAILQ_FOREACH_FROM</code> behaves identically to <code>TAILQ_FOREACH</code> when <var>var</var> is NULL, else it treats <var>var</var> as a previously found TAILQ element and begins the loop at <var>var</var> instead of the first element in the TAILQ referenced by <var>head</var>.</p>
<p>The macro <code>TAILQ_FOREACH_REVERSE</code> traverses the tail queue referenced by <var>head</var> in the reverse direction, assigning each element in turn to <var>var</var>.</p>
<p>The macro <code>TAILQ_FOREACH_REVERSE_FROM</code> behaves identically to <code>TAILQ_FOREACH_REVERSE</code> when <var>var</var> is NULL, else it treats <var>var</var> as a previously found TAILQ element and begins the reverse loop at <var>var</var> instead of the last element in the TAILQ referenced by <var>head</var>.</p>
<p>The macros <code>TAILQ_FOREACH_SAFE</code> and <code>TAILQ_FOREACH_REVERSE_SAFE</code> traverse the list referenced by <var>head</var> in the forward or reverse direction respectively, assigning each element in turn to <var>var</var>. However, unlike their unsafe counterparts, <code>TAILQ_FOREACH</code> and <code>TAILQ_FOREACH_REVERSE</code> make it possible to both remove <var>var</var> as well as free it from within the loop safely without interfering with the traversal.</p>
<p>The macro <code>TAILQ_FOREACH_FROM_SAFE</code> behaves identically to <code>TAILQ_FOREACH_SAFE</code> when <var>var</var> is NULL, else it treats <var>var</var> as a previously found TAILQ element and begins the loop at <var>var</var> instead of the first element in the TAILQ referenced by <var>head</var>.</p>
<p>The macro <code>TAILQ_FOREACH_REVERSE_FROM_SAFE</code> behaves identically to <code>TAILQ_FOREACH_REVERSE_SAFE</code> when <var>var</var> is NULL, else it treats <var>var</var> as a previously found TAILQ element and begins the reverse loop at <var>var</var> instead of the last element in the TAILQ referenced by <var>head</var>.</p>
<p>The macro <code>TAILQ_INIT</code> initializes the tail queue referenced by <var>head</var>.</p>
<p>The macro <code>TAILQ_INSERT_HEAD</code> inserts the new element <var>elm</var> at the head of the tail queue.</p>
<p>The macro <code>TAILQ_INSERT_TAIL</code> inserts the new element <var>elm</var> at the end of the tail queue.</p>
<p>The macro <code>TAILQ_INSERT_AFTER</code> inserts the new element <var>elm</var> after the element <var>listelm</var>.</p>
<p>The macro <code>TAILQ_INSERT_BEFORE</code> inserts the new element <var>elm</var> before the element <var>listelm</var>.</p>
<p>The macro <code>TAILQ_LAST</code> returns the last item on the tail queue. If the tail queue is empty the return value is <code>NULL</code>.</p>
<p>The macro <code>TAILQ_NEXT</code> returns the next item on the tail queue, or NULL if this item is the last.</p>
<p>The macro <code>TAILQ_PREV</code> returns the previous item on the tail queue, or NULL if this item is the first.</p>
<p>The macro <code>TAILQ_REMOVE</code> removes the element <var>elm</var> from the tail queue.</p>
<p>The macro <code>TAILQ_SWAP</code> swaps the contents of <var>head1</var> and <var>head2</var>.</p> <h2>TAIL QUEUE EXAMPLE</h2> <pre>TAILQ_HEAD(tailhead, entry) head =
    TAILQ_HEAD_INITIALIZER(head);
struct tailhead *headp;			/* Tail queue head. */
struct entry {
	...
	TAILQ_ENTRY(entry) entries;	/* Tail queue. */
	...
} *n1, *n2, *n3, *np;

TAILQ_INIT(&amp;head);			/* Initialize the queue. */

n1 = malloc(sizeof(struct entry));	/* Insert at the head. */
TAILQ_INSERT_HEAD(&amp;head, n1, entries);

n1 = malloc(sizeof(struct entry));	/* Insert at the tail. */
TAILQ_INSERT_TAIL(&amp;head, n1, entries);

n2 = malloc(sizeof(struct entry));	/* Insert after. */
TAILQ_INSERT_AFTER(&amp;head, n1, n2, entries);

n3 = malloc(sizeof(struct entry));	/* Insert before. */
TAILQ_INSERT_BEFORE(n2, n3, entries);

TAILQ_REMOVE(&amp;head, n2, entries);	/* Deletion. */
free(n2);
					/* Forward traversal. */
TAILQ_FOREACH(np, &amp;head, entries)
	np-&gt; ...
					/* Safe forward traversal. */
TAILQ_FOREACH_SAFE(np, &amp;head, entries, np_temp) {
	np-&gt;do_stuff();
	...
	TAILQ_REMOVE(&amp;head, np, entries);
	free(np);
}
					/* Reverse traversal. */
TAILQ_FOREACH_REVERSE(np, &amp;head, tailhead, entries)
	np-&gt; ...
					/* TailQ Deletion. */
while (!TAILQ_EMPTY(&amp;head)) {
	n1 = TAILQ_FIRST(&amp;head);
	TAILQ_REMOVE(&amp;head, n1, entries);
	free(n1);
}
					/* Faster TailQ Deletion. */
n1 = TAILQ_FIRST(&amp;head);
while (n1 != NULL) {
	n2 = TAILQ_NEXT(n1, entries);
	free(n1);
	n1 = n2;
}
TAILQ_INIT(&amp;head);</pre> <h2>DIAGNOSTICS</h2>
<p>When debugging <code><a href="/docs/linux/man/3-queue/">queue</a>(3)</code>, it can be useful to trace queue changes. To enable tracing, define the macro <var>QUEUE_MACRO_DEBUG_TRACE</var> at compile time.</p>
<p>It can also be useful to trash pointers that have been unlinked from a queue, to detect use after removal. To enable pointer trashing, define the macro <var>QUEUE_MACRO_DEBUG_TRASH</var> at compile time. The macro <code>QMD_IS_TRASHED</code>(<var>void *ptr</var>) returns true if <var>ptr</var> has been trashed by the <var>QUEUE_MACRO_DEBUG_TRASH</var> option.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tree/">tree</a>(3bsd)</p> <h2>HISTORY</h2>
<p>The <code>queue</code> functions first appeared in 4.4BSD.</p>
