---

title: "copy_file_range(2)"
name: "copy_file_range"
section: "2"
letter: "c"
url: "/docs/linux/man/2-copy_file_range/"
description: "copy_file_range – Copy a range of data from one file to another"
---

<p>copy_file_range – Copy a range of data from one file to another</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE
#define _FILE_OFFSET_BITS 64
#include &lt;unistd.h&gt;
ssize_t copy_file_range(int fd_in, off_t *_Nullable off_in,
                        int fd_out, off_t *_Nullable off_out,
                        size_t size, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>copy_file_range</b>() system call performs an in-kernel copy between two file descriptors without the additional cost of transferring data from the kernel to user space and then back into the kernel. It copies up to <i>size</i> bytes of data from the source file descriptor <i>fd_in</i> to the target file descriptor <i>fd_out</i>, overwriting any data that exists within the requested range of the target file.</p>
<p>The following semantics apply for <i>off_in</i>, and similar statements apply to <i>off_out</i>:</p>
<dl> 
<dt>•</dt> 
<dd>If <i>off_in</i> is NULL, then bytes are read from <i>fd_in</i> starting from the file offset, and the file offset is adjusted by the number of bytes copied.</dd> 
<dt>•</dt> 
<dd>If <i>off_in</i> is not NULL, then <i>off_in</i> must point to a buffer that specifies the starting offset where bytes from <i>fd_in</i> will be read. The file offset of <i>fd_in</i> is not changed, but <i>off_in</i> is adjusted appropriately.</dd>
</dl>
<p><i>fd_in</i> and <i>fd_out</i> can refer to the same file. If they refer to the same file, then the source and target ranges are not allowed to overlap.</p>
<p>The <i>flags</i> argument is provided to allow for future extensions and currently must be set to 0.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>copy_file_range</b>() will return the number of bytes copied between files. This could be less than the size originally requested. If the file offset of <i>fd_in</i> is at or past the end of file, no bytes are copied, and <b>copy_file_range</b>() returns zero.</p>
<p>On error, <b>copy_file_range</b>() returns -1 and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>One or more file descriptors are not valid.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>fd_in</i> is not open for reading; or <i>fd_out</i> is not open for writing.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The <b>O_APPEND</b> flag is set for the open file description (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) referred to by the file descriptor <i>fd_out</i>.</dd> 
<dt><b>EFBIG</b></dt> 
<dd>An attempt was made to write at a position past the maximum file offset the kernel supports.</dd> 
<dt><b>EFBIG</b></dt> 
<dd>An attempt was made to write a range that exceeds the allowed maximum file size. The maximum file size differs between filesystem implementations and can be different from the maximum allowed file offset.</dd> 
<dt><b>EFBIG</b></dt> 
<dd>An attempt was made to write beyond the process's file size resource limit. This may also result in the process receiving a <b>SIGXFSZ</b> signal.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>flags</i> argument is not 0.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>fd_in</i> and <i>fd_out</i> refer to the same file and the source and target ranges overlap.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Either <i>fd_in</i> or <i>fd_out</i> is not a regular file.</dd> 
<dt><b>EIO</b></dt> 
<dd>A low-level I/O error occurred while copying.</dd> 
<dt><b>EISDIR</b></dt> 
<dd>Either <i>fd_in</i> or <i>fd_out</i> refers to a directory.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>There is not enough space on the target filesystem to complete the copy.</dd> 
<dt><b>EOPNOTSUPP</b> (since Linux 5.19)</dt> 
<dd>The filesystem does not support this operation.</dd> 
<dt><b>EOVERFLOW</b></dt> 
<dd>The requested source or destination range is too large to represent in the specified data types.</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>fd_out</i> refers to an immutable file.</dd> 
<dt><b>ETXTBSY</b></dt> 
<dd>Either <i>fd_in</i> or <i>fd_out</i> refers to an active swap file.</dd> 
<dt><b>EXDEV</b> (before Linux 5.3)</dt> 
<dd>The files referred to by <i>fd_in</i> and <i>fd_out</i> are not on the same filesystem.</dd> 
<dt><b>EXDEV</b> (since Linux 5.19)</dt> 
<dd>The files referred to by <i>fd_in</i> and <i>fd_out</i> are not on the same filesystem, and the source and target filesystems are not of the same type, or do not support cross-filesystem copy.</dd>
</dl> <h2>VERSIONS</h2>
<p>A major rework of the kernel implementation occurred in Linux 5.3. Areas of the API that weren't clearly defined were clarified and the API bounds are much more strictly checked than on earlier kernels.</p>
<p>Since Linux 5.19, cross-filesystem copies can be achieved when both filesystems are of the same type, and that filesystem implements support for it. See BUGS for behavior prior to Linux 5.19.</p>
<p>Applications should target the behavior and requirements of Linux 5.19, that was also backported to earlier stable kernels.</p> <h2>STANDARDS</h2>
<p>Linux, GNU.</p> <h2>HISTORY</h2>
<p>Linux 4.5.</p>
<p>Before glibc 2.30, starting with glibc 2.27, the glibc wrapper function provided a user-space fallback implementation when the kernel did not implement this system call. Since glibc 2.30, that fallback has been removed; the function now fails with ENOSYS if the kernel lacks support for <b>copy_file_range</b>().</p> <h2>NOTES</h2>
<p>If <i>fd_in</i> is a sparse file, then <b>copy_file_range</b>() may expand any holes existing in the requested range. Users may benefit from calling <b>copy_file_range</b>() in a loop, and using the <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2) <b>SEEK_DATA</b> and <b>SEEK_HOLE</b> operations to find the locations of data segments.</p>
<p><b>copy_file_range</b>() gives filesystems an opportunity to implement &quot;copy acceleration&quot; techniques, such as the use of reflinks (i.e., two or more inodes that share pointers to the same copy-on-write disk blocks) or server-side-copy (in the case of NFS).</p>
<p><b>_FILE_OFFSET_BITS</b> should be defined to be 64 in code that uses non-null <i>off_in</i> or <i>off_out</i> or that takes the address of <b>copy_file_range</b>, if the code is intended to be portable to traditional 32-bit x86 and ARM platforms where <b>off_t</b>'s width defaults to 32 bits.</p> <h2>BUGS</h2>
<p>In Linux 5.3 to Linux 5.18, cross-filesystem copies were implemented by the kernel, if the operation was not supported by individual filesystems. However, on some virtual filesystems, the call failed to copy, while still reporting success.</p> <h2>EXAMPLES</h2>
<pre>#define _GNU_SOURCE
#define _FILE_OFFSET_BITS 64
#include &lt;fcntl.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    int          fd_in, fd_out;
    off_t        size, ret;
    struct stat  stat;
    if (argc != 3) {
        fprintf(stderr, &quot;Usage: %s &lt;source&gt; &lt;destination&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    fd_in = open(argv[1], O_RDONLY);
    if (fd_in == -1) {
        perror(&quot;open (argv[1])&quot;);
        exit(EXIT_FAILURE);
    }
    if (fstat(fd_in, &amp;stat) == -1) {
        perror(&quot;fstat&quot;);
        exit(EXIT_FAILURE);
    }
    size = stat.st_size;
    fd_out = open(argv[2], O_CREAT | O_WRONLY | O_TRUNC, 0644);
    if (fd_out == -1) {
        perror(&quot;open (argv[2])&quot;);
        exit(EXIT_FAILURE);
    }
    do {
        ret = copy_file_range(fd_in, NULL, fd_out, NULL, size, 0);
        if (ret == -1) {
            perror(&quot;copy_file_range&quot;);
            exit(EXIT_FAILURE);
        }
        size -= ret;
    } while (size &gt; 0 &amp;&amp; ret &gt; 0);
    close(fd_in);
    close(fd_out);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2), <b><a href="/docs/linux/man/2-sendfile/">sendfile</a></b>(2), <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2)</p>
