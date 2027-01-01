---
title: "__pmProcessPipeClose(3)"
name: "__pmprocesspipeclose"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmprocesspipeclose/"
description: "__pmProcessPipe, __pmProcessPipeClose – support for process execution at the end of a pipe"
---

<p><b>__pmProcessPipe</b>, <b>__pmProcessPipeClose</b> - support for process execution at the end of a pipe</p> <h2>C SYNOPSIS</h2>
<p><b>#include &quot;pmapi.h&quot;</b> <br/> #include &quot;libpcp.h&quot;</p>
<p>int __pmProcessPipe(__pmExecCtl_t **<i>handle</i>, <br/> const char *<i>type</i>, int <i>toss</i>, FILE **<i>fp</i>); <br/> <br/> int __pmProcessPipeClose(FILE *<i>fp</i>);</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>Within the libraries and applications of the Performance Co-Pilot (PCP) these routines are provide a convenient and safe alternative to <b><a href="/docs/linux/man/3-popen/">popen</a></b>(3) and <b><a href="/docs/linux/man/3-pclose/">pclose</a></b>(3) for executing commands in a separate process that is connected to the caller by a pipe.</p>
<p>Setting up the command and arguments is fully documented in <b>__pmProcessAddArg</b>(3) and is identical to the procedure used to setup <b>__pmProcessExec</b>(3).</p>
<p>Once all the command name and arguments have been registered calling <b>__pmProcessPipe</b> uses a <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and <b>execvp</b>(2) sequence to execute the command.</p>
<p>The <i>type</i> argument needs to be <b>``r''</b> to read from the pipe, else <b>``w''</b> to write to the pipe.</p>
<p>The argument <i>toss</i> may be used to assign some or all of the standard I/O streams for the command to <i>/dev/null</i> - specifically <i>toss</i> is either <b>PM_EXEC_TOSS_NONE</b> to keep all I/O streams the same as the parent process, else the bit-wise or of <b>PM_EXEC_TOSS_STDIN</b> and/or <b>PM_EXEC_TOSS_STDOUT</b> and/or <b>PM_EXEC_TOSS_STDERR</b> to reassign <b>stdin</b>, <b>stdout</b> and <b>stderr</b> respectively. <b>PM_EXEC_TOSS_ALL</b> is a convenience macro equivalent to <b>PM_EXEC_TOSS_STDIN | PM_EXEC_TOSS_STDOUT | PM_EXEC_TOSS_STDERR</b>.</p>
<p>Obviously some combinations of argument values make no sense, e.g. <i>type</i> equal to <b>``r''</b> and <b>PM_EXEC_TOSS_STDOUT</b> set in <i>toss</i> or <i>type</i> equal to <b>``w''</b> and <b>PM_EXEC_TOSS_STDIN</b> set in <i>type</i>.</p>
<p><b>__pmProcessPipe</b> returns a standard I/O stream for the pipe via the <i>fp</i> argument.</p>
<p>Once the caller determines all the work has been done, <b>__pmProcessPipeClose</b> should be called.</p>
<p>Nested calling of <b>__pmProcessExec</b>(3) and/or <b>__pmProcessPipe</b> is not allowed. Once <b>__pmProcessAddArg</b>(3) is called with <i>handle</i> set to <b>NULL</b> to start the registration and execution sequence any attempt to start a second registration sequence will be blocked until the first one is completed by calling <b>__pmProcessExec</b>(3) or <b>__pmProcessPipe</b>.</p>
<p><b>__pmProcessPipe</b> will release any storage allocations prior to return, so there is no need for the caller to worry about memory leaks.</p> <h2>DIAGNOSTICS</h2>
<p>If successful <b>__pmProcessPipe</b> returns 0. Other conditions are rare (e.g. memory allocation failure) and are indicated by a return value that can be decoded using <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3).</p>
<p>The return status from <b>__pmProcessPipeClose</b> is a little more complicated. If the command completes with an exit status of 0, the return value is 0. Return values less than 0 indicate a more serious error and the value can be decoded using <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3). If the command was executed, but did not exit with status of 0 then the return value is an encoding of the <b><a href="/docs/linux/man/2-waitpid/">waitpid</a></b>(2) status as follows: 2000 if something unknown went wrong, else if 1000 + signal number of the command was killed or stopped by a signal, else the exit status of the command.</p> <h2>SEE ALSO</h2>
<p><b>execvp</b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b>pclose</b>(2), <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2), <b>popen</b>(2), <b>__pmProcessAddArg</b>(3), <b>__pmProcessExec</b>(3) and <b><a href="/docs/linux/man/3-waitpid/">waitpid</a></b>(3).</p>
