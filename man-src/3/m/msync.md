---
title: "msync(3)"
name: "msync"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msync/"
description: "msync – synchronize memory with physical storage"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>msync – synchronize memory with physical storage</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;
int msync(void *addr, size_t len, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>msync</i>() function shall write all modified data to permanent storage locations, if any, in those whole pages containing any part of the address space of the process starting at address <i>addr</i> and continuing for <i>len</i> bytes. If no such storage exists, <i>msync</i>() need not have any effect. If requested, the <i>msync</i>() function shall then invalidate cached copies of data.</p>
<p>The implementation may require that <i>addr</i> be a multiple of the page size as returned by <i>sysconf</i>().</p>
<p>For mappings to files, the <i>msync</i>() function shall ensure that all write operations are completed as defined for synchronized I/O data integrity completion. It is unspecified whether the implementation also writes out other file attributes. When the <i>msync</i>() function is called on MAP_PRIVATE mappings, any modified data shall not be written to the underlying object and shall not cause such data to be made visible to other processes. It is unspecified whether data in MAP_PRIVATE mappings has any permanent storage locations. The effect of <i>msync</i>() on a shared memory object or a typed memory object is unspecified. The behavior of this function is unspecified if the mapping was not established by a call to <i>mmap</i>().</p>
<p>The <i>flags</i> argument is constructed from the bitwise-inclusive OR of one or more of the following flags defined in the <i>&lt;sys/mman.h&gt;</i> header:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>Symbolic Constant</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;">MS_ASYNC</td> <td>Perform asynchronous writes.</td> </tr> <tr> <td style="border-right-style: solid;">MS_SYNC</td> <td>Perform synchronous writes.</td> </tr> <tr> <td style="border-right-style: solid;">MS_INVALIDATE</td> <td>Invalidate cached data.</td> </tr>
</table>
<p>When MS_ASYNC is specified, <i>msync</i>() shall return immediately once all the write operations are initiated or queued for servicing; when MS_SYNC is specified, <i>msync</i>() shall not return until all write operations are completed as defined for synchronized I/O data integrity completion. Either MS_ASYNC or MS_SYNC shall be specified, but not both.</p>
<p>When MS_INVALIDATE is specified, <i>msync</i>() shall invalidate all cached copies of mapped data that are inconsistent with the permanent storage locations such that subsequent references shall obtain data that was consistent with the permanent storage locations sometime between the call to <i>msync</i>() and the first subsequent memory reference to the data.</p>
<p>If <i>msync</i>() causes any write to a file, the file's last data modification and last file status change timestamps shall be marked for update.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>msync</i>() shall return 0; otherwise, it shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>msync</i>() function shall fail if:</p>
<dl> 
<dt><b>EBUSY</b></dt> 
<dd>Some or all of the addresses in the range starting at <i>addr</i> and continuing for <i>len</i> bytes are locked, and MS_INVALIDATE is specified.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value of <i>flags</i> is invalid.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The addresses in the range starting at <i>addr</i> and continuing for <i>len</i> bytes are outside the range allowed for the address space of a process or specify one or more pages that are not mapped.</dd>
</dl>
<p>The <i>msync</i>() function may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of <i>addr</i> is not a multiple of the page size as returned by <i>sysconf</i>().</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>The <i>msync</i>() function is only supported if the Synchronized Input and Output option is supported, and thus need not be available on all implementations.</p>
<p>The <i>msync</i>() function should be used by programs that require a memory object to be in a known state; for example, in building transaction facilities.</p>
<p>Normal system activity can cause pages to be written to disk. Therefore, there are no guarantees that <i>msync</i>() is the only control over when pages are or are not written to disk.</p> <h2>RATIONALE</h2>
<p>The <i>msync</i>() function writes out data in a mapped region to the permanent storage for the underlying object. The call to <i>msync</i>() ensures data integrity of the file.</p>
<p>After the data is written out, any cached data may be invalidated if the MS_INVALIDATE flag was specified. This is useful on systems that do not support read/write consistency.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>mmap</i>()</i>, <i><i>sysconf</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_mman.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
