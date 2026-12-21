---

title: "insque(3)"
name: "insque"
section: "3"
letter: "i"
url: "/docs/linux/man/3-insque/"
description: "insque, remque – insert/remove an item from a queue"
---

<p>insque, remque – insert/remove an item from a queue</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;search.h&gt;
void insque(void *elem, void *prev);
void remque(void *elem);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>insque(), remque():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>insque</b>() and <b>remque</b>() functions manipulate doubly linked lists. Each element in the list is a structure of which the first two elements are a forward and a backward pointer. The linked list may be linear (i.e., NULL forward pointer at the end of the list and NULL backward pointer at the start of the list) or circular.</p>
<p>The <b>insque</b>() function inserts the element pointed to by <i>elem</i> immediately after the element pointed to by <i>prev</i>.</p>
<p>If the list is linear, then the call <i>insque(elem, NULL)</i> can be used to insert the initial list element, and the call sets the forward and backward pointers of <i>elem</i> to NULL.</p>
<p>If the list is circular, the caller should ensure that the forward and backward pointers of the first element are initialized to point to that element, and the <i>prev</i> argument of the <b>insque</b>() call should also point to the element.</p>
<p>The <b>remque</b>() function removes the element pointed to by <i>elem</i> from the doubly linked list.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>insque (), remque ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>On ancient systems, the arguments of these functions were of type <i>struct qelem *</i>, defined as:</p>

<pre>struct qelem {
    struct qelem *q_forw;
    struct qelem *q_back;
    char          q_data[1];
};
</pre><p>This is still what you will get if <b>_GNU_SOURCE</b> is defined before including <i>&lt;search.h&gt;</i>.</p>
<p>The location of the prototypes for these functions differs among several versions of UNIX. The above is the POSIX version. Some systems place them in <i>&lt;string.h&gt;</i>.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>BUGS</h2>
<p>In glibc 2.4 and earlier, it was not possible to specify <i>prev</i> as NULL. Consequently, to build a linear list, the caller had to build a list using an initial call that contained the first two elements of the list, with the forward and backward pointers in each element suitably initialized.</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of <b>insque</b>(). Here is an example run of the program:</p>

<pre>$ <b>./a.out -c a b c</b>
Traversing completed list:
    a
    b
    c
That was a circular list
</pre><h3>Program source</h3>

<pre>#include &lt;search.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
struct element {
    struct element *forward;
    struct element *backward;
    char *name;
};
static struct element *
new_element(void)
{
    struct element *e;
    e = malloc(sizeof(*e));
    if (e == NULL) {
        fprintf(stderr, &quot;malloc() failed\n&quot;);
        exit(EXIT_FAILURE);
    }
    return e;
}
int
main(int argc, char *argv[])
{
    struct element *first, *elem, *prev;
    int circular, opt, errfnd;
    /* The &quot;-c&quot; command-line option can be used to specify that the
       list is circular.  */
    errfnd = 0;
    circular = 0;
    while ((opt = getopt(argc, argv, &quot;c&quot;)) != -1) {
        switch (opt) {
        case 'c':
            circular = 1;
            break;
        default:
            errfnd = 1;
            break;
        }
    }
    if (errfnd || optind &gt;= argc) {
        fprintf(stderr,  &quot;Usage: %s [-c] string...\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    /* Create first element and place it in the linked list.  */
    elem = new_element();
    first = elem;
    elem-&gt;name = argv[optind];
    if (circular) {
        elem-&gt;forward = elem;
        elem-&gt;backward = elem;
        insque(elem, elem);
    } else {
        insque(elem, NULL);
    }
    /* Add remaining command-line arguments as list elements.  */
    while (++optind &lt; argc) {
        prev = elem;
        elem = new_element();
        elem-&gt;name = argv[optind];
        insque(elem, prev);
    }
    /* Traverse the list from the start, printing element names.  */
    printf(&quot;Traversing completed list:\n&quot;);
    elem = first;
    do {
        printf(&quot;    %s\n&quot;, elem-&gt;name);
        elem = elem-&gt;forward;
    } while (elem != NULL &amp;&amp; elem != first);
    if (elem == first)
        printf(&quot;That was a circular list\n&quot;);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-queue/">queue</a></b>(7)</p>
