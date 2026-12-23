---
title: "pipe(3)"
name: "pipe"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pipe/"
description: "pipe – create an interprocess channel"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>pipe – create an interprocess channel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int pipe(int fildes[2]);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pipe</i>() function shall create a pipe and place two file descriptors, one each into the arguments <i>fildes</i>[0] and <i>fildes</i>[1], that refer to the open file descriptions for the read and write ends of the pipe. The file descriptors shall be allocated as described in <i>Section 2.14</i>, <i>File Descriptor Allocation</i>. The O_NONBLOCK and FD_CLOEXEC flags shall be clear on both file descriptors. (The <i>fcntl</i>() function can be used to set both these flags.)</p>
<p>Data can be written to the file descriptor <i>fildes</i>[1] and read from the file descriptor <i>fildes</i>[0]. A read on the file descriptor <i>fildes</i>[0] shall access data written to the file descriptor <i>fildes</i>[1] on a first-in-first-out basis. It is unspecified whether <i>fildes</i>[0] is also open for writing and whether <i>fildes</i>[1] is also open for reading.</p>
<p>A process has the pipe open for reading (correspondingly writing) if it has a file descriptor open that refers to the read end, <i>fildes</i>[0] (write end, <i>fildes</i>[1]).</p>
<p>The pipe's user ID shall be set to the effective user ID of the calling process.</p>
<p>The pipe's group ID shall be set to the effective group ID of the calling process.</p>
<p>Upon successful completion, <i>pipe</i>() shall mark for update the last data access, last data modification, and last file status change timestamps of the pipe.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, 0 shall be returned; otherwise, -1 shall be returned and <i>errno</i> set to indicate the error, no file descriptors shall be allocated and the contents of <i>fildes</i> shall be left unmodified.</p> <h2>ERRORS</h2>
<p>The <i>pipe</i>() function shall fail if:</p>
<dl> 
<dt><b>EMFILE</b></dt> 
<dd>All, or all but one, of the file descriptors available to the process are currently open.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The number of simultaneously open files in the system would exceed a system-imposed limit.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Using a Pipe to Pass Data Between a Parent Process and a Child Process</h3>
<p>The following example demonstrates the use of a pipe to transfer data between a parent process and a child process. Error handling is excluded, but otherwise this code demonstrates good practice when using pipes: after the <i>fork</i>() the two processes close the unused ends of the pipe before they commence transferring data.</p>
 <pre>#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
...</pre>
<pre>int fildes[2];
const int BSIZE = 100;
char buf[BSIZE];
ssize_t nbytes;
int status;</pre>
<pre>status = pipe(fildes);
if (status == -1 ) {
    /* an error occurred */
    ...
}</pre>
<pre>switch (fork()) {
case -1: /* Handle error */
    break;</pre>
<pre>case 0:  /* Child - reads from pipe */
    close(fildes[1]);                       /* Write end is unused */
    nbytes = read(fildes[0], buf, BSIZE);   /* Get data from pipe */
    /* At this point, a further read would see end-of-file ... */
    close(fildes[0]);                       /* Finished with pipe */
    exit(EXIT_SUCCESS);</pre>
<pre>default:  /* Parent - writes to pipe */
    close(fildes[0]);                       /* Read end is unused */
    write(fildes[1], &quot;Hello world\n&quot;, 12);  /* Write data on pipe */
    close(fildes[1]);                       /* Child will see EOF */
    exit(EXIT_SUCCESS);
}</pre> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The wording carefully avoids using the verb ``to open'' in order to avoid any implication of use of <i>open</i>(); see also <i>write</i>().</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.14</i>, <i>File Descriptor Allocation</i>, <i><i>fcntl</i>()</i>, <i><i>read</i>()</i>, <i><i>write</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;fcntl.h&gt;</b></i>, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
