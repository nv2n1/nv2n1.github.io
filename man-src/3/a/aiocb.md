---

title: "aiocb(3)"
name: "aiocb"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aiocb/"
description: "aiocb – asynchronous I/O control block"
---

<p>aiocb – asynchronous I/O control block</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;aio.h&gt;
struct aiocb {
    int             aio_fildes;     /* File descriptor */
    off_t           aio_offset;     /* File offset */
    volatile void  *aio_buf;        /* Location of buffer */
    size_t          aio_nbytes;     /* Length of transfer */
    int             aio_reqprio;    /* Request priority offset */
    struct sigevent aio_sigevent;   /* Signal number and value */
    int             aio_lio_opcode; /* Operation to be performed */
};</code></pre><h2>DESCRIPTION</h2>
<p>For further information about this structure, see <b><a href="/docs/linux/man/7-aio/">aio</a></b>(7).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-1996.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-aio_cancel/">aio_cancel</a></b>(3), <b><a href="/docs/linux/man/3-aio_error/">aio_error</a></b>(3), <b><a href="/docs/linux/man/3-aio_fsync/">aio_fsync</a></b>(3), <b><a href="/docs/linux/man/3-aio_read/">aio_read</a></b>(3), <b><a href="/docs/linux/man/3-aio_return/">aio_return</a></b>(3), <b><a href="/docs/linux/man/3-aio_suspend/">aio_suspend</a></b>(3), <b><a href="/docs/linux/man/3-aio_write/">aio_write</a></b>(3), <b><a href="/docs/linux/man/3-lio_listio/">lio_listio</a></b>(3)</p>
