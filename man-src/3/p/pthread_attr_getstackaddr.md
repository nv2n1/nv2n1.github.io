---
title: "pthread_attr_getstackaddr(3)"
name: "pthread_attr_getstackaddr"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_attr_getstackaddr/"
description: "pthread_attr_setstackaddr, pthread_attr_getstackaddr – set/get stack address attribute in thread attributes object"
---

<p>pthread_attr_setstackaddr, pthread_attr_getstackaddr – set/get stack address attribute in thread attributes object</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
[[deprecated]]
int pthread_attr_setstackaddr(pthread_attr_t *attr, void *stackaddr);
[[deprecated]]
int pthread_attr_getstackaddr(const pthread_attr_t *restrict attr,
                              void **restrict stackaddr);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are obsolete: <b>do not use them.</b> Use <b><a href="/docs/linux/man/3-pthread_attr_setstack/">pthread_attr_setstack</a></b>(3) and <b><a href="/docs/linux/man/3-pthread_attr_getstack/">pthread_attr_getstack</a></b>(3) instead.</p>
<p>The <b>pthread_attr_setstackaddr</b>() function sets the stack address attribute of the thread attributes object referred to by <i>attr</i> to the value specified in <i>stackaddr</i>. This attribute specifies the location of the stack that should be used by a thread that is created using the thread attributes object <i>attr</i>.</p>
<p><i>stackaddr</i> should point to a buffer of at least <b>PTHREAD_STACK_MIN</b> bytes that was allocated by the caller. The pages of the allocated buffer should be both readable and writable.</p>
<p>The <b>pthread_attr_getstackaddr</b>() function returns the stack address attribute of the thread attributes object referred to by <i>attr</i> in the buffer pointed to by <i>stackaddr</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0; on error, they return a nonzero error number.</p> <h2>ERRORS</h2>
<p>No errors are defined (but applications should nevertheless handle a possible error return).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_attr_setstackaddr (), pthread_attr_getstackaddr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>glibc 2.1. Marked obsolete in POSIX.1-2001. Removed in POSIX.1-2008.</p> <h2>NOTES</h2>
<p><i>Do not use these functions!</i> They cannot be portably used, since they provide no way of specifying the direction of growth or the range of the stack. For example, on architectures with a stack that grows downward, <i>stackaddr</i> specifies the next address past the <i>highest</i> address of the allocated stack area. However, on architectures with a stack that grows upward, <i>stackaddr</i> specifies the <i>lowest</i> address in the allocated stack area. By contrast, the <i>stackaddr</i> used by <b><a href="/docs/linux/man/3-pthread_attr_setstack/">pthread_attr_setstack</a></b>(3) and <b><a href="/docs/linux/man/3-pthread_attr_getstack/">pthread_attr_getstack</a></b>(3), is always a pointer to the lowest address in the allocated stack area (and the <i>stacksize</i> argument specifies the range of the stack).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setstack/">pthread_attr_setstack</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setstacksize/">pthread_attr_setstacksize</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
