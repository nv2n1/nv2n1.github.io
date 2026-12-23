---
title: "fsync(3)"
name: "fsync"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fsync/"
description: "fsync – synchronize changes to a file"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>fsync – synchronize changes to a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int fsync(int fildes);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>fsync</i>() function shall request that all data for the open file descriptor named by <i>fildes</i> is to be transferred to the storage device associated with the file described by <i>fildes</i>. The nature of the transfer is implementation-defined. The <i>fsync</i>() function shall not return until the system has completed that action or until an error is detected.</p>
<p>If _POSIX_SYNCHRONIZED_IO is defined, the <i>fsync</i>() function shall force all currently queued I/O operations associated with the file indicated by file descriptor <i>fildes</i> to the synchronized I/O completion state. All I/O operations shall be completed as defined for synchronized I/O file integrity completion.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>fsync</i>() shall return 0. Otherwise, -1 shall be returned and <i>errno</i> set to indicate the error. If the <i>fsync</i>() function fails, outstanding I/O operations are not guaranteed to have been completed.</p> <h2>ERRORS</h2>
<p>The <i>fsync</i>() function shall fail if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>fildes</i> argument is not a valid descriptor.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The <i>fsync</i>() function was interrupted by a signal.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>fildes</i> argument does not refer to a file on which this operation is possible.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd>
</dl>
<p>In the event that any of the queued I/O operations fail, <i>fsync</i>() shall return the error conditions defined for <i>read</i>() and <i>write</i>().</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>The <i>fsync</i>() function should be used by programs which require modifications to a file to be completed before continuing; for example, a program which contains a simple transaction facility might use it to ensure that all modifications to a file or files caused by a transaction are recorded.</p> <h2>RATIONALE</h2>
<p>The <i>fsync</i>() function is intended to force a physical write of data from the buffer cache, and to assure that after a system crash or other failure that all data up to the time of the <i>fsync</i>() call is recorded on the disk. Since the concepts of ``buffer cache'', ``system crash'', ``physical write'', and ``non-volatile storage'' are not defined here, the wording has to be more abstract.</p>
<p>If _POSIX_SYNCHRONIZED_IO is not defined, the wording relies heavily on the conformance document to tell the user what can be expected from the system. It is explicitly intended that a null implementation is permitted. This could be valid in the case where the system cannot assure non-volatile storage under any circumstances or when the system is highly fault-tolerant and the functionality is not required. In the middle ground between these extremes, <i>fsync</i>() might or might not actually cause data to be written where it is safe from a power failure. The conformance document should identify at least that one configuration exists (and how to obtain that configuration) where this can be assured for at least some files that the user can select to use for critical data. It is not intended that an exhaustive list is required, but rather sufficient information is provided so that if critical data needs to be saved, the user can determine how the system is to be configured to allow the data to be written to non-volatile storage.</p>
<p>It is reasonable to assert that the key aspects of <i>fsync</i>() are unreasonable to test in a test suite. That does not make the function any less valuable, just more difficult to test. A formal conformance test should probably force a system crash (power shutdown) during the test for this condition, but it needs to be done in such a way that automated testing does not require this to be done except when a formal record of the results is being made. It would also not be unreasonable to omit testing for <i>fsync</i>(), allowing it to be treated as a quality-of-implementation issue.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>sync</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
