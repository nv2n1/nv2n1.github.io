---
title: "circleq_head_initializer(3)"
name: "circleq_head_initializer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-circleq_head_initializer/"
description: "CIRCLEQ_EMPTY, CIRCLEQ_ENTRY, CIRCLEQ_FIRST, CIRCLEQ_FOREACH, CIRCLEQ_FOREACH_REVERSE, CIRCLEQ_HEAD, CIRCLEQ_HEAD_INITIALIZER, CIRCLEQ_INIT, CIRCLEQ_INSERT_AFTER, CIRCLEQ_INSERT_BEFORE, CIRCLEQ_INSERT_HEAD, CIRCLEQ_INSERT_TAIL, CIRCLEQ_LAST, CIRCLEQ_LOOP_NEXT, CIRCLEQ_LOOP_PREV, CIRCLEQ_NEXT, CIRCLEQ_PREV, CIRCLEQ_REMOVE – implementation of a doubly linked circular queue"
---

<p>CIRCLEQ_EMPTY, CIRCLEQ_ENTRY, CIRCLEQ_FIRST, CIRCLEQ_FOREACH, CIRCLEQ_FOREACH_REVERSE, CIRCLEQ_HEAD, CIRCLEQ_HEAD_INITIALIZER, CIRCLEQ_INIT, CIRCLEQ_INSERT_AFTER, CIRCLEQ_INSERT_BEFORE, CIRCLEQ_INSERT_HEAD, CIRCLEQ_INSERT_TAIL, CIRCLEQ_LAST, CIRCLEQ_LOOP_NEXT, CIRCLEQ_LOOP_PREV, CIRCLEQ_NEXT, CIRCLEQ_PREV, CIRCLEQ_REMOVE - implementation of a doubly linked circular queue</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
CIRCLEQ_ENTRY(TYPE);
CIRCLEQ_HEAD(HEADNAME, TYPE);
CIRCLEQ_HEAD CIRCLEQ_HEAD_INITIALIZER(CIRCLEQ_HEAD head);
void CIRCLEQ_INIT(CIRCLEQ_HEAD *head);
int CIRCLEQ_EMPTY(CIRCLEQ_HEAD *head);
void CIRCLEQ_INSERT_HEAD(CIRCLEQ_HEAD *head,
                           struct TYPE *elm, CIRCLEQ_ENTRY NAME);
void CIRCLEQ_INSERT_TAIL(CIRCLEQ_HEAD *head,
                           struct TYPE *elm, CIRCLEQ_ENTRY NAME);
void CIRCLEQ_INSERT_BEFORE(CIRCLEQ_HEAD *head, struct TYPE *listelm,
                           struct TYPE *elm, CIRCLEQ_ENTRY NAME);
void CIRCLEQ_INSERT_AFTER(CIRCLEQ_HEAD *head, struct TYPE *listelm,
                           struct TYPE *elm, CIRCLEQ_ENTRY NAME);
struct TYPE *CIRCLEQ_FIRST(CIRCLEQ_HEAD *head);
struct TYPE *CIRCLEQ_LAST(CIRCLEQ_HEAD *head);
struct TYPE *CIRCLEQ_PREV(struct TYPE *elm, CIRCLEQ_ENTRY NAME);
struct TYPE *CIRCLEQ_NEXT(struct TYPE *elm, CIRCLEQ_ENTRY NAME);
struct TYPE *CIRCLEQ_LOOP_PREV(CIRCLEQ_HEAD *head,
                           struct TYPE *elm, CIRCLEQ_ENTRY NAME);
struct TYPE *CIRCLEQ_LOOP_NEXT(CIRCLEQ_HEAD *head,
                           struct TYPE *elm, CIRCLEQ_ENTRY NAME);
CIRCLEQ_FOREACH(struct TYPE *var, CIRCLEQ_HEAD *head,
                           CIRCLEQ_ENTRY NAME);
CIRCLEQ_FOREACH_REVERSE(struct TYPE *var, CIRCLEQ_HEAD *head,
                           CIRCLEQ_ENTRY NAME);
void CIRCLEQ_REMOVE(CIRCLEQ_HEAD *head, struct TYPE *elm,
                           CIRCLEQ_ENTRY NAME);</code></pre><h2>DESCRIPTION</h2>
<p>These macros define and operate on doubly linked circular queues.</p>
<p>In the macro definitions, <i>TYPE</i> is the name of a user-defined structure, that must contain a field of type <i>CIRCLEQ_ENTRY</i>, named <i>NAME</i>. The argument <i>HEADNAME</i> is the name of a user-defined structure that must be declared using the macro <b>CIRCLEQ_HEAD</b>().</p> <h3>Creation</h3>
<p>A circular queue is headed by a structure defined by the <b>CIRCLEQ_HEAD</b>() macro. This structure contains a pair of pointers, one to the first element in the queue and the other to the last element in the queue. The elements are doubly linked so that an arbitrary element can be removed without traversing the queue. New elements can be added to the queue after an existing element, before an existing element, at the head of the queue, or at the end of the queue. A <i>CIRCLEQ_HEAD</i> structure is declared as follows:</p>

<pre>CIRCLEQ_HEAD(HEADNAME, TYPE) head;
</pre><p>where <i>struct HEADNAME</i> is the structure to be defined, and <i>struct TYPE</i> is the type of the elements to be linked into the queue. A pointer to the head of the queue can later be declared as:</p>

<pre>struct HEADNAME *headp;
</pre><p>(The names <i>head</i> and <i>headp</i> are user selectable.)</p>
<p><b>CIRCLEQ_ENTRY</b>() declares a structure that connects the elements in the queue.</p>
<p><b>CIRCLEQ_HEAD_INITIALIZER</b>() evaluates to an initializer for the queue <i>head</i>.</p>
<p><b>CIRCLEQ_INIT</b>() initializes the queue referenced by <i>head</i>.</p>
<p><b>CIRCLEQ_EMPTY</b>() evaluates to true if there are no items on the queue.</p> <h3>Insertion</h3>
<p><b>CIRCLEQ_INSERT_HEAD</b>() inserts the new element <i>elm</i> at the head of the queue.</p>
<p><b>CIRCLEQ_INSERT_TAIL</b>() inserts the new element <i>elm</i> at the end of the queue.</p>
<p><b>CIRCLEQ_INSERT_BEFORE</b>() inserts the new element <i>elm</i> before the element <i>listelm</i>.</p>
<p><b>CIRCLEQ_INSERT_AFTER</b>() inserts the new element <i>elm</i> after the element <i>listelm</i>.</p> <h3>Traversal</h3>
<p><b>CIRCLEQ_FIRST</b>() returns the first item on the queue.</p>
<p><b>CIRCLEQ_LAST</b>() returns the last item on the queue.</p>
<p><b>CIRCLEQ_PREV</b>() returns the previous item on the queue, or <i>&amp;head</i> if this item is the first one.</p>
<p><b>CIRCLEQ_NEXT</b>() returns the next item on the queue, or <i>&amp;head</i> if this item is the last one.</p>
<p><b>CIRCLEQ_LOOP_PREV</b>() returns the previous item on the queue. If <i>elm</i> is the first element on the queue, the last element is returned.</p>
<p><b>CIRCLEQ_LOOP_NEXT</b>() returns the next item on the queue. If <i>elm</i> is the last element on the queue, the first element is returned.</p>
<p><b>CIRCLEQ_FOREACH</b>() traverses the queue referenced by <i>head</i> in the forward direction, assigning each element in turn to <i>var</i>. <i>var</i> is set to <i>&amp;head</i> if the loop completes normally, or if there were no elements.</p>
<p><b>CIRCLEQ_FOREACH_REVERSE</b>() traverses the queue referenced by <i>head</i> in the reverse direction, assigning each element in turn to <i>var</i>.</p> <h3>Removal</h3>
<p><b>CIRCLEQ_REMOVE</b>() removes the element <i>elm</i> from the queue.</p> <h2>RETURN VALUE</h2>
<p><b>CIRCLEQ_EMPTY</b>() returns nonzero if the queue is empty, and zero if the queue contains at least one entry.</p>
<p><b>CIRCLEQ_FIRST</b>(), <b>CIRCLEQ_LAST</b>(), <b>CIRCLEQ_LOOP_PREV</b>(), and <b>CIRCLEQ_LOOP_NEXT</b>() return a pointer to the first, last, previous, or next <i>TYPE</i> structure, respectively.</p>
<p><b>CIRCLEQ_PREV</b>(), and <b>CIRCLEQ_NEXT</b>() are similar to their <b>CIRCLEQ_LOOP_*</b>() counterparts, except that if the argument is the first or last element, respectively, they return <i>&amp;head</i>.</p>
<p><b>CIRCLEQ_HEAD_INITIALIZER</b>() returns an initializer that can be assigned to the queue <i>head</i>.</p> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>BUGS</h2>
<p><b>CIRCLEQ_FOREACH</b>() and <b>CIRCLEQ_FOREACH_REVERSE</b>() don't allow <i>var</i> to be removed or freed within the loop, as it would interfere with the traversal. <b>CIRCLEQ_FOREACH_SAFE</b>() and <b>CIRCLEQ_FOREACH_REVERSE_SAFE</b>(), which are present on the BSDs but are not present in glibc, fix this limitation by allowing <i>var</i> to safely be removed from the list and freed from within the loop without interfering with the traversal.</p> <h2>EXAMPLES</h2>
<pre>#include &lt;stddef.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/queue.h&gt;
struct entry {
    int data;
    CIRCLEQ_ENTRY(entry) entries;           /* Queue */
};
CIRCLEQ_HEAD(circlehead, entry);
int
main(void)
{
    struct entry *n1, *n2, *n3, *np;
    struct circlehead head;                 /* Queue head */
    int i;
    CIRCLEQ_INIT(&amp;head);                    /* Initialize the queue */
    n1 = malloc(sizeof(struct entry));      /* Insert at the head */
    CIRCLEQ_INSERT_HEAD(&amp;head, n1, entries);
    n1 = malloc(sizeof(struct entry));      /* Insert at the tail */
    CIRCLEQ_INSERT_TAIL(&amp;head, n1, entries);
    n2 = malloc(sizeof(struct entry));      /* Insert after */
    CIRCLEQ_INSERT_AFTER(&amp;head, n1, n2, entries);
    n3 = malloc(sizeof(struct entry));      /* Insert before */
    CIRCLEQ_INSERT_BEFORE(&amp;head, n2, n3, entries);
    CIRCLEQ_REMOVE(&amp;head, n2, entries);     /* Deletion */
    free(n2);
                                            /* Forward traversal */
    i = 0;
    CIRCLEQ_FOREACH(np, &amp;head, entries)
        np-&gt;data = i++;
                                            /* Reverse traversal */
    CIRCLEQ_FOREACH_REVERSE(np, &amp;head, entries)
        printf(&quot;%i\n&quot;, np-&gt;data);
                                            /* Queue deletion */
    n1 = CIRCLEQ_FIRST(&amp;head);
    while (n1 != (void *)&amp;head) {
        n2 = CIRCLEQ_NEXT(n1, entries);
        free(n1);
        n1 = n2;
    }
    CIRCLEQ_INIT(&amp;head);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-insque/">insque</a></b>(3), <b><a href="/docs/linux/man/7-queue/">queue</a></b>(7)</p>
