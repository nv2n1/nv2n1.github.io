---
title: "lc_mmapfile(3)"
name: "lc_mmapfile"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_mmapfile/"
description: "lc_mmapfile – map or unmap files or devices into memory"
---

<p>lc_mmapfile – map or unmap files or devices into memory</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/sync.h&gt;
void *lc_mmapfile(const char *pathname, size_t *len, int prot, int flags,
                  off_t offset, struct stat *sb);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>lc_mmapfile</b>() function is a convenience wrapper for <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) which <b><a href="/docs/linux/man/2-open/">open</a></b>(2)s and maps a file in a single call. See <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) for a full description.</p>
<p>If <i>prot</i> has the <b>PROT_WRITE</b> flag set, <i>pathname</i> is <b><a href="/docs/linux/man/2-open/">open</a></b>(2)'ed with the <b>O_RDWR</b> and <b>O_CREAT</b> flags set (the file is created and opened read-write), otherwise it is opened <b>O_RDONLY</b>. The mode for the created file can be set by setting <i>st_mode</i> in <i>sb</i> when calling <b>lc_mmapfile</b>().</p>
<p>If <i>len</i> points to a value greater than zero, <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2) is called to truncate the file to the specified length. Otherwise, the variable <i>len</i> points to is set to the size of the file.</p>
<p>When done, the file can be unmapped and the memory freed by calling <b><a href="/docs/linux/man/3-munmap/">munmap</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>lc_mmapfile</b>() returns a pointer to the mapped area. On error, the value <b>MAP_FAILED</b> (that is, <i>(void</i>*)<i>-1</i> ) is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENODATA</b></dt> 
<dd>File is zero length.</dd>
</dl>
<p>See also <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), and <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-msync/">msync</a></b>(2), <b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2)</p>
