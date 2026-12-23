---
title: "posix_typed_mem_get_info(3)"
name: "posix_typed_mem_get_info"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_typed_mem_get_info/"
description: "posix_typed_mem_get_info – query typed memory information (ADVANCED REALTIME)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_typed_mem_get_info – query typed memory information (<b>ADVANCED REALTIME</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;
int posix_typed_mem_get_info(int fildes,
    struct posix_typed_mem_info *info);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_typed_mem_get_info</i>() function shall return, in the <i>posix_tmi_length</i> field of the <b>posix_typed_mem_info</b> structure pointed to by <i>info</i>, the maximum length which may be successfully allocated by the typed memory object designated by <i>fildes</i>. This maximum length shall take into account the flag POSIX_TYPED_MEM_ALLOCATE or POSIX_TYPED_MEM_ALLOCATE_CONTIG specified when the typed memory object represented by <i>fildes</i> was opened. The maximum length is dynamic; therefore, the value returned is valid only while the current mapping of the corresponding typed memory pool remains unchanged.</p>
<p>If <i>fildes</i> represents a typed memory object opened with neither the POSIX_TYPED_MEM_ALLOCATE flag nor the POSIX_TYPED_MEM_ALLOCATE_CONTIG flag specified, the returned value of <i>info</i>-&gt;<i>posix_tmi_length</i> is unspecified.</p>
<p>The <i>posix_typed_mem_get_info</i>() function may return additional implementation-defined information in other fields of the <b>posix_typed_mem_info</b> structure pointed to by <i>info</i>.</p>
<p>If the memory object specified by <i>fildes</i> is not a typed memory object, then the behavior of this function is undefined.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the <i>posix_typed_mem_get_info</i>() function shall return zero; otherwise, the corresponding error status value shall be returned.</p> <h2>ERRORS</h2>
<p>The <i>posix_typed_mem_get_info</i>() function shall fail if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>fildes</i> argument is not a valid open file descriptor.</dd> 
<dt><b>ENODEV</b></dt> 
<dd>The <i>fildes</i> argument is not connected to a memory object supported by this function.</dd>
</dl>
<p>This function shall not return an error code of <b>[EINTR]</b>.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>An application that needs to allocate a block of typed memory with length dependent upon the amount of memory currently available must either query the typed memory object to obtain the amount available, or repeatedly invoke <i>mmap</i>() attempting to guess an appropriate length. While the latter method is existing practice with <i>malloc</i>(), it is awkward and imprecise. The <i>posix_typed_mem_get_info</i>() function allows an application to immediately determine available memory. This is particularly important for typed memory objects that may in some cases be scarce resources. Note that when a typed memory pool is a shared resource, some form of mutual-exclusion or synchronization may be required while typed memory is being queried and allocated to prevent race conditions.</p>
<p>The existing <i>fstat</i>() function is not suitable for this purpose. We realize that implementations may wish to provide other attributes of typed memory objects (for example, alignment requirements, page size, and so on). The <i>fstat</i>() function returns a structure which is not extensible and, furthermore, contains substantial information that is inappropriate for typed memory objects.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>fstat</i>()</i>, <i><i>mmap</i>()</i>, <i><i>posix_typed_mem_open</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_mman.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
