---
title: "ftruncate(3)"
name: "ftruncate"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ftruncate/"
description: "ftruncate – truncate a file to a specified length"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>ftruncate – truncate a file to a specified length</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int ftruncate(int fildes, off_t length);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>fildes</i> is not a valid file descriptor open for writing, the <i>ftruncate</i>() function shall fail.</p>
<p>If <i>fildes</i> refers to a regular file, the <i>ftruncate</i>() function shall cause the size of the file to be truncated to <i>length</i>. If the size of the file previously exceeded <i>length</i>, the extra data shall no longer be available to reads on the file. If the file previously was smaller than this size, <i>ftruncate</i>() shall increase the size of the file. If the file size is increased, the extended area shall appear as if it were zero-filled. The value of the seek pointer shall not be modified by a call to <i>ftruncate</i>().</p>
<p>Upon successful completion, if <i>fildes</i> refers to a regular file, <i>ftruncate</i>() shall mark for update the last data modification and last file status change timestamps of the file and the S_ISUID and S_ISGID bits of the file mode may be cleared. If the <i>ftruncate</i>() function is unsuccessful, the file is unaffected.</p>
<p>If the request would cause the file size to exceed the soft file size limit for the process, the request shall fail and the implementation shall generate the SIGXFSZ signal for the thread.</p>
<p>If <i>fildes</i> refers to a directory, <i>ftruncate</i>() shall fail.</p>
<p>If <i>fildes</i> refers to any other file type, except a shared memory object, the result is unspecified.</p>
<p>If <i>fildes</i> refers to a shared memory object, <i>ftruncate</i>() shall set the size of the shared memory object to <i>length</i>.</p>
<p>If the effect of <i>ftruncate</i>() is to decrease the size of a memory mapped file or a shared memory object and whole pages beyond the new end were previously mapped, then the whole pages beyond the new end shall be discarded.</p>
<p>References to discarded pages shall result in the generation of a SIGBUS signal.</p>
<p>If the effect of <i>ftruncate</i>() is to increase the size of a memory object, it is unspecified whether the contents of any mapped pages between the old end-of-file and the new are flushed to the underlying object.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>ftruncate</i>() shall return 0; otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>ftruncate</i>() function shall fail if:</p>
<dl> 
<dt><b>EINTR</b></dt> 
<dd>A signal was caught during execution.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>length</i> argument was less than 0.</dd> 
<dt><b>EFBIG</b> or <b>EINVAL</b></dt> 
<dd>The <i>length</i> argument was greater than the maximum file size.</dd> 
<dt><b>EFBIG</b></dt> 
<dd>The file is a regular file and <i>length</i> is greater than the offset maximum established in the open file description associated with <i>fildes</i>.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred while reading from or writing to a file system.</dd> 
<dt><b>EBADF</b> or <b>EINVAL</b></dt> 
<dd>The <i>fildes</i> argument is not a file descriptor open for writing.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>open</i>()</i>, <i><i>truncate</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
