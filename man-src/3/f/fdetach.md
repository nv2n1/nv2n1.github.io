---
title: "fdetach(3)"
name: "fdetach"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fdetach/"
description: "fdetach – detach a name from a STREAMS-based file descriptor (STREAMS)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>fdetach – detach a name from a STREAMS-based file descriptor (<b>STREAMS</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stropts.h&gt;
int fdetach(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>fdetach</i>() function shall detach a STREAMS-based file from the file to which it was attached by a previous call to <i>fattach</i>(). The <i>path</i> argument points to the pathname of the attached STREAMS file. The process shall have appropriate privileges or be the owner of the file. A successful call to <i>fdetach</i>() shall cause all pathnames that named the attached STREAMS file to again name the file to which the STREAMS file was attached. All subsequent operations on <i>path</i> shall operate on the underlying file and not on the STREAMS file.</p>
<p>All open file descriptions established while the STREAMS file was attached to the file referenced by <i>path</i> shall still refer to the STREAMS file after the <i>fdetach</i>() has taken effect.</p>
<p>If there are no open file descriptors or other references to the STREAMS file, then a successful call to <i>fdetach</i>() shall be equivalent to performing the last <i>close</i>() on the attached file.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>fdetach</i>() shall return 0; otherwise, it shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>fdetach</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied on a component of the path prefix.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>path</i> argument names a file that is not currently attached.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>A loop exists in symbolic links encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a component of a pathname is longer than {NAME_MAX}.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component of <i>path</i> does not name an existing file or <i>path</i> is an empty string.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix names an existing file that is neither a directory nor a symbolic link to a directory, or the <i>path</i> argument contains at least one non-&lt;slash&gt; character and ends with one or more trailing &lt;slash&gt; characters and the last pathname component names an existing file that is neither a directory nor a symbolic link to a directory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The effective user ID is not the owner of <i>path</i> and the process does not have appropriate privileges.</dd>
</dl>
<p>The <i>fdetach</i>() function may fail if:</p>
<dl> 
<dt><b>ELOOP</b></dt> 
<dd>More than {SYMLOOP_MAX} symbolic links were encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a pathname exceeds {PATH_MAX}, or pathname resolution of a symbolic link produced an intermediate result with a length that exceeds {PATH_MAX}.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Detaching a File</h3>
<p>The following example detaches the STREAMS-based file <b>/tmp/named-STREAM</b> from the file to which it was attached by a previous, successful call to <i>fattach</i>(). Subsequent calls to open this file refer to the underlying file, not to the STREAMS file.</p>
 <pre>#include &lt;stropts.h&gt;
...
    char *pathname = &quot;/tmp/named-STREAM&quot;;
    int ret;</pre>
<pre>    ret = fdetach(pathname);</pre> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>fdetach</i>() function may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>fattach</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;stropts.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
