---

title: "mcheck_check_all(3)"
name: "mcheck_check_all"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mcheck_check_all/"
description: "mcheck, mcheck_check_all, mcheck_pedantic, mprobe – heap consistency checking"
---

<p>mcheck, mcheck_check_all, mcheck_pedantic, mprobe – heap consistency checking</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mcheck.h&gt;
int mcheck(typeof(void (enum mcheck_status mstatus)) *f);
int mcheck_pedantic(
           typeof(void (enum mcheck_status mstatus)) *f);
void mcheck_check_all(void);
enum mcheck_status mprobe(void *ptr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mcheck</b>() function installs a set of debugging hooks for the <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) family of memory-allocation functions. These hooks cause certain consistency checks to be performed on the state of the heap. The checks can detect application errors such as freeing a block of memory more than once or corrupting the bookkeeping data structures that immediately precede a block of allocated memory.</p>
<p>To be effective, the <b>mcheck</b>() function must be called before the first call to <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) or a related function. In cases where this is difficult to ensure, linking the program with <i>-lmcheck</i> inserts an implicit call to <b>mcheck</b>() (with a NULL argument) before the first call to a memory-allocation function.</p>
<p>The <b>mcheck_pedantic</b>() function is similar to <b>mcheck</b>(), but performs checks on all allocated blocks whenever one of the memory-allocation functions is called. This can be very slow!</p>
<p>The <b>mcheck_check_all</b>() function causes an immediate check on all allocated blocks. This call is effective only if <b>mcheck</b>() is called beforehand.</p>
<p>If the system detects an inconsistency in the heap, the caller-supplied function pointed to by <i>f</i> is invoked with a single argument, <i>mstatus</i>, that indicates what type of inconsistency was detected. If <i>f</i> is NULL, a default function prints an error message on <i>stderr</i> and calls <b><a href="/docs/linux/man/3-abort/">abort</a></b>(3).</p>
<p>The <b>mprobe</b>() function performs a consistency check on the block of allocated memory pointed to by <i>ptr</i>. The <b>mcheck</b>() function should be called beforehand (otherwise <b>mprobe</b>() returns <b>MCHECK_DISABLED</b>).</p>
<p>The following list describes the values returned by <b>mprobe</b>() or passed as the <i>mstatus</i> argument when <i>f</i> is invoked:</p>
<dl> 
<dt><b>MCHECK_DISABLED</b> (<b>mprobe</b>() only)</dt> 
<dd><b>mcheck</b>() was not called before the first memory allocation function was called. Consistency checking is not possible.</dd> 
<dt><b>MCHECK_OK</b> (<b>mprobe</b>() only)</dt> 
<dd>No inconsistency detected.</dd> 
<dt><b>MCHECK_HEAD</b></dt> 
<dd>Memory preceding an allocated block was clobbered.</dd> 
<dt><b>MCHECK_TAIL</b></dt> 
<dd>Memory following an allocated block was clobbered.</dd> 
<dt><b>MCHECK_FREE</b></dt> 
<dd>A block of memory was freed twice.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>mcheck</b>() and <b>mcheck_pedantic</b>() return 0 on success, or -1 on error.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mcheck (), mcheck_pedantic (), mcheck_check_all (), mprobe ()</td> <td>Thread safety</td> <td>MT-Unsafe race:mcheck const:malloc_hooks</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>mcheck_pedantic</b>()</dt> 
 
<dt><b>mcheck_check_all</b>()</dt> 
<dd>glibc 2.2.</dd> 
<dt><b>mcheck</b>()</dt> 
 
<dt><b>mprobe</b>()</dt> 
<dd>glibc 2.0.</dd>
</dl> <h2>NOTES</h2>
<p>Linking a program with <i>-lmcheck</i> and using the <b>MALLOC_CHECK_</b> environment variable (described in <b><a href="/docs/linux/man/3-mallopt/">mallopt</a></b>(3)) cause the same kinds of errors to be detected. But, using <b>MALLOC_CHECK_</b> does not require the application to be relinked.</p> <h2>EXAMPLES</h2>
<p>The program below calls <b>mcheck</b>() with a NULL argument and then frees the same block of memory twice. The following shell session demonstrates what happens when running the program:</p>

<pre>$<b> ./a.out</b>
About to free
About to free a second time
block freed twice
Aborted (core dumped)
</pre><h3>Program source</h3>

<pre>#include &lt;mcheck.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(void)
{
    char *p;
    if (mcheck(NULL) != 0) {
        fprintf(stderr, &quot;mcheck() failed\n&quot;);
        exit(EXIT_FAILURE);
    }
    p = malloc(1000);
    fprintf(stderr, &quot;About to free\n&quot;);
    free(p);
    fprintf(stderr, &quot;\nAbout to free a second time\n&quot;);
    free(p);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-mallopt/">mallopt</a></b>(3), <b><a href="/docs/linux/man/3-mtrace/">mtrace</a></b>(3)</p>
