---

title: "vfscanf(3)"
name: "vfscanf"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vfscanf/"
description: "scanf, fscanf, vscanf, vfscanf – input FILE format conversion"
---

<p>scanf, fscanf, vscanf, vfscanf – input FILE format conversion</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int scanf(const char *restrict format, ...);
int fscanf(FILE *restrict stream,
           const char *restrict format, ...);
#include &lt;stdarg.h&gt;
int vscanf(const char *restrict format, va_list ap);
int vfscanf(FILE *restrict stream,
           const char *restrict format, va_list ap);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>vscanf(), vfscanf():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>scanf</b>() family of functions scans formatted input like <b><a href="/docs/linux/man/3-sscanf/">sscanf</a></b>(3), but read from a <i>FILE</i>. It is very difficult to use these functions correctly, and it is preferable to read entire lines with <b><a href="/docs/linux/man/3-fgets/">fgets</a></b>(3) or <b><a href="/docs/linux/man/3-getline/">getline</a></b>(3) and parse them later with <b><a href="/docs/linux/man/3-sscanf/">sscanf</a></b>(3) or more specialized functions such as <b><a href="/docs/linux/man/3-strtol/">strtol</a></b>(3).</p>
<p>The <b>scanf</b>() function reads input from the standard input stream <i>stdin</i> and <b>fscanf</b>() reads input from the stream pointer <i>stream</i>.</p>
<p>The <b>vfscanf</b>() function is analogous to <b><a href="/docs/linux/man/3-vfprintf/">vfprintf</a></b>(3) and reads input from the stream pointer <i>stream</i> using a variable argument list of pointers (see <b><a href="/docs/linux/man/3-stdarg/">stdarg</a></b>(3). The <b>vscanf</b>() function is analogous to <b><a href="/docs/linux/man/3-vprintf/">vprintf</a></b>(3) and reads from the standard input.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the number of input items successfully matched and assigned; this can be fewer than provided for, or even zero, in the event of an early matching failure.</p>
<p>The value <b>EOF</b> is returned if the end of input is reached before either the first successful conversion or a matching failure occurs. <b>EOF</b> is also returned if a read error occurs, in which case the error indicator for the stream (see <b><a href="/docs/linux/man/3-ferror/">ferror</a></b>(3)) is set, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The file descriptor underlying <i>stream</i> is marked nonblocking, and the read operation would block.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The file descriptor underlying <i>stream</i> is invalid, or not open for reading.</dd> 
<dt><b>EILSEQ</b></dt> 
<dd>Input byte sequence does not form a valid character.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The read operation was interrupted by a signal; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Not enough arguments; or <i>format</i> is NULL.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>scanf (), fscanf (), vscanf (), vfscanf ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p> <h2>CAVEATS</h2>
<p>These functions make it difficult to distinguish newlines from other white space. This is especially problematic with line-buffered input, like the standard input stream.</p>
<p>These functions can't report errors after the last non-suppressed conversion specification.</p> <h2>BUGS</h2>
<p>It is impossible to accurately know how many characters these functions have consumed from the input stream, since they only report the number of successful conversions. For example, if the input is &quot;123\n a&quot;, <i>scanf(&quot;%d %d&quot;, &amp;a, &amp;b)</i> will consume the digits, the newline, and the space, but not the letter a. This makes it difficult to recover from invalid input.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fgets/">fgets</a></b>(3), <b><a href="/docs/linux/man/3-getline/">getline</a></b>(3), <b><a href="/docs/linux/man/3-sscanf/">sscanf</a></b>(3)</p>
