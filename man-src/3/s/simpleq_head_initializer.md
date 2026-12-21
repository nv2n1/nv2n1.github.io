---
title: "SIMPLEQ_HEAD_INITIALIZER(3)"
name: "simpleq_head_initializer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-simpleq_head_initializer/"
description: "SIMPLEQ_EMPTY, SIMPLEQ_ENTRY, SIMPLEQ_FIRST, SIMPLEQ_FOREACH, SIMPLEQ_HEAD, SIMPLEQ_HEAD_INITIALIZER, SIMPLEQ_INIT, SIMPLEQ_INSERT_AFTER, SIMPLEQ_INSERT_HEAD, SIMPLEQ_INSERT_TAIL, SIMPLEQ_NEXT, SIMPLEQ_REMOVE, SIMPLEQ_REMOVE_HEAD, STAILQ_CONCAT, STAILQ_EMPTY, STAILQ_ENTRY, STAILQ_FIRST, STAILQ_FOREACH, STAILQ_HEAD, STAILQ_HEAD_INITIALIZER, STAILQ_INIT, STAILQ_INSERT_AFTER, STAILQ_INSERT_HEAD, STAILQ_INSERT_TAIL, STAILQ_NEXT, STAILQ_REMOVE, STAILQ_REMOVE_HEAD – implementation of a singly linked tail queue"
---

<p>SIMPLEQ_EMPTY, SIMPLEQ_ENTRY, SIMPLEQ_FIRST, SIMPLEQ_FOREACH, SIMPLEQ_HEAD, SIMPLEQ_HEAD_INITIALIZER, SIMPLEQ_INIT, SIMPLEQ_INSERT_AFTER, SIMPLEQ_INSERT_HEAD, SIMPLEQ_INSERT_TAIL, SIMPLEQ_NEXT, SIMPLEQ_REMOVE, SIMPLEQ_REMOVE_HEAD, STAILQ_CONCAT, STAILQ_EMPTY, STAILQ_ENTRY, STAILQ_FIRST, STAILQ_FOREACH, STAILQ_HEAD, STAILQ_HEAD_INITIALIZER, STAILQ_INIT, STAILQ_INSERT_AFTER, STAILQ_INSERT_HEAD, STAILQ_INSERT_TAIL, STAILQ_NEXT, STAILQ_REMOVE, STAILQ_REMOVE_HEAD, - implementation of a singly linked tail queue</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
STAILQ_ENTRY(TYPE);
STAILQ_HEAD(HEADNAME, TYPE);
STAILQ_HEAD STAILQ_HEAD_INITIALIZER(STAILQ_HEAD head);
void STAILQ_INIT(STAILQ_HEAD *head);
int STAILQ_EMPTY(STAILQ_HEAD *head);
void STAILQ_INSERT_HEAD(STAILQ_HEAD *head,
                         struct TYPE *elm, STAILQ_ENTRY NAME);
void STAILQ_INSERT_TAIL(STAILQ_HEAD *head,
                         struct TYPE *elm, STAILQ_ENTRY NAME);
void STAILQ_INSERT_AFTER(STAILQ_HEAD *head, struct TYPE *listelm,
                         struct TYPE *elm, STAILQ_ENTRY NAME);
struct TYPE *STAILQ_FIRST(STAILQ_HEAD *head);
struct TYPE *STAILQ_NEXT(struct TYPE *elm, STAILQ_ENTRY NAME);
STAILQ_FOREACH(struct TYPE *var, STAILQ_HEAD *head, STAILQ_ENTRY NAME);
void STAILQ_REMOVE(STAILQ_HEAD *head, struct TYPE *elm, TYPE,
                         STAILQ_ENTRY NAME);
void STAILQ_REMOVE_HEAD(STAILQ_HEAD *head,
                         STAILQ_ENTRY NAME);
void STAILQ_CONCAT(STAILQ_HEAD *head1, STAILQ_HEAD *head2);</code></pre><p>Note: Identical macros prefixed with SIMPLEQ instead of STAILQ exist; see VERSIONS.</p><h2>DESCRIPTION</h2>
<p>These macros define and operate on singly linked tail queues.</p>
<p>In the macro definitions, <i>TYPE</i> is the name of a user-defined structure, that must contain a field of type <i>STAILQ_ENTRY</i>, named <i>NAME</i>. The argument <i>HEADNAME</i> is the name of a user-defined structure that must be declared using the macro <b>STAILQ_HEAD</b>().</p> <h3>Creation</h3>
<p>A singly linked tail queue is headed by a structure defined by the <b>STAILQ_HEAD</b>() macro. This structure contains a pair of pointers, one to the first element in the tail queue and the other to the last element in the tail queue. The elements are singly linked for minimum space and pointer manipulation overhead at the expense of O(n) removal for arbitrary elements. New elements can be added to the tail queue after an existing element, at the head of the tail queue, or at the end of the tail queue. A <i>STAILQ_HEAD</i> structure is declared as follows:</p>

<pre>STAILQ_HEAD(HEADNAME, TYPE) head;
</pre><p>where <i>struct HEADNAME</i> is the structure to be defined, and <i>struct TYPE</i> is the type of the elements to be linked into the tail queue. A pointer to the head of the tail queue can later be declared as:</p>

<pre>struct HEADNAME *headp;
</pre><p>(The names <i>head</i> and <i>headp</i> are user selectable.)</p>
<p><b>STAILQ_ENTRY</b>() declares a structure that connects the elements in the tail queue.</p>
<p><b>STAILQ_HEAD_INITIALIZER</b>() evaluates to an initializer for the tail queue <i>head</i>.</p>
<p><b>STAILQ_INIT</b>() initializes the tail queue referenced by <i>head</i>.</p>
<p><b>STAILQ_EMPTY</b>() evaluates to true if there are no items on the tail queue.</p> <h3>Insertion</h3>
<p><b>STAILQ_INSERT_HEAD</b>() inserts the new element <i>elm</i> at the head of the tail queue.</p>
<p><b>STAILQ_INSERT_TAIL</b>() inserts the new element <i>elm</i> at the end of the tail queue.</p>
<p><b>STAILQ_INSERT_AFTER</b>() inserts the new element <i>elm</i> after the element <i>listelm</i>.</p> <h3>Traversal</h3>
<p><b>STAILQ_FIRST</b>() returns the first item on the tail queue or NULL if the tail queue is empty.</p>
<p><b>STAILQ_NEXT</b>() returns the next item on the tail queue, or NULL this item is the last.</p>
<p><b>STAILQ_FOREACH</b>() traverses the tail queue referenced by <i>head</i> in the forward direction, assigning each element in turn to <i>var</i>.</p> <h3>Removal</h3>
<p><b>STAILQ_REMOVE</b>() removes the element <i>elm</i> from the tail queue.</p>
<p><b>STAILQ_REMOVE_HEAD</b>() removes the element at the head of the tail queue. For optimum efficiency, elements being removed from the head of the tail queue should use this macro explicitly rather than the generic <b>STAILQ_REMOVE</b>() macro.</p> <h3>Other features</h3>
<p><b>STAILQ_CONCAT</b>() concatenates the tail queue headed by <i>head2</i> onto the end of the one headed by <i>head1</i> removing all entries from the former.</p> <h2>RETURN VALUE</h2>
<p><b>STAILQ_EMPTY</b>() returns nonzero if the queue is empty, and zero if the queue contains at least one entry.</p>
<p><b>STAILQ_FIRST</b>(), and <b>STAILQ_NEXT</b>() return a pointer to the first or next <i>TYPE</i> structure, respectively.</p>
<p><b>STAILQ_HEAD_INITIALIZER</b>() returns an initializer that can be assigned to the queue <i>head</i>.</p> <h2>VERSIONS</h2>
<p>Some BSDs provide SIMPLEQ instead of STAILQ. They are identical, but for historical reasons they were named differently on different BSDs. STAILQ originated on FreeBSD, and SIMPLEQ originated on NetBSD. For compatibility reasons, some systems provide both sets of macros. glibc provides both STAILQ and SIMPLEQ, which are identical except for a missing SIMPLEQ equivalent to <b>STAILQ_CONCAT</b>().</p> <h2>BUGS</h2>
<p><b>STAILQ_FOREACH</b>() doesn't allow <i>var</i> to be removed or freed within the loop, as it would interfere with the traversal. <b>STAILQ_FOREACH_SAFE</b>(), which is present on the BSDs but is not present in glibc, fixes this limitation by allowing <i>var</i> to safely be removed from the list and freed from within the loop without interfering with the traversal.</p> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>HISTORY</h2>
<p>4.4BSD.</p> <h2>EXAMPLES</h2>
<pre>#include &lt;stddef.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/queue.h&gt;
struct entry {
    int data;
    STAILQ_ENTRY(entry) entries;        /* Singly linked tail queue */
};
STAILQ_HEAD(stailhead, entry);
int
main(void)
{
    struct entry *n1, *n2, *n3, *np;
    struct stailhead head;                  /* Singly linked tail queue
                                               head */
    STAILQ_INIT(&amp;head);                     /* Initialize the queue */
    n1 = malloc(sizeof(struct entry));      /* Insert at the head */
    STAILQ_INSERT_HEAD(&amp;head, n1, entries);
    n1 = malloc(sizeof(struct entry));      /* Insert at the tail */
    STAILQ_INSERT_TAIL(&amp;head, n1, entries);
    n2 = malloc(sizeof(struct entry));      /* Insert after */
    STAILQ_INSERT_AFTER(&amp;head, n1, n2, entries);
    STAILQ_REMOVE(&amp;head, n2, entry, entries); /* Deletion */
    free(n2);
    n3 = STAILQ_FIRST(&amp;head);
    STAILQ_REMOVE_HEAD(&amp;head, entries);     /* Deletion from the head */
    free(n3);
    n1 = STAILQ_FIRST(&amp;head);
    n1-&gt;data = 0;
    for (unsigned int i = 1; i &lt; 5; i++) {
        n1 = malloc(sizeof(struct entry));
        STAILQ_INSERT_HEAD(&amp;head, n1, entries);
        n1-&gt;data = i;
    }
                                            /* Forward traversal */
    STAILQ_FOREACH(np, &amp;head, entries)
        printf(&quot;%i\n&quot;, np-&gt;data);
                                            /* TailQ deletion */
    n1 = STAILQ_FIRST(&amp;head);
    while (n1 != NULL) {
        n2 = STAILQ_NEXT(n1, entries);
        free(n1);
        n1 = n2;
    }
    STAILQ_INIT(&amp;head);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-insque/">insque</a></b>(3), <b><a href="/docs/linux/man/7-queue/">queue</a></b>(7)</p>
