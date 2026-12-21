---

title: "getdelim(3)"
name: "getdelim"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdelim/"
description: "getline, getdelim – delimited string input"
---

<p>getline, getdelim – delimited string input</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
ssize_t getline(char **restrict lineptr, size_t *restrict n,
                FILE *restrict stream);
ssize_t getdelim(char **restrict lineptr, size_t *restrict n,
                int delim, FILE *restrict stream);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getline(), getdelim():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>getline</b>() reads an entire line from <i>stream</i>, storing the address of the buffer containing the text into <i>*lineptr</i>. The buffer is null-terminated and includes the newline character, if one was found.</p>
<p>If <i>*lineptr</i> is set to NULL before the call, then <b>getline</b>() will allocate a buffer for storing the line. This buffer should be freed by the user program even if <b>getline</b>() failed.</p>
<p>Alternatively, before calling <b>getline</b>(), <i>*lineptr</i> can contain a pointer to a <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)-allocated buffer <i>*n</i> bytes in size. If the buffer is not large enough to hold the line, <b>getline</b>() resizes it with <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3), updating <i>*lineptr</i> and <i>*n</i> as necessary.</p>
<p>In either case, on a successful call, <i>*lineptr</i> and <i>*n</i> will be updated to reflect the buffer address and allocated size respectively.</p>
<p><b>getdelim</b>() works like <b>getline</b>(), except that a line delimiter other than newline can be specified as the <i>delimiter</i> argument. As with <b>getline</b>(), a delimiter character is not added if one was not present in the input before end of file was reached.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>getline</b>() and <b>getdelim</b>() return the number of characters read, including the delimiter character, but not including the terminating null byte ('\0'). This value can be used to handle embedded null bytes in the line read.</p>
<p>At end of file, both functions return -1 with the file stream end-of-file indicator set. On error, both functions return -1 with the file stream error indicator set, and <i>errno</i> is set to indicate the error.</p>
<p>If <i>*lineptr</i> was set to NULL before the call, then the buffer should be freed by the user program even on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Bad arguments (<i>n</i> or <i>lineptr</i> is NULL, or <i>stream</i> is not valid).</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Allocation or reallocation of the line buffer failed.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getline (), getdelim ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>GNU, POSIX.1-2008.</p> <h2>EXAMPLES</h2>
<pre>#define _GNU_SOURCE
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
    FILE *stream;
    char *line = NULL;
    size_t size = 0;
    ssize_t nread;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s &lt;file&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    stream = fopen(argv[1], &quot;r&quot;);
    if (stream == NULL) {
        perror(&quot;fopen&quot;);
        exit(EXIT_FAILURE);
    }
    while ((nread = getline(&amp;line, &amp;size, stream)) != -1) {
        printf(&quot;Retrieved line of length %zd:\n&quot;, nread);
        fwrite(line, nread, 1, stdout);
    }
    free(line);
    fclose(stream);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/3-fgets/">fgets</a></b>(3), <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3), <b><a href="/docs/linux/man/3-fread/">fread</a></b>(3), <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3)</p>
