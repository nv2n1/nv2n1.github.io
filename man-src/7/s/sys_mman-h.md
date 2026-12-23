---
title: "sys_mman.h(7)"
name: "sys_mman-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sys_mman-h/"
description: "sys/mman.h – memory management declarations"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sys/mman.h – memory management declarations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;sys/mman.h&gt;</i> header shall define the following symbolic constants for use as protection options:</p>
<dl> 
<dt>PROT_EXEC</dt> 
<dd>Page can be executed.</dd> 
<dt>PROT_NONE</dt> 
<dd>Page cannot be accessed.</dd> 
<dt>PROT_READ</dt> 
<dd>Page can be read.</dd> 
<dt>PROT_WRITE</dt> 
<dd>Page can be written.</dd>
</dl>
<p>The <i>&lt;sys/mman.h&gt;</i> header shall define the following symbolic constants for use as flag options:</p>
<dl> 
<dt>MAP_FIXED</dt> 
<dd>Interpret <i>addr</i> exactly.</dd> 
<dt>MAP_PRIVATE</dt> 
<dd>Changes are private.</dd> 
<dt>MAP_SHARED</dt> 
<dd>Share changes.</dd>
</dl>
<p>The <i>&lt;sys/mman.h&gt;</i> header shall define the following symbolic constants for the <i>msync</i>() function:</p>
<dl> 
<dt>MS_ASYNC</dt> 
<dd>Perform asynchronous writes.</dd> 
<dt>MS_INVALIDATE</dt> 
<dd>Invalidate mappings.</dd> 
<dt>MS_SYNC</dt> 
<dd>Perform synchronous writes.</dd>
</dl>
<p>The <i>&lt;sys/mman.h&gt;</i> header shall define the following symbolic constants for the <i>mlockall</i>() function:</p>
<dl> 
<dt>MCL_CURRENT</dt> 
<dd>Lock currently mapped pages.</dd> 
<dt>MCL_FUTURE</dt> 
<dd>Lock pages that become mapped.</dd>
</dl>
<p>The <i>&lt;sys/mman.h&gt;</i> header shall define the symbolic constant MAP_FAILED which shall have type <b>void *</b> and shall be used to indicate a failure from the <i>mmap</i>() function .</p>
<p>If the Advisory Information option is supported, the <i>&lt;sys/mman.h&gt;</i> header shall define symbolic constants for the <i>advice</i> argument to the <i>posix_madvise</i>() function as follows:</p>
<dl> 
<dt>POSIX_MADV_DONTNEED</dt> 
<dd>The application expects that it will not access the specified range in the near future.</dd> 
<dt>POSIX_MADV_NORMAL</dt> 
<dd>The application has no advice to give on its behavior with respect to the specified range. It is the default characteristic if no advice is given for a range of memory.</dd> 
<dt>POSIX_MADV_RANDOM</dt> 
<dd>The application expects to access the specified range in a random order.</dd> 
<dt>POSIX_MADV_SEQUENTIAL</dt> 
<dd>The application expects to access the specified range sequentially from lower addresses to higher addresses.</dd> 
<dt>POSIX_MADV_WILLNEED</dt> 
<dd>The application expects to access the specified range in the near future.</dd>
</dl>
<p>The <i>&lt;sys/mman.h&gt;</i> header shall define the following symbolic constants for use as flags for the <i>posix_typed_mem_open</i>() function:</p>
<dl> 
<dt>POSIX_TYPED_MEM_ALLOCATE</dt> 
<dd>Allocate on <i>mmap</i>().</dd> 
<dt>POSIX_TYPED_MEM_ALLOCATE_CONTIG</dt> 
<dd>Allocate contiguously on <i>mmap</i>().</dd> 
<dt>POSIX_TYPED_MEM_MAP_ALLOCATABLE</dt> 
<dd>Map on <i>mmap</i>(), without affecting allocatability.</dd>
</dl>
<p>The <i>&lt;sys/mman.h&gt;</i> header shall define the <b>mode_t</b>, <b>off_t</b>, and <b>size_t</b> types as described in <i><b>&lt;sys_types.h&gt;</b></i>.</p>
<p>The <i>&lt;sys/mman.h&gt;</i> header shall define the <b>posix_typed_mem_info</b> structure, which shall include at least the following member:</p>
 <pre>size_t  posix_tmi_length  Maximum length which may be allocated
                          from a typed memory object.</pre> <p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int    mlock(const void *, size_t);
int    mlockall(int);
void  *mmap(void *, size_t, int, int, int, off_t);
int    mprotect(void *, size_t, int);
int    msync(void *, size_t, int);
int    munlock(const void *, size_t);
int    munlockall(void);
int    munmap(void *, size_t);
int    posix_madvise(void *, size_t, int);
int    posix_mem_offset(const void *restrict, size_t, off_t *restrict,
           size_t *restrict, int *restrict);
int    posix_typed_mem_get_info(int, struct posix_typed_mem_info *);
int    posix_typed_mem_open(const char *, int, int);
int    shm_open(const char *, int, mode_t);
int    shm_unlink(const char *);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>mlock</i>()</i>, <i><i>mlockall</i>()</i>, <i><i>mmap</i>()</i>, <i><i>mprotect</i>()</i>, <i><i>msync</i>()</i>, <i><i>munmap</i>()</i>, <i><i>posix_madvise</i>()</i>, <i><i>posix_mem_offset</i>()</i>, <i><i>posix_typed_mem_get_info</i>()</i>, <i><i>posix_typed_mem_open</i>()</i>, <i><i>shm_open</i>()</i>, <i><i>shm_unlink</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
