---
title: "posix_spawn_file_actions_destroy(3)"
name: "posix_spawn_file_actions_destroy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_spawn_file_actions_destroy/"
description: "posix_spawn_file_actions_destroy, posix_spawn_file_actions_init – destroy and initialize spawn file actions object (ADVANCED REALTIME)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_spawn_file_actions_destroy, posix_spawn_file_actions_init – destroy and initialize spawn file actions object (<b>ADVANCED REALTIME</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;spawn.h&gt;
int posix_spawn_file_actions_destroy(posix_spawn_file_actions_t
    *file_actions);
int posix_spawn_file_actions_init(posix_spawn_file_actions_t
    *file_actions);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_spawn_file_actions_destroy</i>() function shall destroy the object referenced by <i>file_actions</i>; the object becomes, in effect, uninitialized. An implementation may cause <i>posix_spawn_file_actions_destroy</i>() to set the object referenced by <i>file_actions</i> to an invalid value. A destroyed spawn file actions object can be reinitialized using <i>posix_spawn_file_actions_init</i>(); the results of otherwise referencing the object after it has been destroyed are undefined.</p>
<p>The <i>posix_spawn_file_actions_init</i>() function shall initialize the object referenced by <i>file_actions</i> to contain no file actions for <i>posix_spawn</i>() or <i>posix_spawnp</i>() to perform.</p>
<p>A spawn file actions object is as defined in <i><i>posix_spawn_file_actions_addclose</i>()</i>.</p>
<p>The effect of initializing an already initialized spawn file actions object is undefined.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return zero; otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>posix_spawn_file_actions_init</i>() function shall fail if:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory exists to initialize the spawn file actions object.</dd>
</dl>
<p>The <i>posix_spawn_file_actions_destroy</i>() function may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified by <i>file_actions</i> is invalid.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>These functions are part of the Spawn option and need not be provided on all implementations.</p> <h2>RATIONALE</h2>
<p>Refer to the RATIONALE section in <i><i>posix_spawn_file_actions_addclose</i>()</i>.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>posix_spawn</i>()</i>, <i><i>posix_spawn_file_actions_addclose</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;spawn.h&gt;</b></i> <br/>
</p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
