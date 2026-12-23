---
title: "uname(3)"
name: "uname"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uname/"
description: "uname – get the name of the current system"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>uname – get the name of the current system</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/utsname.h&gt;
int uname(struct utsname *name);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>uname</i>() function shall store information identifying the current system in the structure pointed to by <i>name</i>.</p>
<p>The <i>uname</i>() function uses the <b>utsname</b> structure defined in <i>&lt;sys/utsname.h&gt;</i>.</p>
<p>The <i>uname</i>() function shall return a string naming the current system in the character array <i>sysname</i>. Similarly, <i>nodename</i> shall contain the name of this node within an implementation-defined communications network. The arrays <i>release</i> and <i>version</i> shall further identify the operating system. The array <i>machine</i> shall contain a name that identifies the hardware that the system is running on.</p>
<p>The format of each member is implementation-defined.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, a non-negative value shall be returned. Otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>No errors are defined.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>The inclusion of the <i>nodename</i> member in this structure does not imply that it is sufficient information for interfacing to communications networks.</p> <h2>RATIONALE</h2>
<p>The values of the structure members are not constrained to have any relation to the version of this volume of POSIX.1‐2017 implemented in the operating system. An application should instead depend on _POSIX_VERSION and related constants defined in <i>&lt;unistd.h&gt;</i>.</p>
<p>This volume of POSIX.1‐2017 does not define the sizes of the members of the structure and permits them to be of different sizes, although most implementations define them all to be the same size: eight bytes plus one byte for the string terminator. That size for <i>nodename</i> is not enough for use with many networks.</p>
<p>The <i>uname</i>() function originated in System III, System V, and related implementations, and it does not exist in Version 7 or 4.3 BSD. The values it returns are set at system compile time in those historical implementations.</p>
<p>4.3 BSD has <i>gethostname</i>() and <i>gethostid</i>(), which return a symbolic name and a numeric value, respectively. There are related <i>sethostname</i>() and <i>sethostid</i>() functions that are used to set the values the other two functions return. The former functions are included in this specification, the latter are not.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_utsname.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
