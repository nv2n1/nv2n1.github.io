---

title: "fopen(3)"
name: "fopen"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fopen/"
description: "fopen, fdopen, freopen – stream open functions"
---

<p>fopen, fdopen, freopen – stream open functions</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
FILE *fopen(const char *restrict path, const char *restrict mode);
FILE *fdopen(int fd, const char *mode);
FILE *freopen(const char *restrict path, const char *restrict mode,
              FILE *restrict stream);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>fdopen():</p><pre><code>    _POSIX_C_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fopen</b>() function opens the file whose name is the string pointed to by <i>path</i> and associates a stream with it.</p>
<p>The argument <i>mode</i> points to a string beginning with one of the following sequences (possibly followed by additional characters, as described below):</p>
<dl> 
<dt><b>r</b></dt> 
<dd>Open text file for reading. The stream is positioned at the beginning of the file.</dd> 
<dt><b>r+</b></dt> 
<dd>Open for reading and writing. The stream is positioned at the beginning of the file.</dd> 
<dt><b>w</b></dt> 
<dd>Truncate file to zero length or create text file for writing. The stream is positioned at the beginning of the file.</dd> 
<dt><b>w+</b></dt> 
<dd>Open for reading and writing. The file is created if it does not exist, otherwise it is truncated. The stream is positioned at the beginning of the file.</dd> 
<dt><b>a</b></dt> 
<dd>Open for appending (writing at end of file). The file is created if it does not exist. The stream is positioned at the end of the file.</dd> 
<dt><b>a+</b></dt> 
<dd>Open for reading and appending (writing at end of file). The file is created if it does not exist. Output is always appended to the end of the file. POSIX is silent on what the initial read position is when using this mode. For glibc, the initial file position for reading is at the beginning of the file, but for Android/BSD/MacOS, the initial file position for reading is at the end of the file.</dd>
</dl>
<p>The <i>mode</i> string can also include the letter 'b' either as a last character or as a character between the characters in any of the two-character strings described above. This is strictly for compatibility with ISO C and has no effect; the 'b' is ignored on all POSIX conforming systems, including Linux. (Other systems may treat text files and binary files differently, and adding the 'b' may be a good idea if you do I/O to a binary file and expect that your program may be ported to non-UNIX environments.)</p>
<p>See NOTES below for details of glibc extensions for <i>mode</i>.</p>
<p>Any created file will have the mode <b>S_IRUSR</b> | <b>S_IWUSR</b> | <b>S_IRGRP</b> | <b>S_IWGRP</b> | <b>S_IROTH</b> | <b>S_IWOTH</b> (0666), as modified by the process's umask value (see <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2)).</p>
<p>Reads and writes may be intermixed on read/write streams in any order. Note that ANSI C requires that a file positioning function intervene between output and input, unless an input operation encounters end-of-file. (If this condition is not met, then a read is allowed to return the result of writes other than the most recent.) Therefore it is good practice (and indeed sometimes necessary under Linux) to put an <b><a href="/docs/linux/man/3-fseek/">fseek</a></b>(3) or <b><a href="/docs/linux/man/3-fsetpos/">fsetpos</a></b>(3) operation between write and read operations on such a stream. This operation may be an apparent no-op (as in <i>fseek(..., 0L, SEEK_CUR)</i> called for its synchronizing side effect).</p>
<p>Opening a file in append mode (<b>a</b> as the first character of <i>mode</i>) causes all subsequent write operations to this stream to occur at end-of-file, as if preceded by the call:</p>

<pre>fseek(stream, 0, SEEK_END);
</pre><p>The file descriptor associated with the stream is opened as if by a call to <b><a href="/docs/linux/man/2-open/">open</a></b>(2) with the following flags:</p> <table border="1" style="border-style: solid;"> <tr> <td><b>fopen() mode</b></td> <td><b>open() flags</b></td> </tr> <tr> <td style="text-align: center;"><i>r</i></td> <td>O_RDONLY</td> </tr> <tr> <td style="text-align: center;"><i>w</i></td> <td>O_WRONLY | O_CREAT | O_TRUNC</td> </tr> <tr> <td style="text-align: center;"><i>a</i></td> <td>O_WRONLY | O_CREAT | O_APPEND</td> </tr> <tr> <td style="text-align: center;"><i>r+</i></td> <td>O_RDWR</td> </tr> <tr> <td style="text-align: center;"><i>w+</i></td> <td>O_RDWR | O_CREAT | O_TRUNC</td> </tr> <tr> <td style="text-align: center;"><i>a+</i></td> <td>O_RDWR | O_CREAT | O_APPEND</td> </tr>
</table> <h3>fdopen()</h3>
<p>The <b>fdopen</b>() function associates a stream with the existing file descriptor, <i>fd</i>. The <i>mode</i> of the stream (one of the values &quot;r&quot;, &quot;r+&quot;, &quot;w&quot;, &quot;w+&quot;, &quot;a&quot;, &quot;a+&quot;) must be compatible with the mode of the file descriptor. The file position indicator of the new stream is set to that belonging to <i>fd</i>, and the error and end-of-file indicators are cleared. Modes &quot;w&quot; or &quot;w+&quot; do not cause truncation of the file. The file descriptor is not dup'ed, and will be closed when the stream created by <b>fdopen</b>() is closed. The result of applying <b>fdopen</b>() to a shared memory object is undefined.</p> <h3>freopen()</h3>
<p>The <b>freopen</b>() function opens the file whose name is the string pointed to by <i>path</i> and associates the stream pointed to by <i>stream</i> with it. The original stream (if it exists) is closed. The <i>mode</i> argument is used just as in the <b>fopen</b>() function.</p>
<p>If <i>path</i> is a null pointer, <b>freopen</b>() changes the mode of the stream to that specified in <i>mode</i>; that is, <b>freopen</b>() reopens the pathname that is associated with the stream. The specification for this behavior was added in the C99 standard, which says:</p>

<p>In this case, the file descriptor associated with the stream need not be closed if the call to <b>freopen</b>() succeeds. It is implementation-defined which changes of mode are permitted (if any), and under what circumstances.</p>
<p>The primary use of the <b>freopen</b>() function is to change the file associated with a standard text stream (<i>stderr</i>, <i>stdin</i>, or <i>stdout</i>).</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion <b>fopen</b>(), <b>fdopen</b>(), and <b>freopen</b>() return a <i>FILE</i> pointer. Otherwise, NULL is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>mode</i> provided to <b>fopen</b>(), <b>fdopen</b>(), or <b>freopen</b>() was invalid.</dd>
</dl>
<p>The <b>fopen</b>(), <b>fdopen</b>(), and <b>freopen</b>() functions may also fail and set <i>errno</i> for any of the errors specified for the routine <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3).</p>
<p>The <b>fopen</b>() function may also fail and set <i>errno</i> for any of the errors specified for the routine <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</p>
<p>The <b>fdopen</b>() function may also fail and set <i>errno</i> for any of the errors specified for the routine <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).</p>
<p>The <b>freopen</b>() function may also fail and set <i>errno</i> for any of the errors specified for the routines <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/3-fclose/">fclose</a></b>(3), and <b><a href="/docs/linux/man/3-fflush/">fflush</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fopen (), fdopen (), freopen ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>fopen</b>()</dt> 
<dd></dd> 
<dt><b>freopen</b>()</dt> 
<dd>C11, POSIX.1-2008.</dd> 
<dt><b>fdopen</b>()</dt> 
<dd>POSIX.1-2008.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>fopen</b>()</dt> 
<dd></dd> 
<dt><b>freopen</b>()</dt> 
<dd>POSIX.1-2001, C89.</dd> 
<dt><b>fdopen</b>()</dt> 
<dd>POSIX.1-2001.</dd>
</dl> <h2>NOTES</h2> <h3>glibc notes</h3>
<p>The GNU C library allows the following extensions for the string specified in <i>mode</i>:</p>
<dl> 
<dt><b>c</b> (since glibc 2.3.3)</dt> 
<dd>Do not make the open operation, or subsequent read and write operations, thread cancelation points. This flag is ignored for <b>fdopen</b>().</dd> 
<dt><b>e</b> (since glibc 2.7)</dt> 
<dd>Open the file with the <b>O_CLOEXEC</b> flag. See <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for more information. This flag is ignored for <b>fdopen</b>().</dd> 
<dt><b>m</b> (since glibc 2.3)</dt> 
<dd>Attempt to access the file using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), rather than I/O system calls (<b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2)). Currently, use of <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) is attempted only for a file opened for reading.</dd> 
<dt><b>x</b></dt> 
<dd>Open the file exclusively (like the <b>O_EXCL</b> flag of <b><a href="/docs/linux/man/2-open/">open</a></b>(2)). If the file already exists, <b>fopen</b>() fails, and sets <i>errno</i> to <b>EEXIST</b>. This flag is ignored for <b>fdopen</b>().</dd>
</dl>
<p>In addition to the above characters, <b>fopen</b>() and <b>freopen</b>() support the following syntax in <i>mode</i>:</p>
<p><b> ,ccs=</b><i>string</i></p>
<p>The given <i>string</i> is taken as the name of a coded character set and the stream is marked as wide-oriented. Thereafter, internal conversion functions convert I/O to and from the character set <i>string</i>. If the <b>,ccs=</b><i>string</i> syntax is not specified, then the wide-orientation of the stream is determined by the first file operation. If that operation is a wide-character operation, the stream is marked wide-oriented, and functions to convert to the coded character set are loaded.</p> <h2>BUGS</h2>
<p>When parsing for individual flag characters in <i>mode</i> (i.e., the characters preceding the &quot;ccs&quot; specification), the glibc implementation of <b>fopen</b>() and <b>freopen</b>() limits the number of characters examined in <i>mode</i> to 7 (or, before glibc 2.14, to 6, which was not enough to include possible specifications such as &quot;rb+cmxe&quot;). The current implementation of <b>fdopen</b>() parses at most 5 characters in <i>mode</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/3-fclose/">fclose</a></b>(3), <b><a href="/docs/linux/man/3-fileno/">fileno</a></b>(3), <b><a href="/docs/linux/man/3-fmemopen/">fmemopen</a></b>(3), <b><a href="/docs/linux/man/3-fopencookie/">fopencookie</a></b>(3), <b>open_memstream</b>(3)</p>
