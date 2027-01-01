---
title: "pmOpenLog(3)"
name: "pmopenlog"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmopenlog/"
description: "pmOpenLog – create a log file for diagnostics and debug output"
---

<p><b>pmOpenLog</b> - create a log file for diagnostics and debug output</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>FILE *pmOpenLog(const char *<i>progname</i>, <br/> const char *<i>logname</i>, FILE *<i>oldstream</i>, int *<i>status</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmOpenLog</b> reassigns the standard I/O stream <i>oldstream</i> (normally <b>stderr</b>) to be associated with the file <i>logname</i>.</p>
<p>If <i>logname</i> is not <b>&quot;-&quot;</b> and the file already exists, it will be renamed to <i>logname</i><b>.prev</b> else removed. Due to permissions restrictions, the rename or removal may not succeed, but in the common use cases <i>logname</i><b>.prev</b> remains with the contents of the previous version of <i>logname</i>. Then <i>logname</i> is recreated if possible (to ensure correct ownership and permissions from the caller to <b>pmOpenLog</b>).</p>
<p>As a special case, if <i>logname</i> is &quot;<b>-</b>&quot; then no renaming, removal or reopening is performed and the function simply sets <i>status</i> to <b>1</b> and returns <i>oldstream</i>. This is useful when the caller wants diagnostics on <i>oldstream</i> stream (normally <b>stderr</b>) rather than a file, e.g. <b>pmlogger -l-</b> or <b>pmcd -f -l-</b>. Logging to <b>stderr</b> is also useful for PMDAs in a containerized environment where it is beneficial for all PMDA logs to be written to <b>pmcd</b>'s <b>stderr</b> stream (and thus to a single destination), whether that is a file such as <b>pmcd.log</b> or the original stream inherited from the shell.</p>
<p>On return, the function value is the standard I/O stream, possibly replacing <i>oldstream</i>. In the event of an error, the return value will be <i>oldstream</i> unchanged and <i>status</i> will be <b>0</b>.</p>
<p>For success, <i>status</i> is <b>1</b>, and a standard preamble is written to <i>logname</i> <b>Log for </b><i>progname</i><b> on </b><i>hostname</i><b> started </b><i>date and time</i><b></b> <br/> and an <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) handler is installed to write the postscript message to <i>logname</i> <b>Log finished </b><i>date and time</i><b></b> <br/> when the processes exits.</p>
<p><i>progname</i> is only used to annotate messages.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) and <b><a href="/docs/linux/man/3-freopen/">freopen</a></b>(3).</p>
