---
title: "pmNotifyErr(3)"
name: "pmnotifyerr"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmnotifyerr/"
description: "pmNotifyErr, pmSyslog – standard handling of error messages"
---

<p><b>pmNotifyErr</b>, <b>pmSyslog</b> - standard handling of error messages</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>void pmNotifyErr(int <i>priority</i>, const char *<i>message</i>, ...); <br/> void pmSyslog(int <i>onoff</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>These routines provide standard handling for error messages from within the internals of Performance Co-Pilot (PCP) daemons and Performance Metric Domain Agents (PMDAs).</p>
<p><b>pmNotifyErr</b> is a <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) style function that will format <i>message</i> (and any subsequent arguments) with a prefix that includes the current date and time from <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3), the name of the application from <b>pmGetProgname</b>(3), the process's id from <b><a href="/docs/linux/man/2-getpid/">getpid</a></b>(2) and the <i>priority</i>.</p>
<p><i>priority</i> should be one of the level <b>LOG_</b> macros defined for <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3). Most typically this would be <b>LOG_INFO</b>, <b>LOG_WARNING</b> or <b>LOG_ERR</b>.</p>
<p><b>pmNotifyErr</b> writes to standard error, which for daemons and PMDAs has most likely been redirected to a log file using <b>pmOpenLog</b>(3). Additionally <i>message</i> (and any subsequent arguments) may be sent forwarded to <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) if <b>pmSyslog</b> has previously been called with <i>onoff</i> having a non-zero value.</p>
<p>Forwarding to <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) can be disabled at any time by calling <b>pmSyslog</b> with <i>onoff</i> having a zero value, and this is the starting state for each PCP application.</p>
<p>In the style of <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) <i>message</i> need not include a terminating newline character (one will be added if required).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getpid/">getpid</a></b>(2), <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b>pmGetProgname</b>(3), <b>pmOpenLog</b>(3), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) and <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3).</p>
