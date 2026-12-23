---
title: "posix_mem_offset(3)"
name: "posix_mem_offset"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_mem_offset/"
description: "posix_mem_offset – find offset and length of a mapped typed memory block (ADVANCED REALTIME)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_mem_offset – find offset and length of a mapped typed memory block (<b>ADVANCED REALTIME</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;
int posix_mem_offset(const void *restrict addr, size_t len,
    off_t *restrict off, size_t *restrict contig_len,
    int *restrict fildes);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_mem_offset</i>() function shall return in the variable pointed to by <i>off</i> a value that identifies the offset (or location), within a memory object, of the memory block currently mapped at <i>addr</i>. The function shall return in the variable pointed to by <i>fildes</i>, the descriptor used (via <i>mmap</i>()) to establish the mapping which contains <i>addr</i>. If that descriptor was closed since the mapping was established, the returned value of <i>fildes</i> shall be -1. The <i>len</i> argument specifies the length of the block of the memory object the user wishes the offset for; upon return, the value pointed to by <i>contig_len</i> shall equal either <i>len</i>, or the length of the largest contiguous block of the memory object that is currently mapped to the calling process starting at <i>addr</i>, whichever is smaller.</p>
<p>If the memory object mapped at <i>addr</i> is a typed memory object, then if the <i>off</i> and <i>contig_len</i> values obtained by calling <i>posix_mem_offset</i>() are used in a call to <i>mmap</i>() with a file descriptor that refers to the same memory pool as <i>fildes</i> (either through the same port or through a different port), and that was opened with neither the POSIX_TYPED_MEM_ALLOCATE nor the POSIX_TYPED_MEM_ALLOCATE_CONTIG flag, the typed memory area that is mapped shall be exactly the same area that was mapped at <i>addr</i> in the address space of the process that called <i>posix_mem_offset</i>().</p>
<p>If the memory object specified by <i>fildes</i> is not a typed memory object, then the behavior of this function is implementation-defined.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the <i>posix_mem_offset</i>() function shall return zero; otherwise, the corresponding error status value shall be returned.</p> <h2>ERRORS</h2>
<p>The <i>posix_mem_offset</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The process has not mapped a memory object supported by this function at the given address <i>addr</i>.</dd>
</dl>
<p>This function shall not return an error code of <b>[EINTR]</b>.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>mmap</i>()</i>, <i><i>posix_typed_mem_open</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_mman.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
