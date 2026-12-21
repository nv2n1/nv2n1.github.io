---
title: "tdestroy(3)"
name: "tdestroy"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tdestroy/"
description: "tsearch, tfind, tdelete, twalk, twalk_r, tdestroy – manage a binary search tree"
---

<p>tsearch, tfind, tdelete, twalk, twalk_r, tdestroy – manage a binary search tree</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;search.h&gt;
typedef enum { preorder, postorder, endorder, leaf } VISIT;
void *tfind(const void *key, void *const *rootp,
            typeof(int (const void *, const void *)) *compar);
void *tsearch(const void *key, void **rootp,
            typeof(int (const void *, const void *)) *compar);
void *tdelete(const void *restrict key, void **restrict rootp,
            typeof(int (const void *, const void *)) *compar);
void twalk(const void *root,
            typeof(void (const void *nodep, VISIT which, int depth))
                *action);
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;search.h&gt;
void twalk_r(const void *root,
            typeof(void (const void *nodep, VISIT which, void *closure))
                *action,
            void *closure);
void tdestroy(void *root,
            typeof(void (void *nodep)) *free_node);</code></pre><h2>DESCRIPTION</h2>
<p><b>tsearch</b>(), <b>tfind</b>(), <b>twalk</b>(), and <b>tdelete</b>() manage a binary search tree. They are generalized from Knuth (6.2.2) Algorithm T. The first field in each node of the tree is a pointer to the corresponding data item. (The calling program must store the actual data.) <i>compar</i> points to a comparison routine, which takes pointers to two items. It should return an integer which is negative, zero, or positive, depending on whether the first item is less than, equal to, or greater than the second.</p>
<p><b>tsearch</b>() searches the tree for an item. <i>key</i> points to the item to be searched for. <i>rootp</i> points to a variable which points to the root of the tree. If the tree is empty, then the variable that <i>rootp</i> points to should be set to NULL. If the item is found in the tree, then <b>tsearch</b>() returns a pointer to the corresponding tree node. (In other words, <b>tsearch</b>() returns a pointer to a pointer to the data item.) If the item is not found, then <b>tsearch</b>() adds it, and returns a pointer to the corresponding tree node.</p>
<p><b>tfind</b>() is like <b>tsearch</b>(), except that if the item is not found, then <b>tfind</b>() returns NULL.</p>
<p><b>tdelete</b>() deletes an item from the tree. Its arguments are the same as for <b>tsearch</b>().</p>
<p><b>twalk</b>() performs depth-first, left-to-right traversal of a binary tree. <i>root</i> points to the starting node for the traversal. If that node is not the root, then only part of the tree will be visited. <b>twalk</b>() calls the user function <i>action</i> each time a node is visited (that is, three times for an internal node, and once for a leaf). <i>action</i>, in turn, takes three arguments. The first argument is a pointer to the node being visited. The structure of the node is unspecified, but it is possible to cast the pointer to a pointer-to-pointer-to-element in order to access the element stored within the node. The application must not modify the structure pointed to by this argument. The second argument is an integer which takes one of the values <b>preorder</b>, <b>postorder</b>, or <b>endorder</b> depending on whether this is the first, second, or third visit to the internal node, or the value <b>leaf</b> if this is the single visit to a leaf node. (These symbols are defined in <i>&lt;search.h&gt;</i>.) The third argument is the depth of the node; the root node has depth zero.</p>
<p>(More commonly, <b>preorder</b>, <b>postorder</b>, and <b>endorder</b> are known as <b>preorder</b>, <b>inorder</b>, and <b>postorder</b>: before visiting the children, after the first and before the second, and after visiting the children. Thus, the choice of name <b>postorder</b> is rather confusing.)</p>
<p><b>twalk_r</b>() is similar to <b>twalk</b>(), but instead of the <i>depth</i> argument, the <i>closure</i> argument pointer is passed to each invocation of the action callback, unchanged. This pointer can be used to pass information to and from the callback function in a thread-safe fashion, without resorting to global variables.</p>
<p><b>tdestroy</b>() removes the whole tree pointed to by <i>root</i>, freeing all resources allocated by the <b>tsearch</b>() function. For the data in each tree node the function <i>free_node</i> is called. The pointer to the data is passed as the argument to the function. If no such work is necessary, <i>free_node</i> must point to a function doing nothing.</p> <h2>RETURN VALUE</h2>
<p><b>tsearch</b>() returns a pointer to a matching node in the tree, or to the newly added node, or NULL if there was insufficient memory to add the item. <b>tfind</b>() returns a pointer to the node, or NULL if no match is found. If there are multiple items that match the key, the item whose node is returned is unspecified.</p>
<p><b>tdelete</b>() returns a pointer to the parent of the node deleted, or NULL if the item was not found. If the deleted node was the root node, <b>tdelete</b>() returns a dangling pointer that must not be accessed.</p>
<p><b>tsearch</b>(), <b>tfind</b>(), and <b>tdelete</b>() also return NULL if <i>rootp</i> was NULL on entry.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>tsearch (), tfind (), tdelete ()</td> <td>Thread safety</td> <td>MT-Safe race:rootp</td> </tr> <tr> <td>twalk ()</td> <td>Thread safety</td> <td>MT-Safe race:root</td> </tr> <tr> <td>twalk_r ()</td> <td>Thread safety</td> <td>MT-Safe race:root</td> </tr> <tr> <td>tdestroy ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>tsearch</b>()</dt> 
 
<dt><b>tfind</b>()</dt> 
 
<dt><b>tdelete</b>()</dt> 
 
<dt><b>twalk</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>tdestroy</b>()</dt> 
 
<dt><b>twalk_r</b>()</dt> 
<dd>GNU.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>tsearch</b>()</dt> 
 
<dt><b>tfind</b>()</dt> 
 
<dt><b>tdelete</b>()</dt> 
 
<dt><b>twalk</b>()</dt> 
<dd>POSIX.1-2001, POSIX.1-2008, SVr4.</dd> 
<dt><b>twalk_r</b>()</dt> 
<dd>glibc 2.30.</dd>
</dl> <h2>NOTES</h2>
<p><b>twalk</b>() takes a pointer to the root, while the other functions take a pointer to a variable which points to the root.</p>
<p><b>tdelete</b>() frees the memory required for the node in the tree. The user is responsible for freeing the memory for the corresponding data.</p>
<p>The example program depends on the fact that <b>twalk</b>() makes no further reference to a node after calling the user function with argument &quot;endorder&quot; or &quot;leaf&quot;. This works with the GNU library implementation, but is not in the System V documentation.</p> <h2>EXAMPLES</h2>
<p>The following program inserts twelve random numbers into a binary tree, where duplicate numbers are collapsed, then prints the numbers in order.</p>

<pre>#define _GNU_SOURCE     /* Expose declaration of tdestroy() */
#include &lt;search.h&gt;
#include &lt;stddef.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;time.h&gt;
static void *root = NULL;
static void *
xmalloc(size_t n)
{
    void *p;
    p = malloc(n);
    if (p)
        return p;
    fprintf(stderr, &quot;insufficient memory\n&quot;);
    exit(EXIT_FAILURE);
}
static int
compare(const void *pa, const void *pb)
{
    if (*(int *) pa &lt; *(int *) pb)
        return -1;
    if (*(int *) pa &gt; *(int *) pb)
        return 1;
    return 0;
}
static void
action(const void *nodep, VISIT which, int depth)
{
    int *datap;
    switch (which) {
    case preorder:
        break;
    case postorder:
        datap = *(int **) nodep;
        printf(&quot;%6d\n&quot;, *datap);
        break;
    case endorder:
        break;
    case leaf:
        datap = *(int **) nodep;
        printf(&quot;%6d\n&quot;, *datap);
        break;
    }
}
int
main(void)
{
    int  *ptr;
    int  **val;
    srand(time(NULL));
    for (unsigned int i = 0; i &lt; 12; i++) {
        ptr = xmalloc(sizeof(*ptr));
        *ptr = rand() &amp; 0xff;
        val = tsearch(ptr, &amp;root, compare);
        if (val == NULL)
            exit(EXIT_FAILURE);
        if (*val != ptr)
            free(ptr);
    }
    twalk(root, action);
    tdestroy(root, free);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-bsearch/">bsearch</a></b>(3), <b><a href="/docs/linux/man/3-hsearch/">hsearch</a></b>(3), <b><a href="/docs/linux/man/3-lsearch/">lsearch</a></b>(3), <b><a href="/docs/linux/man/3-qsort/">qsort</a></b>(3)</p>
