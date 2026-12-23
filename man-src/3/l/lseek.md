---
title: "lseek(3)"
name: "lseek"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lseek/"
description: "lseek – move the read/write file offset"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>lseek – move the read/write file offset</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
off_t lseek(int fildes, off_t offset, int whence);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>lseek</i>() function shall set the file offset for the open file description associated with the file descriptor <i>fildes,</i> as follows:</p>
<dl> 
<dt> *</dt> 
<dd>If <i>whence</i> is SEEK_SET, the file offset shall be set to <i>offset</i> bytes.</dd> 
<dt> *</dt> 
<dd>If <i>whence</i> is SEEK_CUR, the file offset shall be set to its current location plus <i>offset</i>.</dd> 
<dt> *</dt> 
<dd>If <i>whence</i> is SEEK_END, the file offset shall be set to the size of the file plus <i>offset</i>.</dd>
</dl>
<p>The symbolic constants SEEK_SET, SEEK_CUR, and SEEK_END are defined in <i>&lt;unistd.h&gt;</i>.</p>
<p>The behavior of <i>lseek</i>() on devices which are incapable of seeking is implementation-defined. The value of the file offset associated with such a device is undefined.</p>
<p>The <i>lseek</i>() function shall allow the file offset to be set beyond the end of the existing data in the file. If data is later written at this point, subsequent reads of data in the gap shall return bytes with the value 0 until data is actually written into the gap.</p>
<p>The <i>lseek</i>() function shall not, by itself, extend the size of a file.</p>
<p>If <i>fildes</i> refers to a shared memory object, the result of the <i>lseek</i>() function is unspecified.</p>
<p>If <i>fildes</i> refers to a typed memory object, the result of the <i>lseek</i>() function is unspecified.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the resulting offset, as measured in bytes from the beginning of the file, shall be returned. Otherwise, -1 shall be returned, <i>errno</i> shall be set to indicate the error, and the file offset shall remain unchanged.</p> <h2>ERRORS</h2>
<p>The <i>lseek</i>() function shall fail if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>fildes</i> argument is not an open file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>whence</i> argument is not a proper value, or the resulting file offset would be negative for a regular file, block special file, or directory.</dd> 
<dt><b>EOVERFLOW</b></dt> 
<dd>The resulting file offset would be a value which cannot be represented correctly in an object of type <b>off_t</b>.</dd> 
<dt><b>ESPIPE</b></dt> 
<dd>The <i>fildes</i> argument is associated with a pipe, FIFO, or socket.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The ISO C standard includes the functions <i>fgetpos</i>() and <i>fsetpos</i>(), which work on very large files by use of a special positioning type.</p>
<p>Although <i>lseek</i>() may position the file offset beyond the end of the file, this function does not itself extend the size of the file. While the only function in POSIX.1‐2008 that may directly extend the size of the file is <i>write</i>(), <i>truncate</i>(), and <i>ftruncate</i>(), several functions originally derived from the ISO C standard, such as <i>fwrite</i>(), <i>fprintf</i>(), and so on, may do so (by causing calls on <i>write</i>()).</p>
<p>An invalid file offset that would cause <b>[EINVAL]</b> to be returned may be both implementation-defined and device-dependent (for example, memory may have few invalid values). A negative file offset may be valid for some devices in some implementations.</p>
<p>The POSIX.1‐1990 standard did not specifically prohibit <i>lseek</i>() from returning a negative offset. Therefore, an application was required to clear <i>errno</i> prior to the call and check <i>errno</i> upon return to determine whether a return value of (<b>off_t</b>)-1 is a negative offset or an indication of an error condition. The standard developers did not wish to require this action on the part of a conforming application, and chose to require that <i>errno</i> be set to <b>[EINVAL]</b> when the resulting file offset would be negative for a regular file, block special file, or directory.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>open</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
