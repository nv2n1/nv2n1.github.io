---

title: "tree(3)"
name: "tree"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree/"
description: "SPLAY_PROTOTYPE, SPLAY_GENERATE, SPLAY_ENTRY, SPLAY_HEAD, SPLAY_INITIALIZER, SPLAY_ROOT, SPLAY_EMPTY, SPLAY_NEXT, SPLAY_MIN, SPLAY_MAX, SPLAY_FIND, SPLAY_LEFT, SPLAY_RIGHT, SPLAY_FOREACH, SPLAY_INIT, SPLAY_INSERT, SPLAY_REMOVE, RB_PROTOTYPE, RB_PROTOTYPE_STATIC, RB_GENERATE, RB_GENERATE_STATIC, RB_ENTRY, RB_HEAD, RB_INITIALIZER, RB_ROOT, RB_EMPTY, RB_NEXT, RB_PREV, RB_MIN, RB_MAX, RB_FIND, RB_NFIND, RB_LEFT, RB_RIGHT, RB_PARENT, RB_FOREACH, RB_FOREACH_SAFE, RB_FOREACH_REVERSE, RB_FOREACH_REVERSE_SAFE, RB_INIT, RB_INSERT, RB_REMOVE – implementations of splay and red-black trees"
---

<p><code>SPLAY_PROTOTYPE</code>, <code>SPLAY_GENERATE</code>, <code>SPLAY_ENTRY</code>, <code>SPLAY_HEAD</code>, <code>SPLAY_INITIALIZER</code>, <code>SPLAY_ROOT</code>, <code>SPLAY_EMPTY</code>, <code>SPLAY_NEXT</code>, <code>SPLAY_MIN</code>, <code>SPLAY_MAX</code>, <code>SPLAY_FIND</code>, <code>SPLAY_LEFT</code>, <code>SPLAY_RIGHT</code>, <code>SPLAY_FOREACH</code>, <code>SPLAY_INIT</code>, <code>SPLAY_INSERT</code>, <code>SPLAY_REMOVE</code>, <code>RB_PROTOTYPE</code>, <code>RB_PROTOTYPE_STATIC</code>, <code>RB_GENERATE</code>, <code>RB_GENERATE_STATIC</code>, <code>RB_ENTRY</code>, <code>RB_HEAD</code>, <code>RB_INITIALIZER</code>, <code>RB_ROOT</code>, <code>RB_EMPTY</code>, <code>RB_NEXT</code>, <code>RB_PREV</code>, <code>RB_MIN</code>, <code>RB_MAX</code>, <code>RB_FIND</code>, <code>RB_NFIND</code>, <code>RB_LEFT</code>, <code>RB_RIGHT</code>, <code>RB_PARENT</code>, <code>RB_FOREACH</code>, <code>RB_FOREACH_SAFE</code>, <code>RB_FOREACH_REVERSE</code>, <code>RB_FOREACH_REVERSE_SAFE</code>, <code>RB_INIT</code>, <code>RB_INSERT</code>, <code>RB_REMOVE</code> – implementations of splay and red-black trees</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;sys/tree.h&gt; (See libbsd(7)
    for include usage.)
  
  SPLAY_PROTOTYPE(NAME,
    TYPE,
    FIELD,
    CMP);
SPLAY_GENERATE(NAME,
    TYPE,
    FIELD,
    CMP);
SPLAY_ENTRY(TYPE);
SPLAY_HEAD(HEADNAME,
    TYPE);
struct TYPE *
  
  SPLAY_INITIALIZER(SPLAY_HEAD
    *head);
SPLAY_ROOT(SPLAY_HEAD
    *head);
int
  
  SPLAY_EMPTY(SPLAY_HEAD
    *head);
struct TYPE *
  
  SPLAY_NEXT(NAME,
    SPLAY_HEAD *head,
    struct TYPE *elm);
struct TYPE *
  
  SPLAY_MIN(NAME,
    SPLAY_HEAD *head);
struct TYPE *
  
  SPLAY_MAX(NAME,
    SPLAY_HEAD *head);
struct TYPE *
  
  SPLAY_FIND(NAME,
    SPLAY_HEAD *head,
    struct TYPE *elm);
struct TYPE *
  
  SPLAY_LEFT(struct
    TYPE *elm, SPLAY_ENTRY
    NAME);
struct TYPE *
  
  SPLAY_RIGHT(struct
    TYPE *elm, SPLAY_ENTRY
    NAME);
SPLAY_FOREACH(VARNAME,
    NAME,
    SPLAY_HEAD *head);
void
  
  SPLAY_INIT(SPLAY_HEAD
    *head);
struct TYPE *
  
  SPLAY_INSERT(NAME,
    SPLAY_HEAD *head,
    struct TYPE *elm);
struct TYPE *
  
  SPLAY_REMOVE(NAME,
    SPLAY_HEAD *head,
    struct TYPE *elm);
  
  RB_PROTOTYPE(NAME,
    TYPE,
    FIELD,
    CMP);
RB_PROTOTYPE_STATIC(NAME,
    TYPE,
    FIELD,
    CMP);
RB_GENERATE(NAME,
    TYPE,
    FIELD,
    CMP);
RB_GENERATE_STATIC(NAME,
    TYPE,
    FIELD,
    CMP);
RB_ENTRY(TYPE);
RB_HEAD(HEADNAME,
    TYPE);
RB_INITIALIZER(RB_HEAD
    *head);
struct TYPE *
  
  RB_ROOT(RB_HEAD
    *head);
int
  
  RB_EMPTY(RB_HEAD
    *head);
struct TYPE *
  
  RB_NEXT(NAME,
    RB_HEAD *head,
    struct TYPE *elm);
struct TYPE *
  
  RB_PREV(NAME,
    RB_HEAD *head,
    struct TYPE *elm);
struct TYPE *
  
  RB_MIN(NAME,
    RB_HEAD *head);
struct TYPE *
  
  RB_MAX(NAME,
    RB_HEAD *head);
struct TYPE *
  
  RB_FIND(NAME,
    RB_HEAD *head,
    struct TYPE *elm);
struct TYPE *
  
  RB_NFIND(NAME,
    RB_HEAD *head,
    struct TYPE *elm);
struct TYPE *
  
  RB_LEFT(struct
    TYPE *elm, RB_ENTRY
    NAME);
struct TYPE *
  
  RB_RIGHT(struct
    TYPE *elm, RB_ENTRY
    NAME);
struct TYPE *
  
  RB_PARENT(struct
    TYPE *elm, RB_ENTRY
    NAME);
RB_FOREACH(VARNAME,
    NAME,
    RB_HEAD *head);
RB_FOREACH_SAFE(VARNAME,
    NAME,
    RB_HEAD *head,
    TEMP_VARNAME);
RB_FOREACH_REVERSE(VARNAME,
    NAME,
    RB_HEAD *head);
RB_FOREACH_REVERSE_SAFE(VARNAME,
    NAME,
    RB_HEAD *head,
    TEMP_VARNAME);
void
  
  RB_INIT(RB_HEAD
    *head);
struct TYPE *
  
  RB_INSERT(NAME,
    RB_HEAD *head,
    struct TYPE *elm);
struct TYPE *
  
  RB_REMOVE(NAME,
    RB_HEAD *head,
    struct TYPE *elm);</code></pre><h2>DESCRIPTION</h2>
<p>These macros define data structures for different types of trees: splay trees and red-black trees.</p>
<p>In the macro definitions, <var>TYPE</var> is the name tag of a user defined structure that must contain a field named <var>FIELD</var>, of type <code>SPLAY_ENTRY</code> or <code>RB_ENTRY</code>. The argument <var>HEADNAME</var> is the name tag of a user defined structure that must be declared using the macros <code>SPLAY_HEAD</code>() or <code>RB_HEAD</code>(). The argument <var>NAME</var> has to be a unique name prefix for every tree that is defined.</p>
<p>The function prototypes are declared with <code>SPLAY_PROTOTYPE</code>, <code>RB_PROTOTYPE</code>, or <code>RB_PROTOTYPE_STATIC</code>. The function bodies are generated with <code>SPLAY_GENERATE</code>, <code>RB_GENERATE</code>, or <code>RB_GENERATE_STATIC</code>. See the examples below for further explanation of how these macros are used.</p> <h2>SPLAY TREES</h2>
<p>A splay tree is a self-organizing data structure. Every operation on the tree causes a splay to happen. The splay moves the requested node to the root of the tree and partly rebalances it.</p>
<p>This has the benefit that request locality causes faster lookups as the requested nodes move to the top of the tree. On the other hand, every lookup causes memory writes.</p>
<p>The Balance Theorem bounds the total access time for m operations and n inserts on an initially empty tree as O((m + n)lg n). The amortized cost for a sequence of m accesses to a splay tree is O(lg n).</p>
<p>A splay tree is headed by a structure defined by the <code>SPLAY_HEAD</code>() macro. A <var>SPLAY_HEAD</var> structure is declared as follows:</p> <pre>SPLAY_HEAD(HEADNAME, TYPE) head;</pre> <p>where <var>HEADNAME</var> is the name of the structure to be defined, and struct <var>TYPE</var> is the type of the elements to be inserted into the tree.</p>
<p>The <code>SPLAY_ENTRY</code>() macro declares a structure that allows elements to be connected in the tree.</p>
<p>In order to use the functions that manipulate the tree structure, their prototypes need to be declared with the <code>SPLAY_PROTOTYPE</code>() macro, where <var>NAME</var> is a unique identifier for this particular tree. The <var>TYPE</var> argument is the type of the structure that is being managed by the tree. The <var>FIELD</var> argument is the name of the element defined by <code>SPLAY_ENTRY</code>().</p>
<p>The function bodies are generated with the <code>SPLAY_GENERATE</code>() macro. It takes the same arguments as the <code>SPLAY_PROTOTYPE</code>() macro, but should be used only once.</p>
<p>Finally, the <var>CMP</var> argument is the name of a function used to compare trees' nodes with each other. The function takes two arguments of type <var>struct TYPE *</var>. If the first argument is smaller than the second, the function returns a value smaller than zero. If they are equal, the function returns zero. Otherwise, it should return a value greater than zero. The compare function defines the order of the tree elements.</p>
<p>The <code>SPLAY_INIT</code>() macro initializes the tree referenced by <var>head</var>.</p>
<p>The splay tree can also be initialized statically by using the <code>SPLAY_INITIALIZER</code>() macro like this:</p> <pre>SPLAY_HEAD(HEADNAME, TYPE) head = SPLAY_INITIALIZER(&amp;head);</pre> <p>The <code>SPLAY_INSERT</code>() macro inserts the new element <var>elm</var> into the tree. Upon success, <var>NULL</var> is returned. If a matching element already exists in the tree, the insertion is aborted, and a pointer to the existing element is returned.</p>
<p>The <code>SPLAY_REMOVE</code>() macro removes the element <var>elm</var> from the tree pointed by <var>head</var>. Upon success, a pointer to the removed element is returned. <var>NULL</var> is returned if <var>elm</var> is not present in the tree.</p>
<p>The <code>SPLAY_FIND</code>() macro can be used to find a particular element in the tree.</p> <pre>struct TYPE find, *res;
find.key = 30;
res = SPLAY_FIND(NAME, &amp;head, &amp;find);</pre> <p>The <code>SPLAY_ROOT</code>(), <code>SPLAY_MIN</code>(), <code>SPLAY_MAX</code>(), and <code>SPLAY_NEXT</code>() macros can be used to traverse the tree:</p> <pre>for (np = SPLAY_MIN(NAME, &amp;head); np != NULL; np = SPLAY_NEXT(NAME, &amp;head, np))</pre> <p>Or, for simplicity, one can use the <code>SPLAY_FOREACH</code>() macro:</p> <pre>SPLAY_FOREACH(np, NAME, &amp;head)</pre> <p>The <code>SPLAY_EMPTY</code>() macro should be used to check whether a splay tree is empty.</p> <h2>RED-BLACK TREES</h2>
<p>A red-black tree is a binary search tree with the node color as an extra attribute. It fulfills a set of conditions:</p>

<ol> <li>every search path from the root to a leaf consists of the same number of black nodes,</li> <li>each red node (except for the root) has a black parent,</li> <li>each leaf node is black.</li>
</ol>
<p>Every operation on a red-black tree is bounded as O(lg n). The maximum height of a red-black tree is 2lg (n+1).</p>
<p>A red-black tree is headed by a structure defined by the <code>RB_HEAD</code>() macro. A <var>RB_HEAD</var> structure is declared as follows:</p> <pre>RB_HEAD(HEADNAME, TYPE) head;</pre> <p>where <var>HEADNAME</var> is the name of the structure to be defined, and struct <var>TYPE</var> is the type of the elements to be inserted into the tree.</p>
<p>The <code>RB_ENTRY</code>() macro declares a structure that allows elements to be connected in the tree.</p>
<p>In order to use the functions that manipulate the tree structure, their prototypes need to be declared with the <code>RB_PROTOTYPE</code>() or <code>RB_PROTOTYPE_STATIC</code>() macros, where <var>NAME</var> is a unique identifier for this particular tree. The <var>TYPE</var> argument is the type of the structure that is being managed by the tree. The <var>FIELD</var> argument is the name of the element defined by <code>RB_ENTRY</code>().</p>
<p>The function bodies are generated with the <code>RB_GENERATE</code>() or <code>RB_GENERATE_STATIC</code>() macros. These macros take the same arguments as the <code>RB_PROTOTYPE</code>() and <code>RB_PROTOTYPE_STATIC</code>() macros, but should be used only once.</p>
<p>Finally, the <var>CMP</var> argument is the name of a function used to compare trees' nodes with each other. The function takes two arguments of type <var>struct TYPE *</var>. If the first argument is smaller than the second, the function returns a value smaller than zero. If they are equal, the function returns zero. Otherwise, it should return a value greater than zero. The compare function defines the order of the tree elements.</p>
<p>The <code>RB_INIT</code>() macro initializes the tree referenced by <var>head</var>.</p>
<p>The red-black tree can also be initialized statically by using the <code>RB_INITIALIZER</code>() macro like this:</p> <pre>RB_HEAD(HEADNAME, TYPE) head = RB_INITIALIZER(&amp;head);</pre> <p>The <code>RB_INSERT</code>() macro inserts the new element <var>elm</var> into the tree. Upon success, <var>NULL</var> is returned. If a matching element already exists in the tree, the insertion is aborted, and a pointer to the existing element is returned.</p>
<p>The <code>RB_REMOVE</code>() macro removes the element <var>elm</var> from the tree pointed by <var>head</var>. <code>RB_REMOVE</code>() returns <var>elm</var>.</p>
<p>The <code>RB_FIND</code>() and <code>RB_NFIND</code>() macros can be used to find a particular element in the tree. <code>RB_FIND</code>() finds the node with the same key as <var>elm</var>. <code>RB_NFIND</code>() finds the first node greater than or equal to the search key.</p> <pre>struct TYPE find, *res;
find.key = 30;
res = RB_FIND(NAME, &amp;head, &amp;find);</pre> <p>The <code>RB_ROOT</code>(), <code>RB_MIN</code>(), <code>RB_MAX</code>(), <code>RB_NEXT</code>(), and <code>RB_PREV</code>() macros can be used to traverse the tree:</p> <pre>for (np = RB_MIN(NAME, &amp;head); np != NULL; np = RB_NEXT(NAME, &amp;head, np))</pre> <p>Or, for simplicity, one can use the <code>RB_FOREACH</code>() or <code>RB_FOREACH_REVERSE</code>() macros:</p> <pre>RB_FOREACH(np, NAME, &amp;head)</pre> <p>The macros <code>RB_FOREACH_SAFE</code>() and <code>RB_FOREACH_REVERSE_SAFE</code>() traverse the tree referenced by head in a forward or reverse direction respectively, assigning each element in turn to np. However, unlike their unsafe counterparts, they permit both the removal of np as well as freeing it from within the loop safely without interfering with the traversal.</p>
<p>The <code>RB_EMPTY</code>() macro should be used to check whether a red-black tree is empty.</p> <h2>EXAMPLES</h2>
<p>The following example demonstrates how to declare a red-black tree holding integers. Values are inserted into it and the contents of the tree are printed in order. Lastly, the internal structure of the tree is printed.</p> <pre>#include &lt;sys/tree.h&gt;
#include &lt;err.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;

struct node {
	RB_ENTRY(node) entry;
	int i;
};

int	intcmp(struct node *, struct node *);
void	print_tree(struct node *);

int
intcmp(struct node *e1, struct node *e2)
{
	return (e1-&gt;i &lt; e2-&gt;i ? -1 : e1-&gt;i &gt; e2-&gt;i);
}

RB_HEAD(inttree, node) head = RB_INITIALIZER(&amp;head);
RB_PROTOTYPE(inttree, node, entry, intcmp)
RB_GENERATE(inttree, node, entry, intcmp)

int testdata[] = {
	20, 16, 17, 13, 3, 6, 1, 8, 2, 4, 10, 19, 5, 9, 12, 15, 18,
	7, 11, 14
};

void
print_tree(struct node *n)
{
	struct node *left, *right;

	if (n == NULL) {
		printf(&quot;nil&quot;);
		return;
	}
	left = RB_LEFT(n, entry);
	right = RB_RIGHT(n, entry);
	if (left == NULL &amp;&amp; right == NULL)
		printf(&quot;%d&quot;, n-&gt;i);
	else {
		printf(&quot;%d(&quot;, n-&gt;i);
		print_tree(left);
		printf(&quot;,&quot;);
		print_tree(right);
		printf(&quot;)&quot;);
	}
}

int
main(void)
{
	int i;
	struct node *n;

	for (i = 0; i &lt; sizeof(testdata) / sizeof(testdata[0]); i++) {
		if ((n = malloc(sizeof(struct node))) == NULL)
			err(1, NULL);
		n-&gt;i = testdata[i];
		RB_INSERT(inttree, &amp;head, n);
	}

	RB_FOREACH(n, inttree, &amp;head) {
		printf(&quot;%d\n&quot;, n-&gt;i);
	}
	print_tree(RB_ROOT(&amp;head));
	printf(&quot;\n&quot;);
	return (0);
}</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-queue/">queue</a>(3bsd)</p> <h2>HISTORY</h2>
<p>The tree macros first appeared in FreeBSD 4.6.</p> <h2>NOTES</h2>
<p>Trying to free a tree in the following way is a common error:</p> <pre>SPLAY_FOREACH(var, NAME, &amp;head) {
	SPLAY_REMOVE(NAME, &amp;head, var);
	free(var);
}
free(head);</pre> <p>Since <var>var</var> is free'd, the <code>FOREACH</code>() macro refers to a pointer that may have been reallocated already. Proper code needs a second variable.</p> <pre>for (var = SPLAY_MIN(NAME, &amp;head); var != NULL; var = nxt) {
	nxt = SPLAY_NEXT(NAME, &amp;head, var);
	SPLAY_REMOVE(NAME, &amp;head, var);
	free(var);
}</pre> <h2>AUTHORS</h2>
<p>The author of the tree macros is Niels Provos.</p>
