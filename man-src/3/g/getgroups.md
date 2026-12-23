---
title: "getgroups(3)"
name: "getgroups"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getgroups/"
description: "getgroups – get supplementary group IDs"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>getgroups – get supplementary group IDs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int getgroups(int gidsetsize, gid_t grouplist[]);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>getgroups</i>() function shall fill in the array <i>grouplist</i> with the current supplementary group IDs of the calling process. It is implementation-defined whether <i>getgroups</i>() also returns the effective group ID in the <i>grouplist</i> array.</p>
<p>The <i>gidsetsize</i> argument specifies the number of elements in the array <i>grouplist</i>. The actual number of group IDs stored in the array shall be returned. The values of array entries with indices greater than or equal to the value returned are undefined.</p>
<p>If <i>gidsetsize</i> is 0, <i>getgroups</i>() shall return the number of group IDs that it would otherwise return without modifying the array pointed to by <i>grouplist</i>.</p>
<p>If the effective group ID of the process is returned with the supplementary group IDs, the value returned shall always be greater than or equal to one and less than or equal to the value of {NGROUPS_MAX}+1.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the number of supplementary group IDs shall be returned. A return value of -1 indicates failure and <i>errno</i> shall be set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>getgroups</i>() function shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>gidsetsize</i> argument is non-zero and less than the number of group IDs that would have been returned.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Getting the Supplementary Group IDs of the Calling Process</h3>
<p>The following example places the current supplementary group IDs of the calling process into the <i>group</i> array.</p>
 <pre>#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
...
gid_t *group;
int nogroups;
long ngroups_max;</pre>
<pre>ngroups_max = sysconf(_SC_NGROUPS_MAX) + 1;
group = (gid_t *)malloc(ngroups_max *sizeof(gid_t));</pre>
<pre>ngroups = getgroups(ngroups_max, group);</pre> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The related function <i>setgroups</i>() is a privileged operation and therefore is not covered by this volume of POSIX.1‐2017.</p>
<p>As implied by the definition of supplementary groups, the effective group ID may appear in the array returned by <i>getgroups</i>() or it may be returned only by <i>getegid</i>(). Duplication may exist, but the application needs to call <i>getegid</i>() to be sure of getting all of the information. Various implementation variations and administrative sequences cause the set of groups appearing in the result of <i>getgroups</i>() to vary in order and as to whether the effective group ID is included, even when the set of groups is the same (in the mathematical sense of ``set''). (The history of a process and its parents could affect the details of the result.)</p>
<p>Application developers should note that {NGROUPS_MAX} is not necessarily a constant on all implementations.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>getegid</i>()</i>, <i><i>setgid</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
