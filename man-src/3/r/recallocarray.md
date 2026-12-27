---
title: "recallocarray(3)"
name: "recallocarray"
section: "3"
letter: "r"
url: "/docs/linux/man/3-recallocarray/"
description: "reallocarray, recallocarray, freezero – memory allocation and deallocation"
---

<p><code>reallocarray</code>, <code>recallocarray</code>, <code>freezero</code> – memory allocation and deallocation</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt; (See libbsd(7) for include usage.)
void *
reallocarray(void *ptr, size_t nmemb, size_t size);
void *
recallocarray(void *ptr, size_t oldnmemb, size_t nmemb, size_t size);
void
freezero(void *ptr, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>Designed for safe allocation of arrays, the <code>reallocarray</code>() function is similar to <code>realloc</code>() except it operates on <var>nmemb</var> members of size <var>size</var> and checks for integer overflow in the calculation <var>nmemb</var> * <var>size</var>.</p>
<p>Used for the allocation of memory holding sensitive data, the <code>recallocarray</code>() function guarantees that memory becoming unallocated is explicitly <i>discarded</i>, meaning cached free objects are cleared with <a href="/docs/linux/man/3-explicit_bzero/">explicit_bzero</a>(3).</p>
<p>The <code>recallocarray</code>() function is similar to <code>reallocarray</code>() except it ensures newly allocated memory is cleared similar to <code>calloc</code>(). If <var>ptr</var> is <code>NULL</code>, <var>oldnmemb</var> is ignored and the call is equivalent to <code>calloc</code>(). If <var>ptr</var> is not <code>NULL</code>, <var>oldnmemb</var> must be a value such that <var>oldnmemb</var> * <var>size</var> is the size of the earlier allocation that returned <var>ptr</var>, otherwise the behavior is undefined. The <code>freezero</code>() function is similar to the <code>free</code>() function except it ensures memory is explicitly discarded. If <var>ptr</var> is <code>NULL</code>, no action occurs. If <var>ptr</var> is not <code>NULL</code>, the <var>size</var> argument must be equal to or smaller than the size of the earlier allocation that returned <var>ptr</var>. <code>freezero</code>() guarantees the memory range starting at <var>ptr</var> with length <var>size</var> is discarded while deallocating the whole object originally allocated.</p> <h2>RETURN VALUES</h2>
<p>The <code>reallocarray</code>() and <code>recallocarray</code>() functions return a pointer to the allocated space if successful; otherwise, a null pointer is returned and <var>errno</var> is set to <code>ENOMEM</code>.</p>
<p>If multiplying <var>nmemb</var> and <var>size</var> results in integer overflow, <code>reallocarray</code>() and <code>recallocarray</code>() return <code>NULL</code> and set <var>errno</var> to <code>ENOMEM</code>.</p>
<p>If <var>ptr</var> is not <code>NULL</code> and multiplying <var>oldnmemb</var> and <var>size</var> results in integer overflow <code>recallocarray</code>() returns <code>NULL</code> and sets <var>errno</var> to <code>EINVAL</code>.</p> <h2>IDIOMS</h2>
<p>Consider <code>calloc</code>() or the extensions <code>reallocarray</code>() and <code>recallocarray</code>() when there is multiplication in the <var>size</var> argument of <code>malloc</code>() or <code>realloc</code>(). For example, avoid this common idiom as it may lead to integer overflow:</p> <pre>if ((p = malloc(num * size)) == NULL)
	err(1, NULL);</pre> <p>A drop-in replacement is <code>reallocarray</code>():</p> <pre>if ((p = reallocarray(NULL, num, size)) == NULL)
	err(1, NULL);</pre> <p>Alternatively, <code>calloc</code>() may be used at the cost of initialization overhead.</p>
<p>When using <code>realloc</code>(), be careful to avoid the following idiom:</p> <pre>size += 50;
if ((p = realloc(p, size)) == NULL)
	return (NULL);</pre> <p>Do not adjust the variable describing how much memory has been allocated until the allocation has been successful. This can cause aberrant program behavior if the incorrect size value is used. In most cases, the above sample will also result in a leak of memory. As stated earlier, a return value of <code>NULL</code> indicates that the old object still remains allocated. Better code looks like this:</p> <pre>newsize = size + 50;
if ((newp = realloc(p, newsize)) == NULL) {
	free(p);
	p = NULL;
	size = 0;
	return (NULL);
}
p = newp;
size = newsize;</pre> <p>As with <code>malloc</code>(), it is important to ensure the new size value will not overflow; i.e. avoid allocations like the following:</p> <pre>if ((newp = realloc(p, num * size)) == NULL) {
	...</pre> <p>Instead, use <code>reallocarray</code>():</p> <pre>if ((newp = reallocarray(p, num, size)) == NULL) {
	...</pre> <p>Calling <code>realloc</code>() with a <code>NULL</code> <var>ptr</var> is equivalent to calling <code>malloc</code>(). Instead of this idiom:</p> <pre>if (p == NULL)
	newp = malloc(newsize);
else
	newp = realloc(p, newsize);</pre> <p>Use the following:</p> <pre>newp = realloc(p, newsize);</pre> <p>The <code>recallocarray</code>() function should be used for resizing objects containing sensitive data like keys. To avoid leaking information, it guarantees memory is cleared before placing it on the internal free list. Deallocation of such an object should be done by calling <code>freezero</code>().</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-malloc/">malloc</a>(3), <a href="/docs/linux/man/3-calloc/">calloc</a>(3), <a href="/docs/linux/man/3-alloca/">alloca</a>(3)</p> <h2>HISTORY</h2>
<p>The <code>reallocarray</code>() function appeared in OpenBSD 5.6, DragonFly 5.5 and glibc 2.26.</p>
<p>The <code>recallocarray</code>() function appeared in OpenBSD 6.1 and DragonFly 5.5. The <code>freezero</code>() function appeared in OpenBSD 6.2 and DragonFly 5.5.</p>
