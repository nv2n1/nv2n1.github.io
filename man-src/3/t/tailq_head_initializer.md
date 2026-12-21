---
title: "tailq_head_initializer(3)"
name: "tailq_head_initializer"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tailq_head_initializer/"
description: "TAILQ_CONCAT, TAILQ_EMPTY, TAILQ_ENTRY, TAILQ_FIRST, TAILQ_FOREACH, TAILQ_FOREACH_REVERSE, TAILQ_HEAD, TAILQ_HEAD_INITIALIZER, TAILQ_INIT, TAILQ_INSERT_AFTER, TAILQ_INSERT_BEFORE, TAILQ_INSERT_HEAD, TAILQ_INSERT_TAIL, TAILQ_LAST, TAILQ_NEXT, TAILQ_PREV, TAILQ_REMOVE – implementation of a doubly linked tail queue"
---

<p>TAILQ_CONCAT, TAILQ_EMPTY, TAILQ_ENTRY, TAILQ_FIRST, TAILQ_FOREACH, TAILQ_FOREACH_REVERSE, TAILQ_HEAD, TAILQ_HEAD_INITIALIZER, TAILQ_INIT, TAILQ_INSERT_AFTER, TAILQ_INSERT_BEFORE, TAILQ_INSERT_HEAD, TAILQ_INSERT_TAIL, TAILQ_LAST, TAILQ_NEXT, TAILQ_PREV, TAILQ_REMOVE - implementation of a doubly linked tail queue</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
TAILQ_ENTRY(TYPE);
TAILQ_HEAD(HEADNAME, TYPE);
TAILQ_HEAD TAILQ_HEAD_INITIALIZER(TAILQ_HEAD head);
void TAILQ_INIT(TAILQ_HEAD *head);
int TAILQ_EMPTY(TAILQ_HEAD *head);
void TAILQ_INSERT_HEAD(TAILQ_HEAD *head,
                         struct TYPE *elm, TAILQ_ENTRY NAME);
void TAILQ_INSERT_TAIL(TAILQ_HEAD *head,
                         struct TYPE *elm, TAILQ_ENTRY NAME);
void TAILQ_INSERT_BEFORE(struct TYPE *listelm,
                         struct TYPE *elm, TAILQ_ENTRY NAME);
void TAILQ_INSERT_AFTER(TAILQ_HEAD *head, struct TYPE *listelm,
                         struct TYPE *elm, TAILQ_ENTRY NAME);
struct TYPE *TAILQ_FIRST(TAILQ_HEAD *head);
struct TYPE *TAILQ_LAST(TAILQ_HEAD *head, HEADNAME);
struct TYPE *TAILQ_PREV(struct TYPE *elm, HEADNAME, TAILQ_ENTRY NAME);
struct TYPE *TAILQ_NEXT(struct TYPE *elm, TAILQ_ENTRY NAME);
TAILQ_FOREACH(struct TYPE *var, TAILQ_HEAD *head,
                         TAILQ_ENTRY NAME);
TAILQ_FOREACH_REVERSE(struct TYPE *var, TAILQ_HEAD *head, HEADNAME,
                         TAILQ_ENTRY NAME);
void TAILQ_REMOVE(TAILQ_HEAD *head, struct TYPE *elm,
                         TAILQ_ENTRY NAME);
void TAILQ_CONCAT(TAILQ_HEAD *head1, TAILQ_HEAD *head2,
                         TAILQ_ENTRY NAME);</code></pre><h2>DESCRIPTION</h2>
<p>These macros define and operate on doubly linked tail queues.</p>
<p>In the macro definitions, <i>TYPE</i> is the name of a user defined structure, that must contain a field of type <i>TAILQ_ENTRY</i>, named <i>NAME</i>. The argument <i>HEADNAME</i> is the name of a user defined structure that must be declared using the macro <b>TAILQ_HEAD</b>().</p> <h3>Creation</h3>
<p>A tail queue is headed by a structure defined by the <b>TAILQ_HEAD</b>() macro. This structure contains a pair of pointers, one to the first element in the queue and the other to the last element in the queue. The elements are doubly linked so that an arbitrary element can be removed without traversing the queue. New elements can be added to the queue after an existing element, before an existing element, at the head of the queue, or at the end of the queue. A <i>TAILQ_HEAD</i> structure is declared as follows:</p>

<pre>TAILQ_HEAD(HEADNAME, TYPE) head;
</pre><p>where <i>struct HEADNAME</i> is the structure to be defined, and <i>struct TYPE</i> is the type of the elements to be linked into the queue. A pointer to the head of the queue can later be declared as:</p>

<pre>struct HEADNAME *headp;
</pre><p>(The names <i>head</i> and <i>headp</i> are user selectable.)</p>
<p><b>TAILQ_ENTRY</b>() declares a structure that connects the elements in the queue.</p>
<p><b>TAILQ_HEAD_INITIALIZER</b>() evaluates to an initializer for the queue <i>head</i>.</p>
<p><b>TAILQ_INIT</b>() initializes the queue referenced by</p>
<p><b>TAILQ_EMPTY</b>() evaluates to true if there are no items on the queue. <i>head</i>.</p> <h3>Insertion</h3>
<p><b>TAILQ_INSERT_HEAD</b>() inserts the new element <i>elm</i> at the head of the queue.</p>
<p><b>TAILQ_INSERT_TAIL</b>() inserts the new element <i>elm</i> at the end of the queue.</p>
<p><b>TAILQ_INSERT_BEFORE</b>() inserts the new element <i>elm</i> before the element <i>listelm</i>.</p>
<p><b>TAILQ_INSERT_AFTER</b>() inserts the new element <i>elm</i> after the element <i>listelm</i>.</p> <h3>Traversal</h3>
<p><b>TAILQ_FIRST</b>() returns the first item on the queue, or NULL if the queue is empty.</p>
<p><b>TAILQ_LAST</b>() returns the last item on the queue. If the queue is empty the return value is NULL.</p>
<p><b>TAILQ_PREV</b>() returns the previous item on the queue, or NULL if this item is the first.</p>
<p><b>TAILQ_NEXT</b>() returns the next item on the queue, or NULL if this item is the last.</p>
<p><b>TAILQ_FOREACH</b>() traverses the queue referenced by <i>head</i> in the forward direction, assigning each element in turn to <i>var</i>. <i>var</i> is set to NULL if the loop completes normally, or if there were no elements.</p>
<p><b>TAILQ_FOREACH_REVERSE</b>() traverses the queue referenced by <i>head</i> in the reverse direction, assigning each element in turn to <i>var</i>.</p> <h3>Removal</h3>
<p><b>TAILQ_REMOVE</b>() removes the element <i>elm</i> from the queue.</p> <h3>Other features</h3>
<p><b>TAILQ_CONCAT</b>() concatenates the queue headed by <i>head2</i> onto the end of the one headed by <i>head1</i> removing all entries from the former.</p> <h2>RETURN VALUE</h2>
<p><b>TAILQ_EMPTY</b>() returns nonzero if the queue is empty, and zero if the queue contains at least one entry.</p>
<p><b>TAILQ_FIRST</b>(), <b>TAILQ_LAST</b>(), <b>TAILQ_PREV</b>(), and <b>TAILQ_NEXT</b>() return a pointer to the first, last, previous, or next <i>TYPE</i> structure, respectively.</p>
<p><b>TAILQ_HEAD_INITIALIZER</b>() returns an initializer that can be assigned to the queue <i>head</i>.</p> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>HISTORY</h2>
<p>4.4BSD.</p> <h2>CAVEATS</h2>
<p><b>TAILQ_FOREACH</b>() and <b>TAILQ_FOREACH_REVERSE</b>() don't allow <i>var</i> to be removed or freed within the loop, as it would interfere with the traversal. <b>TAILQ_FOREACH_SAFE</b>() and <b>TAILQ_FOREACH_REVERSE_SAFE</b>(), which are present on the BSDs but are not present in glibc, fix this limitation by allowing <i>var</i> to safely be removed from the list and freed from within the loop without interfering with the traversal.</p> <h2>EXAMPLES</h2>
<pre>#include &lt;stddef.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/queue.h&gt;
struct entry {
    int data;
    TAILQ_ENTRY(entry) entries;             /* Tail queue */
};
TAILQ_HEAD(tailhead, entry);
int
main(void)
{
    struct entry *n1, *n2, *n3, *np;
    struct tailhead head;                   /* Tail queue head */
    int i;
    TAILQ_INIT(&amp;head);                      /* Initialize the queue */
    n1 = malloc(sizeof(struct entry));      /* Insert at the head */
    TAILQ_INSERT_HEAD(&amp;head, n1, entries);
    n1 = malloc(sizeof(struct entry));      /* Insert at the tail */
    TAILQ_INSERT_TAIL(&amp;head, n1, entries);
    n2 = malloc(sizeof(struct entry));      /* Insert after */
    TAILQ_INSERT_AFTER(&amp;head, n1, n2, entries);
    n3 = malloc(sizeof(struct entry));      /* Insert before */
    TAILQ_INSERT_BEFORE(n2, n3, entries);
    TAILQ_REMOVE(&amp;head, n2, entries);       /* Deletion */
    free(n2);
                                            /* Forward traversal */
    i = 0;
    TAILQ_FOREACH(np, &amp;head, entries)
        np-&gt;data = i++;
                                            /* Reverse traversal */
    TAILQ_FOREACH_REVERSE(np, &amp;head, tailhead, entries)
        printf(&quot;%i\n&quot;, np-&gt;data);
                                            /* TailQ deletion */
    n1 = TAILQ_FIRST(&amp;head);
    while (n1 != NULL) {
        n2 = TAILQ_NEXT(n1, entries);
        free(n1);
        n1 = n2;
    }
    TAILQ_INIT(&amp;head);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-insque/">insque</a></b>(3), <b><a href="/docs/linux/man/7-queue/">queue</a></b>(7)</p>
