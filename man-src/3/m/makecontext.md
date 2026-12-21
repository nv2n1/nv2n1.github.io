---

title: "makecontext(3)"
name: "makecontext"
section: "3"
letter: "m"
url: "/docs/linux/man/3-makecontext/"
description: "makecontext, swapcontext – manipulate user context"
---

<p>makecontext, swapcontext – manipulate user context</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ucontext.h&gt;
void makecontext(ucontext_t *ucp, typeof(void (int arg0, ...)) *func,
                 int argc, ...);
int swapcontext(ucontext_t *restrict oucp,
                 const ucontext_t *restrict ucp);</code></pre><h2>DESCRIPTION</h2>
<p>In a System V-like environment, one has the type <i>ucontext_t</i> (defined in <i>&lt;ucontext.h&gt;</i> and described in <b><a href="/docs/linux/man/3-getcontext/">getcontext</a></b>(3)) and the four functions <b><a href="/docs/linux/man/3-getcontext/">getcontext</a></b>(3), <b><a href="/docs/linux/man/3-setcontext/">setcontext</a></b>(3), <b>makecontext</b>(), and <b>swapcontext</b>() that allow user-level context switching between multiple threads of control within a process.</p>
<p>The <b>makecontext</b>() function modifies the context pointed to by <i>ucp</i> (which was obtained from a call to <b><a href="/docs/linux/man/3-getcontext/">getcontext</a></b>(3)). Before invoking <b>makecontext</b>(), the caller must allocate a new stack for this context and assign its address to <i>ucp-&gt;uc_stack</i>, and define a successor context and assign its address to <i>ucp-&gt;uc_link</i>.</p>
<p>When this context is later activated (using <b><a href="/docs/linux/man/3-setcontext/">setcontext</a></b>(3) or <b>swapcontext</b>()) the function <i>func</i> is called, and passed the series of integer (<i>int</i>) arguments that follow <i>argc</i>; the caller must specify the number of these arguments in <i>argc</i>. When this function returns, the successor context is activated. If the successor context pointer is NULL, the thread exits.</p>
<p>The <b>swapcontext</b>() function saves the current context in the structure pointed to by <i>oucp</i>, and then activates the context pointed to by <i>ucp</i>.</p> <h2>RETURN VALUE</h2>
<p>When successful, <b>swapcontext</b>() does not return. (But we may return later, in case <i>oucp</i> is activated, in which case it looks like <b>swapcontext</b>() returns 0.) On error, <b>swapcontext</b>() returns -1 and sets <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient stack space left.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>makecontext ()</td> <td>Thread safety</td> <td>MT-Safe race:ucp</td> </tr> <tr> <td>swapcontext ()</td> <td>Thread safety</td> <td>MT-Safe race:oucp race:ucp</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>glibc 2.1. SUSv2, POSIX.1-2001. Removed in POSIX.1-2008, citing portability issues, and recommending that applications be rewritten to use POSIX threads instead.</p> <h2>NOTES</h2>
<p>The interpretation of <i>ucp-&gt;uc_stack</i> is just as in <b><a href="/docs/linux/man/2-sigaltstack/">sigaltstack</a></b>(2), namely, this struct contains the start and length of a memory area to be used as the stack, regardless of the direction of growth of the stack. Thus, it is not necessary for the user program to worry about this direction.</p>
<p>On architectures where <i>int</i> and pointer types are the same size (e.g., x86-32, where both types are 32 bits), you may be able to get away with passing pointers as arguments to <b>makecontext</b>() following <i>argc</i>. However, doing this is not guaranteed to be portable, is undefined according to the standards, and won't work on architectures where pointers are larger than <i>int</i>s. Nevertheless, starting with glibc 2.8, glibc makes some changes to <b>makecontext</b>(), to permit this on some 64-bit architectures (e.g., x86-64).</p> <h2>EXAMPLES</h2>
<p>The example program below demonstrates the use of <b><a href="/docs/linux/man/3-getcontext/">getcontext</a></b>(3), <b>makecontext</b>(), and <b>swapcontext</b>(). Running the program produces the following output:</p>

<pre>$<b> ./a.out</b>
main: swapcontext(&amp;uctx_main, &amp;uctx_func2)
func2: started
func2: swapcontext(&amp;uctx_func2, &amp;uctx_func1)
func1: started
func1: swapcontext(&amp;uctx_func1, &amp;uctx_func2)
func2: returning
func1: returning
main: exiting
</pre><h3>Program source</h3>

<pre>#include &lt;err.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;ucontext.h&gt;
static ucontext_t uctx_main, uctx_func1, uctx_func2;
static void
func1(void)
{
    printf(&quot;%s: started\n&quot;, __func__);
    printf(&quot;%s: swapcontext(&amp;uctx_func1, &amp;uctx_func2)\n&quot;, __func__);
    if (swapcontext(&amp;uctx_func1, &amp;uctx_func2) == -1)
        err(EXIT_FAILURE, &quot;swapcontext&quot;);
    printf(&quot;%s: returning\n&quot;, __func__);
}
static void
func2(void)
{
    printf(&quot;%s: started\n&quot;, __func__);
    printf(&quot;%s: swapcontext(&amp;uctx_func2, &amp;uctx_func1)\n&quot;, __func__);
    if (swapcontext(&amp;uctx_func2, &amp;uctx_func1) == -1)
        err(EXIT_FAILURE, &quot;swapcontext&quot;);
    printf(&quot;%s: returning\n&quot;, __func__);
}
int
main(int argc, char *argv[])
{
    char func1_stack[16384];
    char func2_stack[16384];
    if (getcontext(&amp;uctx_func1) == -1)
        err(EXIT_FAILURE, &quot;getcontext&quot;);
    uctx_func1.uc_stack.ss_sp = func1_stack;
    uctx_func1.uc_stack.ss_size = sizeof(func1_stack);
    uctx_func1.uc_link = &amp;uctx_main;
    makecontext(&amp;uctx_func1, func1, 0);
    if (getcontext(&amp;uctx_func2) == -1)
        err(EXIT_FAILURE, &quot;getcontext&quot;);
    uctx_func2.uc_stack.ss_sp = func2_stack;
    uctx_func2.uc_stack.ss_size = sizeof(func2_stack);
    /* Successor context is f1(), unless argc &gt; 1 */
    uctx_func2.uc_link = (argc &gt; 1) ? NULL : &amp;uctx_func1;
    makecontext(&amp;uctx_func2, func2, 0);
    printf(&quot;%s: swapcontext(&amp;uctx_main, &amp;uctx_func2)\n&quot;, __func__);
    if (swapcontext(&amp;uctx_main, &amp;uctx_func2) == -1)
        err(EXIT_FAILURE, &quot;swapcontext&quot;);
    printf(&quot;%s: exiting\n&quot;, __func__);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-sigaltstack/">sigaltstack</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/3-getcontext/">getcontext</a></b>(3), <b><a href="/docs/linux/man/3-sigsetjmp/">sigsetjmp</a></b>(3)</p>
