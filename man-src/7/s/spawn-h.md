---
title: "spawn.h(7)"
name: "spawn-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-spawn-h/"
description: "spawn.h – spawn (ADVANCED REALTIME)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>spawn.h – spawn (<b>ADVANCED REALTIME</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;spawn.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;spawn.h&gt;</i> header shall define the <b>posix_spawnattr_t</b> and <b>posix_spawn_file_actions_t</b> types used in performing spawn operations.</p>
<p>The <i>&lt;spawn.h&gt;</i> header shall define the <b>mode_t</b> and <b>pid_t</b> types as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The <i>&lt;spawn.h&gt;</i> header shall define the <b>sigset_t</b> type as described in <i>&lt;signal.h&gt;</i>.</p>
<p>The tag <b>sched_param</b> shall be declared as naming an incomplete structure type, the contents of which are described in the <i>&lt;sched.h&gt;</i> header.</p>
<p>The <i>&lt;spawn.h&gt;</i> header shall define the following symbolic constants for use as the flags that may be set in a <b>posix_spawnattr_t</b> object using the <i>posix_spawnattr_setflags</i>() function:</p>

<pre>POSIX_SPAWN_RESETIDS
POSIX_SPAWN_SETPGROUP
POSIX_SPAWN_SETSCHEDPARAM
POSIX_SPAWN_SETSCHEDULER
POSIX_SPAWN_SETSIGDEF
POSIX_SPAWN_SETSIGMASK</pre>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int   posix_spawn(pid_t *restrict, const char *restrict,
          const posix_spawn_file_actions_t *,
          const posix_spawnattr_t *restrict, char *const [restrict],
          char *const [restrict]);
int   posix_spawn_file_actions_addclose(posix_spawn_file_actions_t *,
          int);
int   posix_spawn_file_actions_adddup2(posix_spawn_file_actions_t *,
          int, int);
int   posix_spawn_file_actions_addopen(posix_spawn_file_actions_t *restrict,
          int, const char *restrict, int, mode_t);
int   posix_spawn_file_actions_destroy(posix_spawn_file_actions_t *);
int   posix_spawn_file_actions_init(posix_spawn_file_actions_t *);
int   posix_spawnattr_destroy(posix_spawnattr_t *);
int   posix_spawnattr_getflags(const posix_spawnattr_t *restrict,
          short *restrict);
int   posix_spawnattr_getpgroup(const posix_spawnattr_t *restrict,
          pid_t *restrict);
int   posix_spawnattr_getschedparam(const posix_spawnattr_t *restrict,
          struct sched_param *restrict);
int   posix_spawnattr_getschedpolicy(const posix_spawnattr_t *restrict,
          int *restrict);
int   posix_spawnattr_getsigdefault(const posix_spawnattr_t *restrict,
          sigset_t *restrict);
int   posix_spawnattr_getsigmask(const posix_spawnattr_t *restrict,
          sigset_t *restrict);
int   posix_spawnattr_init(posix_spawnattr_t *);
int   posix_spawnattr_setflags(posix_spawnattr_t *, short);
int   posix_spawnattr_setpgroup(posix_spawnattr_t *, pid_t);
int   posix_spawnattr_setschedparam(posix_spawnattr_t *restrict,
          const struct sched_param *restrict);
int   posix_spawnattr_setschedpolicy(posix_spawnattr_t *, int);
int   posix_spawnattr_setsigdefault(posix_spawnattr_t *restrict,
          const sigset_t *restrict);
int   posix_spawnattr_setsigmask(posix_spawnattr_t *restrict,
          const sigset_t *restrict);
int   posix_spawnp(pid_t *restrict, const char *restrict,
          const posix_spawn_file_actions_t *,
          const posix_spawnattr_t *restrict,
          char *const [restrict], char *const [restrict]);</pre> <p>Inclusion of the <i>&lt;spawn.h&gt;</i> header may make visible symbols defined in the <i>&lt;sched.h&gt;</i> and <i>&lt;signal.h&gt;</i> headers.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sched.h&gt;</b></i>, <i><b>&lt;semaphore.h&gt;</b></i>, <i><b>&lt;signal.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>posix_spawn</i>()</i>, <i><i>posix_spawn_file_actions_addclose</i>()</i>, <i><i>posix_spawn_file_actions_adddup2</i>()</i>, <i><i>posix_spawn_file_actions_destroy</i>()</i>, <i><i>posix_spawnattr_destroy</i>()</i>, <i><i>posix_spawnattr_getflags</i>()</i>, <i><i>posix_spawnattr_getpgroup</i>()</i>, <i><i>posix_spawnattr_getschedparam</i>()</i>, <i><i>posix_spawnattr_getschedpolicy</i>()</i>, <i><i>posix_spawnattr_getsigdefault</i>()</i>, <i><i>posix_spawnattr_getsigmask</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
