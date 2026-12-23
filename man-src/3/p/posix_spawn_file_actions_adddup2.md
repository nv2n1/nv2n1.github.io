---
title: "posix_spawn_file_actions_adddup2(3)"
name: "posix_spawn_file_actions_adddup2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_spawn_file_actions_adddup2/"
description: "posix_spawn_file_actions_adddup2 – add dup2 action to spawn file actions object (ADVANCED REALTIME)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_spawn_file_actions_adddup2 – add dup2 action to spawn file actions object (<b>ADVANCED REALTIME</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;spawn.h&gt;
int posix_spawn_file_actions_adddup2(posix_spawn_file_actions_t
    *file_actions, int fildes, int newfildes);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_spawn_file_actions_adddup2</i>() function shall add a <i>dup2</i>() action to the object referenced by <i>file_actions</i> that shall cause the file descriptor <i>fildes</i> to be duplicated as <i>newfildes</i> (as if <i>dup2</i>(<i>fildes</i>, <i>newfildes</i>) had been called) when a new process is spawned using this file actions object.</p>
<p>A spawn file actions object is as defined in <i><i>posix_spawn_file_actions_addclose</i>()</i>.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the <i>posix_spawn_file_actions_adddup2</i>() function shall return zero; otherwise, an error number shall be returned to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>posix_spawn_file_actions_adddup2</i>() function shall fail if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The value specified by <i>fildes</i> or <i>newfildes</i> is negative or greater than or equal to {OPEN_MAX}.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory exists to add to the spawn file actions object.</dd>
</dl>
<p>The <i>posix_spawn_file_actions_adddup2</i>() function may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified by <i>file_actions</i> is invalid.</dd>
</dl>
<p>It shall not be considered an error for the <i>fildes</i> argument passed to the <i>posix_spawn_file_actions_adddup2</i>() function to specify a file descriptor for which the specified operation could not be performed at the time of the call. Any such error will be detected when the associated file actions object is later used during a <i>posix_spawn</i>() or <i>posix_spawnp</i>() operation.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>The <i>posix_spawn_file_actions_adddup2</i>() function is part of the Spawn option and need not be provided on all implementations.</p>
<p>Implementations may use file descriptors that must be inherited into child processes for the child process to remain conforming, such as for message catalog or tracing purposes. Therefore, an application that calls <i>posix_spawn_file_actions_adddup2</i>() with an arbitrary integer for <i>newfildes</i> risks non-conforming behavior, and this function can only portably be used to overwrite file descriptor values that the application has obtained through explicit actions, or for the three file descriptors corresponding to the standard file streams. In order to avoid a race condition of leaking an unintended file descriptor into a child process, an application should consider opening all file descriptors with the FD_CLOEXEC bit set unless the file descriptor is intended to be inherited across <i>exec</i>.</p> <h2>RATIONALE</h2>
<p>Refer to the RATIONALE section in <i><i>posix_spawn_file_actions_addclose</i>()</i>.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>dup</i>()</i>, <i><i>posix_spawn</i>()</i>, <i><i>posix_spawn_file_actions_addclose</i>()</i>, <i><i>posix_spawn_file_actions_destroy</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;spawn.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
