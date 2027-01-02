---
title: "dynarr_resize(3)"
name: "dynarr_resize"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dynarr_resize/"
description: "dynarr, dynarr_init, dynarr_resize, dynarr_free – simple dynamic arrays"
---

<p>dynarr, dynarr_init, dynarr_resize, dynarr_free – simple dynamic arrays</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
void dynarr_init(struct dynarr *da, size_t elsize);
int dynarr_resize(struct dynarr *da, size_t newsize);
void dynarr_free(struct dynarr *da);</code></pre><h2>DESCRIPTION</h2>
<p>These functions make it easier to use dynamic arrays, i.e., arrays that are allocated with <i><a href="/docs/linux/man/3-malloc/">malloc</a></i>(3) and resized with <i><a href="/docs/linux/man/3-realloc/">realloc</a></i>(3). Below is a typical code fragment for implementing a dynamic array that is resized as more input is read. <br/>
</p>

<pre>char *p, *line;
size_t alloc, len;
len = 0;
alloc = 1024;
if ((line = malloc(alloc)) == NULL) abort();
while (fgets(line + len, alloc-len, stdin) != NULL) {
	len = strlen(line);
	alloc += 1024;
	if ((p = realloc(alloc)) == NULL) abort();
	alloc = p;
}</pre><p>(The error handling is intentionally simplified.) Below is the above fragment with the <i>dynarr</i>(3). <br/>
</p>

<pre>struct dynarr da;
dynarr_init(&amp;da);
while (fgets((char *)da.data + da.used, da.alloc-da.len, stdin) != NULL) {
	da.used = strlen(da.data);
	if (dynarr_resize(&amp;da, da.alloc + 1024) == -1) abort();
}</pre><p>The code is a bit simpler, and all the memory allocation details and most of the error checking code is hidden away.</p>
<p>The dynamic array is represented by a <i>struct dynarr</i>: <br/>
</p>

<pre>struct dynarr {
    void *data;
    size_t alloc, used;
};</pre><p>The interface to the dynamic allocation has intentionally been made unopaque.</p>
<p><i>dynarr_init</i> initializes a struct dynarr to be an empty array, <i>dynarr_resize</i> sets its size to be <i>newsize</i>, and <i>dynarr_free</i> frees the array (it will become an empty array again).</p> <h2>RETURNS</h2>
<p><i>dynarr_resize</i> returns -1 if it failed, 0 if it succeeded. It does not change the array in any way if it failed.</p> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-malloc/">malloc</a>(3), <a href="/docs/linux/man/3-realloc/">realloc</a>(3), <a href="/docs/linux/man/3-strdup/">strdup</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
