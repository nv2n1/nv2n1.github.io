---

title: "splice(2)"
name: "splice"
section: "2"
letter: "s"
url: "/docs/linux/man/2-splice/"
description: "splice – splice data to/from a pipe"
---

<p>splice – splice data to/from a pipe</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#define _FILE_OFFSET_BITS 64
#include &lt;fcntl.h&gt;
ssize_t splice(int fd_in, off_t *_Nullable off_in,
               int fd_out, off_t *_Nullable off_out,
               size_t size, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>splice</b>() moves data between two file descriptors without copying between kernel address space and user address space. It transfers up to <i>size</i> bytes of data from the file descriptor <i>fd_in</i> to the file descriptor <i>fd_out</i>, where one of the file descriptors must refer to a pipe.</p>
<p>The following semantics apply for <i>fd_in</i> and <i>off_in</i>:</p>
<dl> 
<dt>•</dt> 
<dd>If <i>fd_in</i> refers to a pipe, then <i>off_in</i> must be NULL.</dd> 
<dt>•</dt> 
<dd>If <i>fd_in</i> does not refer to a pipe and <i>off_in</i> is NULL, then bytes are read from <i>fd_in</i> starting from the file offset, and the file offset is adjusted appropriately.</dd> 
<dt>•</dt> 
<dd>If <i>fd_in</i> does not refer to a pipe and <i>off_in</i> is not NULL, then <i>off_in</i> must point to a buffer which specifies the starting offset from which bytes will be read from <i>fd_in</i>; in this case, the file offset of <i>fd_in</i> is not changed, and the offset pointed to by <i>off_in</i> is adjusted appropriately instead.</dd>
</dl>
<p>Analogous statements apply for <i>fd_out</i> and <i>off_out</i>.</p>
<p>The <i>flags</i> argument is a bit mask that is composed by ORing together zero or more of the following values:</p>
<dl> 
<dt><b>SPLICE_F_MOVE</b></dt> 
<dd>Attempt to move pages instead of copying. This is only a hint to the kernel: pages may still be copied if the kernel cannot move the pages from the pipe, or if the pipe buffers don't refer to full pages. The initial implementation of this flag was buggy: therefore starting in Linux 2.6.21 it is a no-op (but is still permitted in a <b>splice</b>() call); in the future, a correct implementation may be restored.</dd> 
<dt><b>SPLICE_F_NONBLOCK</b></dt> 
<dd>Do not block on I/O. This makes the splice pipe operations nonblocking, but <b>splice</b>() may nevertheless block because the file descriptors that are spliced to/from may block (unless they have the <b>O_NONBLOCK</b> flag set).</dd> 
<dt><b>SPLICE_F_MORE</b></dt> 
<dd>More data will be coming in a subsequent splice. This is a helpful hint when the <i>fd_out</i> refers to a socket (see also the description of <b>MSG_MORE</b> in <b><a href="/docs/linux/man/2-send/">send</a></b>(2), and the description of <b>TCP_CORK</b> in <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7)).</dd> 
<dt><b>SPLICE_F_GIFT</b></dt> 
<dd>Unused for <b>splice</b>(); see <b><a href="/docs/linux/man/2-vmsplice/">vmsplice</a></b>(2).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>splice</b>() returns the number of bytes spliced to or from the pipe.</p>
<p>A return value of 0 means end of input. If <i>fd_in</i> refers to a pipe, then this means that there was no data to transfer, and it would not make sense to block because there are no writers connected to the write end of the pipe.</p>
<p>On error, <b>splice</b>() returns -1 and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd><b>SPLICE_F_NONBLOCK</b> was specified in <i>flags</i> or one of the file descriptors had been marked as nonblocking (<b>O_NONBLOCK</b>)<b>,</b> and the operation would block.</dd> 
<dt><b>EBADF</b></dt> 
<dd>One or both file descriptors are not valid, or do not have proper read-write mode.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The target filesystem doesn't support splicing.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The target file is opened in append mode.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Neither of the file descriptors refers to a pipe.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An offset was given for nonseekable device (e.g., a pipe).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>fd_in</i> and <i>fd_out</i> refer to the same pipe.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory.</dd> 
<dt><b>ESPIPE</b></dt> 
<dd>Either <i>off_in</i> or <i>off_out</i> was not NULL, but the corresponding file descriptor refers to a pipe.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.17, glibc 2.5.</p>
<p>In Linux 2.6.30 and earlier, exactly one of <i>fd_in</i> and <i>fd_out</i> was required to be a pipe. Since Linux 2.6.31, both arguments may refer to pipes.</p> <h2>NOTES</h2>
<p>The three system calls <b>splice</b>(), <b><a href="/docs/linux/man/2-vmsplice/">vmsplice</a></b>(2), and <b><a href="/docs/linux/man/2-tee/">tee</a></b>(2), provide user-space programs with full control over an arbitrary kernel buffer, implemented within the kernel using the same type of buffer that is used for a pipe. In overview, these system calls perform the following tasks:</p>
<dl> 
<dt><b>splice</b>()</dt> 
<dd>moves data from the buffer to an arbitrary file descriptor, or vice versa, or from one buffer to another.</dd> 
<dt><b><a href="/docs/linux/man/2-tee/">tee</a></b>(2)</dt> 
<dd>&quot;copies&quot; the data from one buffer to another.</dd> 
<dt><b><a href="/docs/linux/man/2-vmsplice/">vmsplice</a></b>(2)</dt> 
<dd>&quot;copies&quot; data from user space into the buffer.</dd>
</dl>
<p>Though we talk of copying, actual copies are generally avoided. The kernel does this by implementing a pipe buffer as a set of reference-counted pointers to pages of kernel memory. The kernel creates &quot;copies&quot; of pages in a buffer by creating new pointers (for the output buffer) referring to the pages, and increasing the reference counts for the pages: only pointers are copied, not the pages of the buffer.</p>
<p><b>_FILE_OFFSET_BITS</b> should be defined to be 64 in code that uses non-null <i>off_in</i> or <i>off_out</i> or that takes the address of <b>splice</b>, if the code is intended to be portable to traditional 32-bit x86 and ARM platforms where <b>off_t</b>'s width defaults to 32 bits.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-tee/">tee</a></b>(2) for another example.</p>

<pre>#define _GNU_SOURCE
#define _FILE_OFFSET_BITS 64
#include &lt;err.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
int
main(void)
{
        int         fd;
        int         pfd[2];
        off_t       off;
        [[gnu::nonstring]]
	const char  s[12] = &quot;Hello, world&quot;;
        fd = open(&quot;out&quot;, O_WRONLY | O_CREAT | O_EXCL, 0666);
        if (fd == -1)
                err(EXIT_FAILURE, &quot;open&quot;);
        if (pipe(pfd) == -1)
                err(EXIT_FAILURE, &quot;pipe&quot;);
        if (write(pfd[1], s, sizeof(s)) != sizeof(s))
                err(EXIT_FAILURE, &quot;write&quot;);
        if (close(pfd[1]) == -1)
                err(EXIT_FAILURE, &quot;close&quot;);
        off = 10;
        if (splice(pfd[0], NULL, fd, &amp;off, sizeof(s), 0) != sizeof(s))
                err(EXIT_FAILURE, &quot;splice&quot;);
        if (close(pfd[0]) == -1)
                err(EXIT_FAILURE, &quot;close&quot;);
        printf(&quot;New offset is %jd\n&quot;, (intmax_t) off);
        if (close(fd) == -1)
                err(EXIT_FAILURE, &quot;close&quot;);
        exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-copy_file_range/">copy_file_range</a></b>(2), <b><a href="/docs/linux/man/2-sendfile/">sendfile</a></b>(2), <b><a href="/docs/linux/man/2-tee/">tee</a></b>(2), <b><a href="/docs/linux/man/2-vmsplice/">vmsplice</a></b>(2), <b><a href="/docs/linux/man/7-pipe/">pipe</a></b>(7)</p>
