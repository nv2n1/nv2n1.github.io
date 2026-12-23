---
title: "sys_ipc.h(7)"
name: "sys_ipc-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sys_ipc-h/"
description: "sys/ipc.h – XSI interprocess communication access structure"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sys/ipc.h – XSI interprocess communication access structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/ipc.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;sys/ipc.h&gt;</i> header is used by three mechanisms for XSI interprocess communication (IPC): messages, semaphores, and shared memory. All use a common structure type, <b>ipc_perm</b>, to pass information used in determining permission to perform an IPC operation.</p>
<p>The <i>&lt;sys/ipc.h&gt;</i> header shall define the <b>ipc_perm</b> structure, which shall include the following members:</p>
 <pre>uid_t    uid    Owner's user ID.
gid_t    gid    Owner's group ID.
uid_t    cuid   Creator's user ID.
gid_t    cgid   Creator's group ID.
mode_t   mode   Read/write permission.</pre> <p>The <i>&lt;sys/ipc.h&gt;</i> header shall define the <b>uid_t</b>, <b>gid_t</b>, <b>mode_t</b>, and <b>key_t</b> types as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The <i>&lt;sys/ipc.h&gt;</i> header shall define the following symbolic constants.</p>
<p>Mode bits:</p>
<dl> 
<dt>IPC_CREAT</dt> 
<dd>Create entry if key does not exist.</dd> 
<dt>IPC_EXCL</dt> 
<dd>Fail if key exists.</dd> 
<dt>IPC_NOWAIT</dt> 
<dd>Error if request must wait.</dd>
</dl>
<p>Keys:</p>
<dl> 
<dt>IPC_PRIVATE</dt> 
<dd>Private key.</dd>
</dl>
<p>Control commands:</p>
<dl> 
<dt>IPC_RMID</dt> 
<dd>Remove identifier.</dd> 
<dt>IPC_SET</dt> 
<dd>Set options.</dd> 
<dt>IPC_STAT</dt> 
<dd>Get options.</dd>
</dl>
<p>The following shall be declared as a function and may also be defined as a macro. A function prototype shall be provided.</p>
 <pre>key_t  ftok(const char *, int);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>ftok</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
