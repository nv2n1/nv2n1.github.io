---

title: "arm_fadvise64_64(2)"
name: "arm_fadvise64_64"
section: "2"
letter: "a"
url: "/docs/linux/man/2-arm_fadvise64_64/"
description: "posix_fadvise – predeclare an access pattern for file data"
---

<p>posix_fadvise – predeclare an access pattern for file data</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
int posix_fadvise(int fd, off_t offset, off_t size, int advice);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>posix_fadvise():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>Programs can use <b>posix_fadvise</b>() to announce an intention to access file data in a specific pattern in the future, thus allowing the kernel to perform appropriate optimizations.</p>
<p>The <i>advice</i> applies to a (not necessarily existent) region starting at <i>offset</i> and extending for <i>size</i> bytes (or until the end of the file if <i>size</i> is 0) within the file referred to by <i>fd</i>. The <i>advice</i> is not binding; it merely constitutes an expectation on behalf of the application.</p>
<p>Permissible values for <i>advice</i> include:</p>
<dl> 
<dt><b>POSIX_FADV_NORMAL</b></dt> 
<dd>Indicates that the application has no advice to give about its access pattern for the specified data. If no advice is given for an open file, this is the default assumption.</dd> 
<dt><b>POSIX_FADV_SEQUENTIAL</b></dt> 
<dd>The application expects to access the specified data sequentially (with lower offsets read before higher ones).</dd> 
<dt><b>POSIX_FADV_RANDOM</b></dt> 
<dd>The specified data will be accessed in random order.</dd> 
<dt><b>POSIX_FADV_NOREUSE</b></dt> 
<dd>The specified data will be accessed only once.</dd>
<dd>Before Linux 2.6.18, <b>POSIX_FADV_NOREUSE</b> had the same semantics as <b>POSIX_FADV_WILLNEED</b>. This was probably a bug; from Linux 2.6.18 until Linux 6.2 this flag was a no-op. Since Linux 6.3, <b>POSIX_FADV_NOREUSE</b> signals that the kernel page replacement algorithm can ignore access to mapped page cache marked by this flag. This is useful, for example, while streaming large files.</dd></dl>
<dl> 
<dt><b>POSIX_FADV_WILLNEED</b></dt> 
<dd>The specified data will be accessed in the near future.</dd>
<dd><b>POSIX_FADV_WILLNEED</b> initiates a nonblocking read of the specified region into the page cache. The amount of data read may be decreased by the kernel depending on virtual memory load. (A few megabytes will usually be fully satisfied, and more is rarely useful.)</dd></dl>
<dl> 
<dt><b>POSIX_FADV_DONTNEED</b></dt> 
<dd>The specified data will not be accessed in the near future.</dd>
<dd><b>POSIX_FADV_DONTNEED</b> attempts to free cached pages associated with the specified region. This is useful, for example, while streaming large files. A program may periodically request the kernel to free cached data that has already been used, so that more useful cached pages are not discarded instead.</dd> 
 
<dd>Requests to discard partial pages are ignored. It is preferable to preserve needed data than discard unneeded data. If the application requires that data be considered for discarding, then <i>offset</i> and <i>size</i> must be page-aligned.</dd> 
 
<dd>The implementation <i>may</i> attempt to write back dirty pages in the specified region, but this is not guaranteed. Any unwritten dirty pages will not be freed. If the application wishes to ensure that dirty pages will be released, it should call <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2) or <b><a href="/docs/linux/man/2-fdatasync/">fdatasync</a></b>(2) first.</dd></dl> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, an error number is returned.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>fd</i> argument was not a valid file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid value was specified for <i>advice</i>.</dd> 
<dt><b>ESPIPE</b></dt> 
<dd>The specified file descriptor refers to a pipe or FIFO. (<b>ESPIPE</b> is the error specified by POSIX, but before Linux 2.6.16, Linux returned <b>EINVAL</b> in this case.)</dd>
</dl> <h2>VERSIONS</h2>
<p>Under Linux, <b>POSIX_FADV_NORMAL</b> sets the readahead window to the default size for the backing device; <b>POSIX_FADV_SEQUENTIAL</b> doubles this size, and <b>POSIX_FADV_RANDOM</b> disables file readahead entirely. <b>POSIX_FADV_NOREUSE</b> does not modify the readahead window size. These changes affect the entire file, not just the specified region (but other open file handles to the same file are unaffected).</p> <h3>C library/kernel differences</h3>
<p>The name of the wrapper function in the C library is <b>posix_fadvise</b>(). The underlying system call is called <b>fadvise64</b>() (or, on some architectures, <b>fadvise64_64</b>()); the difference between the two is that the former system call assumes that the type of the <i>size</i> argument is <i>size_t</i>, while the latter expects <i>loff_t</i> there.</p> <h3>Architecture-specific variants</h3>
<p>Some architectures require 64-bit arguments to be aligned in a suitable pair of registers (see <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2) for further detail). On such architectures, the call signature of <b>posix_fadvise</b>() shown in the SYNOPSIS would force a register to be wasted as padding between the <i>fd</i> and <i>offset</i> arguments. Therefore, these architectures define a version of the system call that orders the arguments suitably, but is otherwise exactly the same as <b>posix_fadvise</b>().</p>
<p>For example, since Linux 2.6.14, ARM has the following system call:</p>

<pre><b>long arm_fadvise64_64(int </b><i>fd</i><b>, int </b><i>advice</i><b>,</b>
<b>                      loff_t </b><i>offset</i><b>, loff_t </b><i>size</i><b>);</b>
</pre><p>These architecture-specific details are generally hidden from applications by the glibc <b>posix_fadvise</b>() wrapper function, which invokes the appropriate architecture-specific system call.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p>
<p>Kernel support first appeared in Linux 2.5.60; the underlying system call is called <b>fadvise64</b>(). Library support has been provided since glibc 2.2, via the wrapper function <b>posix_fadvise</b>().</p>
<p>Since Linux 3.18, support for the underlying system call is optional, depending on the setting of the <b>CONFIG_ADVISE_SYSCALLS</b> configuration option.</p>
<p>The type of the <i>size</i> argument was changed from <i>size_t</i> to <i>off_t</i> in POSIX.1-2001 TC1.</p> <h2>NOTES</h2>
<p>The contents of the kernel buffer cache can be cleared via the <i>/proc/sys/vm/drop_caches</i> interface described in <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5).</p>
<p>One can obtain a snapshot of which pages of a file are resident in the buffer cache by opening a file, mapping it with <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), and then applying <b><a href="/docs/linux/man/2-mincore/">mincore</a></b>(2) to the mapping.</p> <h2>BUGS</h2>
<p>Before Linux 2.6.6, if <i>size</i> was specified as 0, then this was interpreted literally as &quot;zero bytes&quot;, rather than as meaning &quot;all bytes through to the end of the file&quot;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fincore/">fincore</a></b>(1), <b><a href="/docs/linux/man/2-mincore/">mincore</a></b>(2), <b><a href="/docs/linux/man/2-readahead/">readahead</a></b>(2), <b><a href="/docs/linux/man/2-sync_file_range/">sync_file_range</a></b>(2), <b><a href="/docs/linux/man/3-posix_fallocate/">posix_fallocate</a></b>(3), <b><a href="/docs/linux/man/3-posix_madvise/">posix_madvise</a></b>(3)</p>
