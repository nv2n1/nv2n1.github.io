---

title: "alloca(3)"
name: "alloca"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alloca/"
description: "alloca – allocate memory that is automatically freed"
---

<p>alloca – allocate memory that is automatically freed</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;alloca.h&gt;
void *alloca(size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>alloca</b>() function allocates <i>size</i> bytes of space in the stack frame of the caller. This temporary space is automatically freed when the function that called <b>alloca</b>() returns to its caller.</p> <h2>RETURN VALUE</h2>
<p>The <b>alloca</b>() function returns a pointer to the beginning of the allocated space. If the allocation causes stack overflow, program behavior is undefined.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>alloca ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>PWB, 32V.</p> <h2>NOTES</h2>
<p>The <b>alloca</b>() function is machine- and compiler-dependent. Because it allocates from the stack, it's faster than <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) and <b><a href="/docs/linux/man/3-free/">free</a></b>(3). In certain cases, it can also simplify memory deallocation in applications that use <b><a href="/docs/linux/man/3-longjmp/">longjmp</a></b>(3) or <b><a href="/docs/linux/man/3-siglongjmp/">siglongjmp</a></b>(3). Otherwise, its use is discouraged.</p>
<p>Because the space allocated by <b>alloca</b>() is allocated within the stack frame, that space is automatically freed if the function return is jumped over by a call to <b><a href="/docs/linux/man/3-longjmp/">longjmp</a></b>(3) or <b><a href="/docs/linux/man/3-siglongjmp/">siglongjmp</a></b>(3).</p>
<p>The space allocated by <b>alloca</b>() is <i>not</i> automatically deallocated if the pointer that refers to it simply goes out of scope; it is automatically deallocated when the caller function returns.</p>
<p>Do not attempt to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) space allocated by <b>alloca</b>()!</p>
<p>By necessity, <b>alloca</b>() is a compiler built-in, also known as <b>__builtin_alloca</b>(). By default, modern compilers automatically translate all uses of <b>alloca</b>() into the built-in, but this is forbidden if standards conformance is requested (<i>-ansi</i>, <i>-std=c*</i>), in which case <i>&lt;alloca.h&gt;</i> is required, lest a symbol dependency be emitted.</p>
<p>The fact that <b>alloca</b>() is a built-in means it is impossible to take its address or to change its behavior by linking with a different library.</p>
<p>Variable length arrays (VLAs) are part of the C99 standard, optional since C11, and can be used for a similar purpose. However, they do not port to standard C++, and, being variables, live in their block scope and don't have an allocator-like interface, making them unfit for implementing functionality like <b><a href="/docs/linux/man/3-strdupa/">strdupa</a></b>(3).</p> <h2>BUGS</h2>
<p><b>alloca</b>() does not query the system for available stack memory, and does not fall back to using heap if stack storage is unavailable. It therefore cannot indicate an error if the allocation fails. If the allocation fails, the program is likely to receive a <b>SIGSEGV</b> signal.</p>
<p>On many systems <b>alloca</b>() cannot be used inside the list of arguments of a function call, because the stack space reserved by <b>alloca</b>() would appear on the stack in the middle of the space for the function arguments.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-brk/">brk</a></b>(2), <b><a href="/docs/linux/man/3-longjmp/">longjmp</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)</p>
