---

title: "backtrace_symbols_fd(3)"
name: "backtrace_symbols_fd"
section: "3"
letter: "b"
url: "/docs/linux/man/3-backtrace_symbols_fd/"
description: "backtrace, backtrace_symbols, backtrace_symbols_fd – support for application self-debugging"
---

<p>backtrace, backtrace_symbols, backtrace_symbols_fd – support for application self-debugging</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;execinfo.h&gt;
int backtrace(int size;
              void *buffer[size], int size);
char **backtrace_symbols(int size;
              void *const buffer[size], int size);
void backtrace_symbols_fd(int size;
              void *const buffer[size], int size, int fd);</code></pre><h2>DESCRIPTION</h2>
<p><b>backtrace</b>() returns a backtrace for the calling program, in the array pointed to by <i>buffer</i>. A backtrace is the series of currently active function calls for the program. Each item in the array pointed to by <i>buffer</i> is of type <i>void *</i>, and is the return address from the corresponding stack frame. The <i>size</i> argument specifies the maximum number of addresses that can be stored in <i>buffer</i>. If the backtrace is larger than <i>size</i>, then the addresses corresponding to the <i>size</i> most recent function calls are returned; to obtain the complete backtrace, make sure that <i>buffer</i> and <i>size</i> are large enough.</p>
<p>Given the set of addresses returned by <b>backtrace</b>() in <i>buffer</i>, <b>backtrace_symbols</b>() translates the addresses into an array of strings that describe the addresses symbolically. The <i>size</i> argument specifies the number of addresses in <i>buffer</i>. The symbolic representation of each address consists of the function name (if this can be determined), a hexadecimal offset into the function, and the actual return address (in hexadecimal). The address of the array of string pointers is returned as the function result of <b>backtrace_symbols</b>(). This array is <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)ed by <b>backtrace_symbols</b>(), and must be freed by the caller. (The strings pointed to by the array of pointers need not and should not be freed.)</p>
<p><b>backtrace_symbols_fd</b>() takes the same <i>buffer</i> and <i>size</i> arguments as <b>backtrace_symbols</b>(), but instead of returning an array of strings to the caller, it writes the strings, one per line, to the file descriptor <i>fd</i>. <b>backtrace_symbols_fd</b>() does not call <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), and so can be employed in situations where the latter function might fail, but see NOTES.</p> <h2>RETURN VALUE</h2>
<p><b>backtrace</b>() returns the number of addresses returned in <i>buffer</i>, which is not greater than <i>size</i>. If the return value is less than <i>size</i>, then the full backtrace was stored; if it is equal to <i>size</i>, then it may have been truncated, in which case, the addresses of the oldest stack frames are not returned.</p>
<p>On success, <b>backtrace_symbols</b>() returns a pointer to the array <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)ed by the call; on error, NULL is returned.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>backtrace (), backtrace_symbols (), backtrace_symbols_fd ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.1.</p> <h2>NOTES</h2>
<p>These functions make some assumptions about how a function's return address is stored on the stack. Note the following:</p>
<dl> 
<dt>•</dt> 
<dd>Omission of the frame pointers (as implied by any of <b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1)'s nonzero optimization levels) may cause these assumptions to be violated.</dd> 
<dt>•</dt> 
<dd>Inlined functions do not have stack frames.</dd> 
<dt>•</dt> 
<dd>Tail-call optimization causes one stack frame to replace another.</dd> 
<dt>•</dt> 
<dd><b>backtrace</b>() and <b>backtrace_symbols_fd</b>() don't call <b>malloc</b>() explicitly, but they are part of <i>libgcc</i>, which gets loaded dynamically when first used. Dynamic loading usually triggers a call to <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3). If you need certain calls to these two functions to not allocate memory (in signal handlers, for example), you need to make sure <i>libgcc</i> is loaded beforehand.</dd>
</dl>
<p>The symbol names may be unavailable without the use of special linker options. For systems using the GNU linker, it is necessary to use the <i>-rdynamic</i> linker option. Note that names of &quot;static&quot; functions are not exposed, and won't be available in the backtrace.</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of <b>backtrace</b>() and <b>backtrace_symbols</b>(). The following shell session shows what we might see when running the program:</p>

<pre>$<b> cc -rdynamic prog.c -o prog</b>
$<b> ./prog 3</b>
backtrace() returned 8 addresses
./prog(myfunc3+0x5c) [0x80487f0]
./prog [0x8048871]
./prog(myfunc+0x21) [0x8048894]
./prog(myfunc+0x1a) [0x804888d]
./prog(myfunc+0x1a) [0x804888d]
./prog(main+0x65) [0x80488fb]
/lib/libc.so.6(__libc_start_main+0xdc) [0xb7e38f9c]
./prog [0x8048711]
</pre><h3>Program source</h3>

<pre>#include &lt;execinfo.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
#define BT_BUF_SIZE 100
void
myfunc3(void)
{
    int nptrs;
    void *buffer[BT_BUF_SIZE];
    char **strings;
    nptrs = backtrace(buffer, BT_BUF_SIZE);
    printf(&quot;backtrace() returned %d addresses\n&quot;, nptrs);
    /* The call backtrace_symbols_fd(buffer, nptrs, STDOUT_FILENO)
       would produce similar output to the following: */
    strings = backtrace_symbols(buffer, nptrs);
    if (strings == NULL) {
        perror(&quot;backtrace_symbols&quot;);
        exit(EXIT_FAILURE);
    }
    for (size_t j = 0; j &lt; nptrs; j++)
        printf(&quot;%s\n&quot;, strings[j]);
    free(strings);
}
static void   /* &quot;static&quot; means don't export the symbol.  */
myfunc2(void)
{
    myfunc3();
}
void
myfunc(int ncalls)
{
    if (ncalls &gt; 1)
        myfunc(ncalls - 1);
    else
        myfunc2();
}
int
main(int argc, char *argv[])
{
    if (argc != 2) {
        fprintf(stderr, &quot;%s num-calls\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    myfunc(atoi(argv[1]));
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-addr2line/">addr2line</a></b>(1), <b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1), <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1), <b><a href="/docs/linux/man/1-ld/">ld</a></b>(1), <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)</p>
