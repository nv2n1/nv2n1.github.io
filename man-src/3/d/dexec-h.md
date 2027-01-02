---
title: "dexec.h(3)"
name: "dexec-h"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dexec-h/"
description: "dexec.h – Contains a robust API for running sub processes with STDOUT and STDERR redirected to syslog."
---

<p>dexec.h – Contains a robust API for running sub processes with STDOUT and STDERR redirected to syslog.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdarg.h&gt;</code></pre><h3>Macros</h3><pre><code>#define DAEMON_EXEC_AVAILABLE 1
This variable is defined to 1 iff daemon_exec() is supported. #define DAEMON_GCC_SENTINEL
A macro for making use of GCCs printf compilation warnings. #define DAEMON_EXECV_AVAILABLE 1
This variable is defined to 1 iff daemon_execv() is supported.</code></pre><h3>Functions</h3><p>int daemon_exec (const char *dir, int *ret, const char *prog,...) DAEMON_GCC_SENTINEL Run the specified executable with the specified arguments in the specified directory and return the return value of the program in the specified pointer. int daemon_execv (const char *dir, int *ret, const char *prog, va_list ap) The same as daemon_exec, but without variadic arguments.</p><h2>Detailed Description</h2>
<p>Contains a robust API for running sub processes with STDOUT and STDERR redirected to syslog.</p>

<p>Definition in file <b>dexec.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define DAEMON_EXEC_AVAILABLE 1</h3>
<p>This variable is defined to 1 iff <b>daemon_exec()</b> is supported.</p>
<p><b>Since</b></p>
<p>0.4</p>
<p><b>See also</b></p>
<p><b>daemon_exec()</b></p>
<p>Definition at line <b>39</b> of file <b>dexec.h</b>.</p> <h3>#define DAEMON_EXECV_AVAILABLE 1</h3>
<p>This variable is defined to 1 iff <b>daemon_execv()</b> is supported.</p>
<p><b>Since</b></p>
<p>0.11</p>
<p><b>See also</b></p>
<p><b>daemon_execv()</b></p>
<p>Definition at line <b>68</b> of file <b>dexec.h</b>.</p> <h3>#define DAEMON_GCC_SENTINEL</h3>
<p>A macro for making use of GCCs printf compilation warnings.</p>
<p>Definition at line <b>45</b> of file <b>dexec.h</b>.</p>
<p>Referenced by <b>daemon_exec()</b>.</p> <h2>Function Documentation</h2> <h3>int daemon_exec (const char * dir, int * ret, const char * prog, ...)</h3>
<p>Run the specified executable with the specified arguments in the specified directory and return the return value of the program in the specified pointer. The calling process is blocked until the child finishes and all child output (either STDOUT or STDIN) has been written to syslog. Running this function requires that daemon_signal() has been called with SIGCHLD as argument.</p>

<p><b>Parameters</b></p>
<p><i>dir</i> Working directory for the process.
<br/>
<i>ret</i> A pointer to an integer to write the return value of the program to.
<br/>
<i>prog</i> The path to the executable
<br/>
<i>...</i> The arguments to be passed to the program, followed by a (char *) NULL</p>
<p><b>Returns</b></p>
<p>Nonzero on failure, zero on success</p>
<p><b>Since</b></p>
<p>0.4</p>
<p><b>See also</b></p>
<p><b>DAEMON_EXEC_AVAILABLE</b></p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p>
<p>References <b>DAEMON_GCC_SENTINEL</b>.</p> <h3>int daemon_execv (const char * dir, int * ret, const char * prog, va_list ap)</h3>
<p>The same as daemon_exec, but without variadic arguments.</p>
<p><b>Since</b></p>
<p>0.11</p>
<p><b>See also</b></p>
<p><b>DAEMON_EXECV_AVAILABLE</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libdaemon from the source code.</p>
