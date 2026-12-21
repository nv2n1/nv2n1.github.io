---
title: "list_head_initializer(3)"
name: "list_head_initializer"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list_head_initializer/"
description: "LIST_EMPTY, LIST_ENTRY, LIST_FIRST, LIST_FOREACH, LIST_HEAD, LIST_HEAD_INITIALIZER, LIST_INIT, LIST_INSERT_AFTER, LIST_INSERT_BEFORE, LIST_INSERT_HEAD, LIST_NEXT, LIST_REMOVE – implementation of a doubly linked list"
---

<p>LIST_EMPTY, LIST_ENTRY, LIST_FIRST, LIST_FOREACH, LIST_HEAD, LIST_HEAD_INITIALIZER, LIST_INIT, LIST_INSERT_AFTER, LIST_INSERT_BEFORE, LIST_INSERT_HEAD, LIST_NEXT, LIST_REMOVE – implementation of a doubly linked list</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
LIST_ENTRY(TYPE);
LIST_HEAD(HEADNAME, TYPE);
LIST_HEAD LIST_HEAD_INITIALIZER(LIST_HEAD head);
void LIST_INIT(LIST_HEAD *head);
int LIST_EMPTY(LIST_HEAD *head);
void LIST_INSERT_HEAD(LIST_HEAD *head,
                        struct TYPE *elm, LIST_ENTRY NAME);
void LIST_INSERT_BEFORE(struct TYPE *listelm,
                        struct TYPE *elm, LIST_ENTRY NAME);
void LIST_INSERT_AFTER(struct TYPE *listelm,
                        struct TYPE *elm, LIST_ENTRY NAME);
struct TYPE *LIST_FIRST(LIST_HEAD *head);
struct TYPE *LIST_NEXT(struct TYPE *elm, LIST_ENTRY NAME);
LIST_FOREACH(struct TYPE *var, LIST_HEAD *head, LIST_ENTRY NAME);
void LIST_REMOVE(struct TYPE *elm, LIST_ENTRY NAME);</code></pre><h2>DESCRIPTION</h2>
<p>These macros define and operate on doubly linked lists.</p>
<p>In the macro definitions, <i>TYPE</i> is the name of a user-defined structure, that must contain a field of type <i>LIST_ENTRY</i>, named <i>NAME</i>. The argument <i>HEADNAME</i> is the name of a user-defined structure that must be declared using the macro <b>LIST_HEAD</b>().</p> <h3>Creation</h3>
<p>A list is headed by a structure defined by the <b>LIST_HEAD</b>() macro. This structure contains a single pointer to the first element on the list. The elements are doubly linked so that an arbitrary element can be removed without traversing the list. New elements can be added to the list after an existing element, before an existing element, or at the head of the list. A <i>LIST_HEAD</i> structure is declared as follows:</p>

<pre>LIST_HEAD(HEADNAME, TYPE) head;
</pre><p>where <i>struct HEADNAME</i> is the structure to be defined, and <i>struct TYPE</i> is the type of the elements to be linked into the list. A pointer to the head of the list can later be declared as:</p>

<pre>struct HEADNAME *headp;
</pre><p>(The names <i>head</i> and <i>headp</i> are user selectable.)</p>
<p><b>LIST_ENTRY</b>() declares a structure that connects the elements in the list.</p>
<p><b>LIST_HEAD_INITIALIZER</b>() evaluates to an initializer for the list <i>head</i>.</p>
<p><b>LIST_INIT</b>() initializes the list referenced by <i>head</i>.</p>
<p><b>LIST_EMPTY</b>() evaluates to true if there are no elements in the list.</p> <h3>Insertion</h3>
<p><b>LIST_INSERT_HEAD</b>() inserts the new element <i>elm</i> at the head of the list.</p>
<p><b>LIST_INSERT_BEFORE</b>() inserts the new element <i>elm</i> before the element <i>listelm</i>.</p>
<p><b>LIST_INSERT_AFTER</b>() inserts the new element <i>elm</i> after the element <i>listelm</i>.</p> <h3>Traversal</h3>
<p><b>LIST_FIRST</b>() returns the first element in the list, or NULL if the list is empty.</p>
<p><b>LIST_NEXT</b>() returns the next element in the list, or NULL if this is the last.</p>
<p><b>LIST_FOREACH</b>() traverses the list referenced by <i>head</i> in the forward direction, assigning each element in turn to <i>var</i>.</p> <h3>Removal</h3>
<p><b>LIST_REMOVE</b>() removes the element <i>elm</i> from the list.</p> <h2>RETURN VALUE</h2>
<p><b>LIST_EMPTY</b>() returns nonzero if the list is empty, and zero if the list contains at least one entry.</p>
<p><b>LIST_FIRST</b>(), and <b>LIST_NEXT</b>() return a pointer to the first or next <i>TYPE</i> structure, respectively.</p>
<p><b>LIST_HEAD_INITIALIZER</b>() returns an initializer that can be assigned to the list <i>head</i>.</p> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>HISTORY</h2>
<p>4.4BSD.</p> <h2>BUGS</h2>
<p><b>LIST_FOREACH</b>() doesn't allow <i>var</i> to be removed or freed within the loop, as it would interfere with the traversal. <b>LIST_FOREACH_SAFE</b>(), which is present on the BSDs but is not present in glibc, fixes this limitation by allowing <i>var</i> to safely be removed from the list and freed from within the loop without interfering with the traversal.</p> <h2>EXAMPLES</h2>
<pre>#include &lt;stddef.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/queue.h&gt;
struct entry {
    int data;
    LIST_ENTRY(entry) entries;              /* List */
};
LIST_HEAD(listhead, entry);
int
main(void)
{
    struct entry *n1, *n2, *n3, *np;
    struct listhead head;                   /* List head */
    int i;
    LIST_INIT(&amp;head);                       /* Initialize the list */
    n1 = malloc(sizeof(struct entry));      /* Insert at the head */
    LIST_INSERT_HEAD(&amp;head, n1, entries);
    n2 = malloc(sizeof(struct entry));      /* Insert after */
    LIST_INSERT_AFTER(n1, n2, entries);
    n3 = malloc(sizeof(struct entry));      /* Insert before */
    LIST_INSERT_BEFORE(n2, n3, entries);
    i = 0;                                  /* Forward traversal */
    LIST_FOREACH(np, &amp;head, entries)
        np-&gt;data = i++;
    LIST_REMOVE(n2, entries);               /* Deletion */
    free(n2);
                                            /* Forward traversal */
    LIST_FOREACH(np, &amp;head, entries)
        printf(&quot;%i\n&quot;, np-&gt;data);
                                            /* List deletion */
    n1 = LIST_FIRST(&amp;head);
    while (n1 != NULL) {
        n2 = LIST_NEXT(n1, entries);
        free(n1);
        n1 = n2;
    }
    LIST_INIT(&amp;head);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-insque/">insque</a></b>(3), <b><a href="/docs/linux/man/7-queue/">queue</a></b>(7)</p>
