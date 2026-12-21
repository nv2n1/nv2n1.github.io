---
title: "fwrite(3)"
name: "fwrite"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fwrite/"
description: "fread, fwrite – binary stream input/output"
---

<p>fread, fwrite – binary stream input/output</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
size_t fread(size_t size, size_t n;
             void ptr[restrict size * n],
             size_t size, size_t n,
             FILE *restrict stream);
size_t fwrite(size_t size, size_t n;
             const void ptr[restrict size * n],
             size_t size, size_t n,
             FILE *restrict stream);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>fread</b>() reads <i>n</i> items of data, each <i>size</i> bytes long, from the stream pointed to by <i>stream</i>, storing them at the location given by <i>ptr</i>.</p>
<p>The function <b>fwrite</b>() writes <i>n</i> items of data, each <i>size</i> bytes long, to the stream pointed to by <i>stream</i>, obtaining them from the location given by <i>ptr</i>.</p>
<p>For nonlocking counterparts, see <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>fread</b>() and <b>fwrite</b>() return the number of items read or written. This number equals the number of bytes transferred only when <i>size</i> is 1. If an error occurs, or the end of the file is reached, the return value is a short item count (or zero).</p>
<p>The file position indicator for the stream is advanced by the number of bytes successfully read or written.</p>
<p><b>fread</b>() does not distinguish between end-of-file and error, and callers must use <b><a href="/docs/linux/man/3-feof/">feof</a></b>(3) and <b><a href="/docs/linux/man/3-ferror/">ferror</a></b>(3) to determine which occurred.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fread (), fwrite ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89.</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of <b>fread</b>() by parsing /bin/sh ELF executable in binary mode and printing its magic and class:</p>

<pre>$<b> ./a.out</b>;
ELF magic: 0x7f454c46
Class: 0x02
</pre><h3>Program source</h3>

<pre>#include &lt;stdcountof.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(void)
{
    FILE           *fp;
    size_t         ret;
    unsigned char  buffer[4];
    fp = fopen(&quot;/bin/sh&quot;, &quot;rb&quot;);
    if (!fp) {
        perror(&quot;fopen&quot;);
        return EXIT_FAILURE;
    }
    ret = fread(buffer, sizeof(*buffer), countof(buffer), fp);
    if (ret != countof(buffer)) {
        fprintf(stderr, &quot;fread() failed: %zu\n&quot;, ret);
        exit(EXIT_FAILURE);
    }
    printf(&quot;ELF magic: %#04x%02x%02x%02x\n&quot;, buffer[0], buffer[1],
           buffer[2], buffer[3]);
    ret = fread(buffer, 1, 1, fp);
    if (ret != 1) {
        fprintf(stderr, &quot;fread() failed: %zu\n&quot;, ret);
        exit(EXIT_FAILURE);
    }
    printf(&quot;Class: %#04x\n&quot;, buffer[0]);
    fclose(fp);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/3-feof/">feof</a></b>(3), <b><a href="/docs/linux/man/3-ferror/">ferror</a></b>(3), <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3)</p>
