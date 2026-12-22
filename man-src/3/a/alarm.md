---
title: "alarm(3)"
name: "alarm"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alarm/"
description: "alarm – schedule an alarm signal"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>alarm – schedule an alarm signal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
unsigned alarm(unsigned seconds);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>alarm</i>() function shall cause the system to generate a SIGALRM signal for the process after the number of realtime seconds specified by <i>seconds</i> have elapsed. Processor scheduling delays may prevent the process from handling the signal as soon as it is generated.</p>
<p>If <i>seconds</i> is 0, a pending alarm request, if any, is canceled.</p>
<p>Alarm requests are not stacked; only one SIGALRM generation can be scheduled in this manner. If the SIGALRM signal has not yet been generated, the call shall result in rescheduling the time at which the SIGALRM signal is generated.</p>
<p>Interactions between <i>alarm</i>() and <i>setitimer</i>() are unspecified.</p> <h2>RETURN VALUE</h2>
<p>If there is a previous <i>alarm</i>() request with time remaining, <i>alarm</i>() shall return a non-zero value that is the number of seconds until the previous request would have generated a SIGALRM signal. Otherwise, <i>alarm</i>() shall return 0.</p> <h2>ERRORS</h2>
<p>The <i>alarm</i>() function is always successful, and no return value is reserved to indicate an error.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>The <i>fork</i>() function clears pending alarms in the child process. A new process image created by one of the <i>exec</i> functions inherits the time left to an alarm signal in the image of the old process.</p>
<p>Application developers should note that the type of the argument <i>seconds</i> and the return value of <i>alarm</i>() is <b>unsigned</b>. That means that a Strictly Conforming POSIX System Interfaces Application cannot pass a value greater than the minimum guaranteed value for {UINT_MAX}, which the ISO C standard sets as 65535, and any application passing a larger value is restricting its portability. A different type was considered, but historical implementations, including those with a 16-bit <b>int</b> type, consistently use either <b>unsigned</b> or <b>int</b>.</p>
<p>Application developers should be aware of possible interactions when the same process uses both the <i>alarm</i>() and <i>sleep</i>() functions.</p> <h2>RATIONALE</h2>
<p>Many historical implementations (including Version 7 and System V) allow an alarm to occur up to a second early. Other implementations allow alarms up to half a second or one clock tick early or do not allow them to occur early at all. The latter is considered most appropriate, since it gives the most predictable behavior, especially since the signal can always be delayed for an indefinite amount of time due to scheduling. Applications can thus choose the <i>seconds</i> argument as the minimum amount of time they wish to have elapse before the signal.</p>
<p>The term ``realtime'' here and elsewhere (<i>sleep</i>(), <i>times</i>()) is intended to mean ``wall clock'' time as common English usage, and has nothing to do with ``realtime operating systems''. It is in contrast to <i>virtual time</i>, which could be misinterpreted if just <i>time</i> were used.</p>
<p>In some implementations, including 4.3 BSD, very large values of the <i>seconds</i> argument are silently rounded down to an implementation-specific maximum value. This maximum is large enough (to the order of several months) that the effect is not noticeable.</p>
<p>There were two possible choices for alarm generation in multi-threaded applications: generation for the calling thread or generation for the process. The first option would not have been particularly useful since the alarm state is maintained on a per-process basis and the alarm that is established by the last invocation of <i>alarm</i>() is the only one that would be active.</p>
<p>Furthermore, allowing generation of an asynchronous signal for a thread would have introduced an exception to the overall signal model. This requires a compelling reason in order to be justified.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>alarm</i>()</i>, <i><i>exec</i></i>, <i><i>fork</i>()</i>, <i><i>getitimer</i>()</i>, <i><i>pause</i>()</i>, <i><i>sigaction</i>()</i>, <i><i>sleep</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;signal.h&gt;</b></i>, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
