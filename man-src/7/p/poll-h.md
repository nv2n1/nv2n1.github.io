---
title: "poll.h(7)"
name: "poll-h"
section: "7"
letter: "p"
url: "/docs/linux/man/7-poll-h/"
description: "poll.h – definitions for the poll() function"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>poll.h – definitions for the poll() function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;poll.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;poll.h&gt;</i> header shall define the <b>pollfd</b> structure, which shall include at least the following members:</p>
 <pre>int    fd       The following descriptor being polled.
short  events   The input event flags (see below).
short  revents  The output event flags (see below).</pre> <p>The <i>&lt;poll.h&gt;</i> header shall define the following type through <b>typedef</b>:</p>
<dl> 
<dt><b>nfds_t</b></dt> 
<dd>An unsigned integer type used for the number of file descriptors.</dd>
</dl>
<p>The implementation shall support one or more programming environments in which the width of <b>nfds_t</b> is no greater than the width of type <b>long</b>. The names of these programming environments can be obtained using the <i>confstr</i>() function or the <i>getconf</i> utility.</p>
<p>The <i>&lt;poll.h&gt;</i> header shall define the following symbolic constants, zero or more of which may be OR'ed together to form the <i>events</i> or <i>revents</i> members in the <b>pollfd</b> structure:</p>
<dl> 
<dt>POLLIN</dt> 
<dd>Data other than high-priority data may be read without blocking.</dd> 
<dt>POLLRDNORM</dt> 
<dd>Normal data may be read without blocking.</dd> 
<dt>POLLRDBAND</dt> 
<dd>Priority data may be read without blocking.</dd> 
<dt>POLLPRI</dt> 
<dd>High priority data may be read without blocking.</dd> 
<dt>POLLOUT</dt> 
<dd>Normal data may be written without blocking.</dd> 
<dt>POLLWRNORM</dt> 
<dd>Equivalent to POLLOUT.</dd> 
<dt>POLLWRBAND</dt> 
<dd>Priority data may be written.</dd> 
<dt>POLLERR</dt> 
<dd>An error has occurred (<i>revents</i> only).</dd> 
<dt>POLLHUP</dt> 
<dd>Device has been disconnected (<i>revents</i> only).</dd> 
<dt>POLLNVAL</dt> 
<dd>Invalid <i>fd</i> member (<i>revents</i> only).</dd>
</dl>
<p>The significance and semantics of normal, priority, and high-priority data are file and device-specific.</p>
<p>The following shall be declared as a function and may also be defined as a macro. A function prototype shall be provided.</p>
 <pre>int   poll(struct pollfd [], nfds_t, int);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>confstr</i>()</i>, <i><i>poll</i>()</i></p>
<p>The Shell and Utilities volume of POSIX.1‐2017, <i><i>getconf</i></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
