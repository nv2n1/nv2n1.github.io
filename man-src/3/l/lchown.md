---
title: "lchown(3)"
name: "lchown"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lchown/"
description: "lchown – change the owner and group of a symbolic link"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>lchown – change the owner and group of a symbolic link</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int lchown(const char *path, uid_t owner, gid_t group);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>lchown</i>() function shall be equivalent to <i>chown</i>(), except in the case where the named file is a symbolic link. In this case, <i>lchown</i>() shall change the ownership of the symbolic link file itself, while <i>chown</i>() changes the ownership of the file or directory to which the symbolic link refers.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>lchown</i>() shall return 0. Otherwise, it shall return -1 and set <i>errno</i> to indicate an error.</p> <h2>ERRORS</h2>
<p>The <i>lchown</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied on a component of the path prefix of <i>path</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The owner or group ID is not a value supported by the implementation.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>A loop exists in symbolic links encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a component of a pathname is longer than {NAME_MAX}.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component of <i>path</i> does not name an existing file or <i>path</i> is an empty string.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix names an existing file that is neither a directory nor a symbolic link to a directory, or the <i>path</i> argument contains at least one non-&lt;slash&gt; character and ends with one or more trailing &lt;slash&gt; characters and the last pathname component names an existing file that is neither a directory nor a symbolic link to a directory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The effective user ID does not match the owner of the file and the process does not have appropriate privileges.</dd> 
<dt><b>EROFS</b></dt> 
<dd>The file resides on a read-only file system.</dd>
</dl>
<p>The <i>lchown</i>() function may fail if:</p>
<dl> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred while reading or writing to the file system.</dd> 
<dt><b>EINTR</b></dt> 
<dd>A signal was caught during execution of the function.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>More than {SYMLOOP_MAX} symbolic links were encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a pathname exceeds {PATH_MAX}, or pathname resolution of a symbolic link produced an intermediate result with a length that exceeds {PATH_MAX}.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Changing the Current Owner of a File</h3>
<p>The following example shows how to change the ownership of the symbolic link named <b>/modules/pass1</b> to the user ID associated with ``jones'' and the group ID associated with ``cnd''.</p>
<p>The numeric value for the user ID is obtained by using the <i>getpwnam</i>() function. The numeric value for the group ID is obtained by using the <i>getgrnam</i>() function.</p>
 <pre>#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
#include &lt;pwd.h&gt;
#include &lt;grp.h&gt;</pre>
<pre>struct passwd *pwd;
struct group  *grp;
char          *path = &quot;/modules/pass1&quot;;
...
pwd = getpwnam(&quot;jones&quot;);
grp = getgrnam(&quot;cnd&quot;);
lchown(path, pwd-&gt;pw_uid, grp-&gt;gr_gid);</pre> <h2>APPLICATION USAGE</h2>
<p>On implementations which support symbolic links as directory entries rather than files, <i>lchown</i>() may fail.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>chown</i>()</i>, <i><i>symlink</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
