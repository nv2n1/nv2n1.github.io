---
title: "__malloc_initialize_hook(3)"
name: "__malloc_initialize_hook"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__malloc_initialize_hook/"
description: "__malloc_hook, __malloc_initialize_hook, __memalign_hook, __free_hook, __realloc_hook, __after_morecore_hook – malloc debugging variables (DEPRECATED)"
---

<p>__malloc_hook, __malloc_initialize_hook, __memalign_hook, __free_hook, __realloc_hook, __after_morecore_hook – malloc debugging variables (DEPRECATED)</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;malloc.h&gt;
typeof(void *(size_t size, const void *caller))
    *volatile  __malloc_hook;
typeof(void *(void *p, size_t size, const void *caller))
    *volatile  __realloc_hook;
typeof(void *(size_t align, size_t size, const void *caller))
    *volatile  __memalign_hook;
typeof(void *(void *p, const void *caller))
    *volatile  __free_hook;
typeof(void (void))            *__malloc_initialize_hook;
typeof(void (void)) *volatile   __after_mrecore_hook;</code></pre><h2>DESCRIPTION</h2>
<p>The GNU C library lets you modify the behavior of <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3), and <b><a href="/docs/linux/man/3-free/">free</a></b>(3) by specifying appropriate hook functions. You can use these hooks to help you debug programs that use dynamic memory allocation, for example.</p>
<p>The variable <b>__malloc_initialize_hook</b> points at a function that is called once when the malloc implementation is initialized. This is a weak variable, so it can be overridden in the application with a definition like the following:</p>

<pre>typeof(void (void))  *__malloc_initialize_hook = my_init_hook;
</pre><p>Now the function <i>my_init_hook</i>() can do the initialization of all hooks.</p>
<p>The four functions pointed to by <b>__malloc_hook</b>, <b>__realloc_hook</b>, <b>__memalign_hook</b>, <b>__free_hook</b> have a prototype like the functions <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3), <b><a href="/docs/linux/man/3-memalign/">memalign</a></b>(3), <b><a href="/docs/linux/man/3-free/">free</a></b>(3), respectively, except that they have a final argument <i>caller</i> that gives the address of the caller of <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), etc.</p>
<p>The variable <b>__after_morecore_hook</b> points at a function that is called each time after <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2) was asked for more memory.</p> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>NOTES</h2>
<p>The use of these hook functions is not safe in multithreaded programs, and they are now deprecated. From glibc 2.24 onwards, the <b>__malloc_initialize_hook</b> variable has been removed from the API, and from glibc 2.34 onwards, all the hook variables have been removed from the API. Programmers should instead preempt calls to the relevant functions by defining and exporting <b>malloc</b>(), <b>free</b>(), <b>realloc</b>(), and <b>calloc</b>().</p> <h2>EXAMPLES</h2>
<p>Here is a short example of how to use these variables.</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;malloc.h&gt;
/* Prototypes for our hooks */
static void my_init_hook(void);
static void *my_malloc_hook(size_t, const void *);
/* Variables to save original hooks */
static typeof(void *(size_t, const void *))  *old_malloc_hook;
/* Override initializing hook from the C library */
typeof(void (void))  *__malloc_initialize_hook = my_init_hook;
static void
my_init_hook(void)
{
    old_malloc_hook = __malloc_hook;
    __malloc_hook = my_malloc_hook;
}
static void *
my_malloc_hook(size_t size, const void *caller)
{
    void *result;
    /* Restore all old hooks */
    __malloc_hook = old_malloc_hook;
    /* Call recursively */
    result = malloc(size);
    /* Save underlying hooks */
    old_malloc_hook = __malloc_hook;
    /* printf() might call malloc(), so protect it too */
    printf(&quot;malloc(%zu) called from %p returns %p\n&quot;,
            size, caller, result);
    /* Restore our own hooks */
    __malloc_hook = my_malloc_hook;
    return result;
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mallinfo/">mallinfo</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-mcheck/">mcheck</a></b>(3), <b><a href="/docs/linux/man/3-mtrace/">mtrace</a></b>(3)</p>
