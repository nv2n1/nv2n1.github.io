---
title: "sched.h(7)"
name: "sched-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sched-h/"
description: "sched.h – execution scheduling"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sched.h – execution scheduling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sched.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;sched.h&gt;</i> header shall define the <b>pid_t</b> type as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The <i>&lt;sched.h&gt;</i> header shall define the <b>time_t</b> type as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The <i>&lt;sched.h&gt;</i> header shall define the <b>timespec</b> structure as described in <i>&lt;time.h&gt;</i>.</p>
<p>The <i>&lt;sched.h&gt;</i> header shall define the <b>sched_param</b> structure, which shall include the scheduling parameters required for implementation of each supported scheduling policy. This structure shall include at least the following member:</p>
 <pre>int       sched_priority        Process or thread execution scheduling priority.</pre> <p>The <b>sched_param</b> structure defined in <i>&lt;sched.h&gt;</i> shall include the following members in addition to those specified above:</p>
 <pre>int             sched_ss_low_priority Low scheduling priority for
                                      sporadic server.
struct timespec sched_ss_repl_period  Replenishment period for
                                      sporadic server.
struct timespec sched_ss_init_budget  Initial budget for sporadic server.
int             sched_ss_max_repl     Maximum pending replenishments for
                                      sporadic server.</pre> <p>Each process or thread is controlled by an associated scheduling policy and priority. Associated with each policy is a priority range. Each policy definition specifies the minimum priority range for that policy. The priority ranges for each policy may overlap the priority ranges of other policies.</p>
<p>Four scheduling policies are defined; others may be defined by the implementation. The four standard policies are indicated by the values of the following symbolic constants:</p>
<dl> 
<dt>SCHED_FIFO</dt> 
<dd>First in-first out (FIFO) scheduling policy.</dd> 
<dt>SCHED_RR</dt> 
<dd>Round robin scheduling policy.</dd> 
<dt>SCHED_SPORADIC</dt> 
<dd>Sporadic server scheduling policy.</dd> 
<dt>SCHED_OTHER</dt> 
<dd>Another scheduling policy.</dd>
</dl>
<p>The values of these constants are distinct.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int    sched_get_priority_max(int);
int    sched_get_priority_min(int);
int    sched_getparam(pid_t, struct sched_param *);
int    sched_getscheduler(pid_t);
int    sched_rr_get_interval(pid_t, struct timespec *);
int    sched_setparam(pid_t, const struct sched_param *);
int    sched_setscheduler(pid_t, int, const struct sched_param *);
int    sched_yield(void);</pre> <p>Inclusion of the <i>&lt;sched.h&gt;</i> header may make visible all symbols from the <i>&lt;time.h&gt;</i> header.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;time.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>sched_get_priority_max</i>()</i>, <i><i>sched_getparam</i>()</i>, <i><i>sched_getscheduler</i>()</i>, <i><i>sched_rr_get_interval</i>()</i>, <i><i>sched_setparam</i>()</i>, <i><i>sched_setscheduler</i>()</i>, <i><i>sched_yield</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
