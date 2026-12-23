---
title: "sys_un.h(7)"
name: "sys_un-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sys_un-h/"
description: "sys/un.h – definitions for UNIX domain sockets"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sys/un.h – definitions for UNIX domain sockets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/un.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;sys/un.h&gt;</i> header shall define the <b>sockaddr_un</b> structure, which shall include at least the following members:</p>
 <pre>sa_family_t  sun_family  Address family.
char         sun_path[]  Socket pathname.</pre> <p>The <b>sockaddr_un</b> structure is used to store addresses for UNIX domain sockets. Pointers to this type shall be cast by applications to <b>struct sockaddr *</b> for use with socket functions.</p>
<p>The <i>&lt;sys/un.h&gt;</i> header shall define the <b>sa_family_t</b> type as described in <i>&lt;sys/socket.h&gt;</i>.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>The size of <i>sun_path</i> has intentionally been left undefined. This is because different implementations use different sizes. For example, 4.3 BSD uses a size of 108, and 4.4 BSD uses a size of 104. Since most implementations originate from BSD versions, the size is typically in the range 92 to 108.</p>
<p>Applications should not assume a particular length for <i>sun_path</i> or assume that it can hold {_POSIX_PATH_MAX} bytes (256).</p>
<p>Although applications are required to initialize all members (including any non-standard ones) of a <b>sockaddr_in6</b> structure (see <i><b>&lt;netinet_in.h&gt;</b></i>), the same is not required for the <b>sockaddr_un</b> structure, since historically many applications only initialized the standard members. Despite this, applications are encouraged to initialize <b>sockaddr_un</b> structures in a manner similar to the required initialization of <b>sockaddr_in6</b> structures.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;netinet_in.h&gt;</b></i>, <i><b>&lt;sys_socket.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>bind</i>()</i>, <i><i>socket</i>()</i>, <i><i>socketpair</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
