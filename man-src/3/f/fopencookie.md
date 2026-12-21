---

title: "fopencookie(3)"
name: "fopencookie"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fopencookie/"
description: "fopencookie – open a custom stream"
---

<p>fopencookie – open a custom stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#define _FILE_OFFSET_BITS 64
#include &lt;stdio.h&gt;
FILE *fopencookie(void *restrict cookie, const char *restrict mode,
                  cookie_io_functions_t io_funcs);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fopencookie</b>() function allows the programmer to create a custom implementation for a standard I/O stream. This implementation can store the stream's data at a location of its own choosing; for example, <b>fopencookie</b>() is used to implement <b><a href="/docs/linux/man/3-fmemopen/">fmemopen</a></b>(3), which provides a stream interface to data that is stored in a buffer in memory.</p>
<p>In order to create a custom stream the programmer must:</p>
<dl> 
<dt>•</dt> 
<dd>Implement four &quot;hook&quot; functions that are used internally by the standard I/O library when performing I/O on the stream.</dd> 
<dt>•</dt> 
<dd>Define a &quot;cookie&quot; data type, a structure that provides bookkeeping information (e.g., where to store data) used by the aforementioned hook functions. The standard I/O package knows nothing about the contents of this cookie (thus it is typed as <i>void *</i> when passed to <b>fopencookie</b>()), but automatically supplies the cookie as the first argument when calling the hook functions.</dd> 
<dt>•</dt> 
<dd>Call <b>fopencookie</b>() to open a new stream and associate the cookie and hook functions with that stream.</dd>
</dl>
<p>The <b>fopencookie</b>() function serves a purpose similar to <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3): it opens a new stream and returns a pointer to a <i>FILE</i> object that is used to operate on that stream.</p>
<p>The <i>cookie</i> argument is a pointer to the caller's cookie structure that is to be associated with the new stream. This pointer is supplied as the first argument when the standard I/O library invokes any of the hook functions described below.</p>
<p>The <i>mode</i> argument serves the same purpose as for <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3). The following modes are supported: <i>r</i>, <i>w</i>, <i>a</i>, <i>r+</i>, <i>w+</i>, and <i>a+</i>. See <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3) for details.</p>
<p>The <i>io_funcs</i> argument is a structure that contains four fields pointing to the programmer-defined hook functions that are used to implement this stream. The structure is defined as follows</p>

<pre>typedef struct {
    cookie_read_function_t  *read;
    cookie_write_function_t *write;
    cookie_seek_function_t  *seek;
    cookie_close_function_t *close;
} cookie_io_functions_t;
</pre><p>The four fields are as follows:</p>
<dl> 
<dt><i>cookie_read_function_t *read</i></dt> 
<dd>This function implements read operations for the stream. When called, it receives three arguments:</dd>
<dd><pre>ssize_t read(void *cookie, char *buf, size_t size);
    </pre> </dd> 
 
<dd>The <i>buf</i> and <i>size</i> arguments are, respectively, a buffer into which input data can be placed and the size of that buffer. As its function result, the <i>read</i> function should return the number of bytes copied into <i>buf</i>, 0 on end of file, or -1 on error. The <i>read</i> function should update the stream offset appropriately.</dd> 
 
<dd>If <i>*read</i> is a null pointer, then reads from the custom stream always return end of file.</dd></dl>
<dl> 
<dt><i>cookie_write_function_t *write</i></dt> 
<dd>This function implements write operations for the stream. When called, it receives three arguments:</dd>
<dd><pre>ssize_t write(void *cookie, const char *buf, size_t size);
    </pre> </dd> 
 
<dd>The <i>buf</i> and <i>size</i> arguments are, respectively, a buffer of data to be output to the stream and the size of that buffer. As its function result, the <i>write</i> function should return the number of bytes copied from <i>buf</i>, or 0 on error. (The function must not return a negative value.) The <i>write</i> function should update the stream offset appropriately.</dd> 
 
<dd>If <i>*write</i> is a null pointer, then output to the stream is discarded.</dd></dl>
<dl> 
<dt><i>cookie_seek_function_t *seek</i></dt> 
<dd>This function implements seek operations on the stream. When called, it receives three arguments:</dd>
<dd><pre>int seek(void *cookie, off_t *offset, int whence);
    </pre> </dd> 
 
<dd>The <i>*offset</i> argument specifies the new file offset depending on which of the following three values is supplied in <i>whence</i>:</dd></dl> <dl> 
<dt><b>SEEK_SET</b></dt> 
<dd>The stream offset should be set <i>*offset</i> bytes from the start of the stream.</dd> 
<dt><b>SEEK_CUR</b></dt> 
<dd><i>*offset</i> should be added to the current stream offset.</dd> 
<dt><b>SEEK_END</b></dt> 
<dd>The stream offset should be set to the size of the stream plus <i>*offset</i>.</dd>
<dd>Before returning, the <i>seek</i> function should update <i>*offset</i> to indicate the new stream offset.</dd> 
 
<dd>As its function result, the <i>seek</i> function should return 0 on success, and -1 on error.</dd> 
 
<dd>If <i>*seek</i> is a null pointer, then it is not possible to perform seek operations on the stream.</dd></dl>
<dl> 
<dt><i>cookie_close_function_t *close</i></dt> 
<dd>This function closes the stream. The hook function can do things such as freeing buffers allocated for the stream. When called, it receives one argument:</dd>
<dd><pre>int close(void *cookie);
    </pre> </dd> 
 
<dd>The <i>cookie</i> argument is the cookie that the programmer supplied when calling <b>fopencookie</b>().</dd> 
 
<dd>As its function result, the <i>close</i> function should return 0 on success, and <b>EOF</b> on error.</dd> 
 
<dd>If <i>*close</i> is NULL, then no special action is performed when the stream is closed.</dd></dl> <h2>RETURN VALUE</h2>
<p>On success <b>fopencookie</b>() returns a pointer to the new stream. On error, NULL is returned.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fopencookie ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>EXAMPLES</h2>
<p>The program below implements a custom stream whose functionality is similar (but not identical) to that available via <b><a href="/docs/linux/man/3-fmemopen/">fmemopen</a></b>(3). It implements a stream whose data is stored in a memory buffer. The program writes its command-line arguments to the stream, and then seeks through the stream reading two out of every five characters and writing them to standard output. The following shell session demonstrates the use of the program:</p>

<pre>$<b> ./a.out 'hello world'</b>
/he/
/ w/
/d/
Reached end of file
</pre><p>Note that a more general version of the program below could be improved to more robustly handle various error situations (e.g., opening a stream with a cookie that already has an open stream; closing a stream that has already been closed).</p> <h3>Program source</h3>

<pre>#define _GNU_SOURCE
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
#define INIT_BUF_SIZE 4
struct memfile_cookie {
    char   *buf;        /* Dynamically sized buffer for data */
    size_t  allocated;  /* Size of buf */
    size_t  endpos;     /* Number of characters in buf */
    off_t   offset;     /* Current file offset in buf */
};
static ssize_t
memfile_write(void *c, const char *buf, size_t size)
{
    char *new_buff;
    struct memfile_cookie *cookie = c;
    /* Buffer too small? Keep doubling size until big enough.  */
    while (size + cookie-&gt;offset &gt; cookie-&gt;allocated) {
        new_buff = realloc(cookie-&gt;buf, cookie-&gt;allocated * 2);
        if (new_buff == NULL)
            return -1;
        cookie-&gt;allocated *= 2;
        cookie-&gt;buf = new_buff;
    }
    memcpy(cookie-&gt;buf + cookie-&gt;offset, buf, size);
    cookie-&gt;offset += size;
    if (cookie-&gt;offset &gt; cookie-&gt;endpos)
        cookie-&gt;endpos = cookie-&gt;offset;
    return size;
}
static ssize_t
memfile_read(void *c, char *buf, size_t size)
{
    ssize_t xbytes;
    struct memfile_cookie *cookie = c;
    /* Fetch minimum of bytes requested and bytes available.  */
    xbytes = size;
    if (cookie-&gt;offset + size &gt; cookie-&gt;endpos)
        xbytes = cookie-&gt;endpos - cookie-&gt;offset;
    if (xbytes &lt; 0)     /* offset may be past endpos */
        xbytes = 0;
    memcpy(buf, cookie-&gt;buf + cookie-&gt;offset, xbytes);
    cookie-&gt;offset += xbytes;
    return xbytes;
}
static int
memfile_seek(void *c, off_t *offset, int whence)
{
    off_t new_offset;
    struct memfile_cookie *cookie = c;
    if (whence == SEEK_SET)
        new_offset = *offset;
    else if (whence == SEEK_END)
        new_offset = cookie-&gt;endpos + *offset;
    else if (whence == SEEK_CUR)
        new_offset = cookie-&gt;offset + *offset;
    else
        return -1;
    if (new_offset &lt; 0)
        return -1;
    cookie-&gt;offset = new_offset;
    *offset = new_offset;
    return 0;
}
static int
memfile_close(void *c)
{
    struct memfile_cookie *cookie = c;
    free(cookie-&gt;buf);
    cookie-&gt;allocated = 0;
    cookie-&gt;buf = NULL;
    return 0;
}
int
main(int argc, char *argv[])
{
    cookie_io_functions_t  memfile_func = {
        .read  = memfile_read,
        .write = memfile_write,
        .seek  = memfile_seek,
        .close = memfile_close
    };
    FILE *stream;
    struct memfile_cookie mycookie;
    size_t nread;
    char buf[1000];
    /* Set up the cookie before calling fopencookie().  */
    mycookie.buf = malloc(INIT_BUF_SIZE);
    if (mycookie.buf == NULL) {
        perror(&quot;malloc&quot;);
        exit(EXIT_FAILURE);
    }
    mycookie.allocated = INIT_BUF_SIZE;
    mycookie.offset = 0;
    mycookie.endpos = 0;
    stream = fopencookie(&amp;mycookie, &quot;w+&quot;, memfile_func);
    if (stream == NULL) {
        perror(&quot;fopencookie&quot;);
        exit(EXIT_FAILURE);
    }
    /* Write command-line arguments to our file.  */
    for (size_t j = 1; j &lt; argc; j++)
        if (fputs(argv[j], stream) == EOF) {
            perror(&quot;fputs&quot;);
            exit(EXIT_FAILURE);
        }
    /* Read two bytes out of every five, until EOF.  */
    for (long p = 0; ; p += 5) {
        if (fseek(stream, p, SEEK_SET) == -1) {
            perror(&quot;fseek&quot;);
            exit(EXIT_FAILURE);
        }
        nread = fread(buf, 1, 2, stream);
        if (nread == 0) {
            if (ferror(stream) != 0) {
                fprintf(stderr, &quot;fread failed\n&quot;);
                exit(EXIT_FAILURE);
            }
            printf(&quot;Reached end of file\n&quot;);
            break;
        }
        printf(&quot;/%.*s/\n&quot;, (int) nread, buf);
    }
    free(mycookie.buf);
    exit(EXIT_SUCCESS);
}
</pre> <h2>NOTES</h2>
<p><b>_FILE_OFFSET_BITS</b> should be defined to be 64 in code that uses non-null <i>seek</i> or that takes the address of <b>fopencookie</b>, if the code is intended to be portable to traditional 32-bit x86 and ARM platforms where <b>off_t</b>'s width defaults to 32 bits.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fclose/">fclose</a></b>(3), <b><a href="/docs/linux/man/3-fmemopen/">fmemopen</a></b>(3), <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3), <b><a href="/docs/linux/man/3-fseek/">fseek</a></b>(3)</p>
