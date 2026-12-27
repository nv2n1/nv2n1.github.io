---
title: "stringlist(3)"
name: "stringlist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stringlist/"
description: "stringlist, sl_init, sl_add, sl_free, sl_find, sl_delete – stringlist manipulation functions"
---

<p><code>stringlist</code>, <code>sl_init</code>, <code>sl_add</code>, <code>sl_free</code>, <code>sl_find</code>, <code>sl_delete</code> – stringlist manipulation functions</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stringlist.h&gt; (See libbsd(7) for include usage.)
StringList *
sl_init(void);
int
sl_add(StringList *sl, char *item);
void
sl_free(StringList *sl, int freeall);
char *
sl_find(StringList *sl, const char *item);
int
sl_delete(StringList *sl, const char *item, int freeit);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>stringlist</code> functions manipulate stringlists, which are lists of strings that extend automatically if necessary.</p>
<p>The <var>StringList</var> structure has the following definition:</p> <pre>typedef struct _stringlist {
	char	**sl_str;
	size_t	  sl_max;
	size_t	  sl_cur;
} StringList;</pre> <p>where:</p> <dl> 
<dt><var>sl_str</var></dt> 
<dd>is a pointer to the base of the array containing the list,</dd> 
<dt><var>sl_max</var></dt> 
<dd>is the size of <var>sl_str</var>, and</dd> 
<dt><var>sl_cur</var></dt> 
<dd>is the offset in <var>sl_str</var> of the current element.</dd>
</dl> <p>The following stringlist manipulation functions are available:</p> <dl> 
<dt><code>sl_init</code>()</dt> 
<dd>Create a stringlist. Returns a pointer to a <var>StringList</var>, or <code>NULL</code> in case of failure.</dd> 
<dt><code>sl_free</code>()</dt> 
<dd>Releases memory occupied by <var>sl</var> and the <var>sl-&gt;sl_str</var> array. If <var>freeall</var> is non-zero, then each of the items within <var>sl-&gt;sl_str</var> is released as well.</dd> 
<dt><code>sl_add</code>()</dt> 
<dd>Add <var>item</var> to <var>sl-&gt;sl_str</var> at <var>sl-&gt;sl_cur</var>, extending the size of <var>sl-&gt;sl_str</var>. Returns zero upon success, -1 upon failure.</dd> 
<dt><code>sl_find</code>()</dt> 
<dd>Find <var>item</var> in <var>sl</var>, returning <code>NULL</code> if it's not found.</dd> 
<dt><code>sl_delete</code>()</dt> 
<dd>Remove <var>item</var> from the list. If <var>freeit</var> is non-zero, the string is freed. Returns <code>0</code> if the name is found and <code>-1</code> if the name is not found.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-free/">free</a>(3), <a href="/docs/linux/man/3-malloc/">malloc</a>(3)</p> <h2>HISTORY</h2>
<p>The <code>stringlist</code> functions appeared in FreeBSD 2.2.6 and NetBSD 1.3.</p>
