---
title: "slist_head_initializer(3)"
name: "slist_head_initializer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-slist_head_initializer/"
description: "SLIST_EMPTY, SLIST_ENTRY, SLIST_FIRST, SLIST_FOREACH, SLIST_HEAD, SLIST_HEAD_INITIALIZER, SLIST_INIT, SLIST_INSERT_AFTER, SLIST_INSERT_HEAD, SLIST_NEXT, SLIST_REMOVE, SLIST_REMOVE_HEAD – implementation of a singly linked list"
---

<p>SLIST_EMPTY, SLIST_ENTRY, SLIST_FIRST, SLIST_FOREACH, SLIST_HEAD, SLIST_HEAD_INITIALIZER, SLIST_INIT, SLIST_INSERT_AFTER, SLIST_INSERT_HEAD, SLIST_NEXT, SLIST_REMOVE, SLIST_REMOVE_HEAD – implementation of a singly linked list</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
SLIST_ENTRY(TYPE);
SLIST_HEAD(HEADNAME, TYPE);
SLIST_HEAD SLIST_HEAD_INITIALIZER(SLIST_HEAD head);
void SLIST_INIT(SLIST_HEAD *head);
int SLIST_EMPTY(SLIST_HEAD *head);
void SLIST_INSERT_HEAD(SLIST_HEAD *head,
                        struct TYPE *elm, SLIST_ENTRY NAME);
void SLIST_INSERT_AFTER(struct TYPE *listelm,
                        struct TYPE *elm, SLIST_ENTRY NAME);
struct TYPE *SLIST_FIRST(SLIST_HEAD *head);
struct TYPE *SLIST_NEXT(struct TYPE *elm, SLIST_ENTRY NAME);
SLIST_FOREACH(struct TYPE *var, SLIST_HEAD *head, SLIST_ENTRY NAME);
void SLIST_REMOVE(SLIST_HEAD *head, struct TYPE *elm, TYPE,
                        SLIST_ENTRY NAME);
void SLIST_REMOVE_HEAD(SLIST_HEAD *head,
                        SLIST_ENTRY NAME);</code></pre><h2>DESCRIPTION</h2>
<p>These macros define and operate on singly linked lists.</p>
<p>In the macro definitions, <i>TYPE</i> is the name of a user-defined structure, that must contain a field of type <i>SLIST_ENTRY</i>, named <i>NAME</i>. The argument <i>HEADNAME</i> is the name of a user-defined structure that must be declared using the macro <b>SLIST_HEAD</b>().</p> <h3>Creation</h3>
<p>A singly linked list is headed by a structure defined by the <b>SLIST_HEAD</b>() macro. This structure contains a single pointer to the first element on the list. The elements are singly linked for minimum space and pointer manipulation overhead at the expense of O(n) removal for arbitrary elements. New elements can be added to the list after an existing element or at the head of the list. An <i>SLIST_HEAD</i> structure is declared as follows:</p>

<pre>SLIST_HEAD(HEADNAME, TYPE) head;
</pre><p>where <i>struct HEADNAME</i> is the structure to be defined, and <i>struct TYPE</i> is the type of the elements to be linked into the list. A pointer to the head of the list can later be declared as:</p>

<pre>struct HEADNAME *headp;
</pre><p>(The names <i>head</i> and <i>headp</i> are user selectable.)</p>
<p><b>SLIST_ENTRY</b>() declares a structure that connects the elements in the list.</p>
<p><b>SLIST_HEAD_INITIALIZER</b>() evaluates to an initializer for the list <i>head</i>.</p>
<p><b>SLIST_INIT</b>() initializes the list referenced by <i>head</i>.</p>
<p><b>SLIST_EMPTY</b>() evaluates to true if there are no elements in the list.</p> <h3>Insertion</h3>
<p><b>SLIST_INSERT_HEAD</b>() inserts the new element <i>elm</i> at the head of the list.</p>
<p><b>SLIST_INSERT_AFTER</b>() inserts the new element <i>elm</i> after the element <i>listelm</i>.</p> <h3>Traversal</h3>
<p><b>SLIST_FIRST</b>() returns the first element in the list, or NULL if the list is empty.</p>
<p><b>SLIST_NEXT</b>() returns the next element in the list.</p>
<p><b>SLIST_FOREACH</b>() traverses the list referenced by <i>head</i> in the forward direction, assigning each element in turn to <i>var</i>.</p> <h3>Removal</h3>
<p><b>SLIST_REMOVE</b>() removes the element <i>elm</i> from the list.</p>
<p><b>SLIST_REMOVE_HEAD</b>() removes the element <i>elm</i> from the head of the list. For optimum efficiency, elements being removed from the head of the list should explicitly use this macro instead of the generic <b>SLIST_REMOVE</b>().</p> <h2>RETURN VALUE</h2>
<p><b>SLIST_EMPTY</b>() returns nonzero if the list is empty, and zero if the list contains at least one entry.</p>
<p><b>SLIST_FIRST</b>(), and <b>SLIST_NEXT</b>() return a pointer to the first or next <i>TYPE</i> structure, respectively.</p>
<p><b>SLIST_HEAD_INITIALIZER</b>() returns an initializer that can be assigned to the list <i>head</i>.</p> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>HISTORY</h2>
<p>4.4BSD.</p> <h2>BUGS</h2>
<p><b>SLIST_FOREACH</b>() doesn't allow <i>var</i> to be removed or freed within the loop, as it would interfere with the traversal. <b>SLIST_FOREACH_SAFE</b>(), which is present on the BSDs but is not present in glibc, fixes this limitation by allowing <i>var</i> to safely be removed from the list and freed from within the loop without interfering with the traversal.</p> <h2>EXAMPLES</h2>
<pre>#include &lt;stddef.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/queue.h&gt;
struct entry {
    int data;
    SLIST_ENTRY(entry) entries;             /* Singly linked list */
};
SLIST_HEAD(slisthead, entry);
int
main(void)
{
    struct entry *n1, *n2, *n3, *np;
    struct slisthead head;                  /* Singly linked list
                                               head */
    SLIST_INIT(&amp;head);                      /* Initialize the queue */
    n1 = malloc(sizeof(struct entry));      /* Insert at the head */
    SLIST_INSERT_HEAD(&amp;head, n1, entries);
    n2 = malloc(sizeof(struct entry));      /* Insert after */
    SLIST_INSERT_AFTER(n1, n2, entries);
    SLIST_REMOVE(&amp;head, n2, entry, entries);/* Deletion */
    free(n2);
    n3 = SLIST_FIRST(&amp;head);
    SLIST_REMOVE_HEAD(&amp;head, entries);      /* Deletion from the head */
    free(n3);
    for (unsigned int i = 0; i &lt; 5; i++) {
        n1 = malloc(sizeof(struct entry));
        SLIST_INSERT_HEAD(&amp;head, n1, entries);
        n1-&gt;data = i;
    }
                                            /* Forward traversal */
    SLIST_FOREACH(np, &amp;head, entries)
        printf(&quot;%i\n&quot;, np-&gt;data);
    while (!SLIST_EMPTY(&amp;head)) {           /* List deletion */
        n1 = SLIST_FIRST(&amp;head);
        SLIST_REMOVE_HEAD(&amp;head, entries);
        free(n1);
    }
    SLIST_INIT(&amp;head);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-insque/">insque</a></b>(3), <b><a href="/docs/linux/man/7-queue/">queue</a></b>(7)</p>
