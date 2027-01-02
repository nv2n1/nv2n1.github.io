---
title: "dfork.h(3)"
name: "dfork-h"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dfork-h/"
description: "dfork.h – Contains an API for doing a daemonizing fork()."
---

<p>dfork.h – Contains an API for doing a daemonizing fork().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;</code></pre><h3>Macros</h3><pre><code>#define DAEMON_CLOSE_ALL_AVAILABLE 1
This variable is defined to 1 iff daemon_close_all() and daemon_close_allv() are supported. #define DAEMON_UNBLOCK_SIGS_AVAILABLE 1
This variable is defined to 1 iff daemon_unblock_sigs() and daemon_unblock_sigsv() are supported. #define DAEMON_RESET_SIGS_AVAILABLE 1
This variable is defined to 1 iff daemon_reset_sigs() and daemon_reset_sigsv() are supported.</code></pre><h3>Functions</h3><p>pid_t daemon_fork (void) Does a daemonizing fork(). int daemon_retval_init (void) Allocate and initialize resources required by the daemon_retval_xxx() functions. void daemon_retval_done (void) Frees the resources allocated by daemon_retval_init(). int daemon_retval_wait (int timeout) Return the value sent by the child via the daemon_retval_send() function, but wait only the specified number of seconds before timing out and returning a negative number. int daemon_retval_send (int s) Send the specified integer to the parent process. int daemon_close_all (int except_fd,...) Close all file descriptors except those passed. int daemon_close_allv (const int except_fds[]) Same as daemon_close_all but takes an array of fds, terminated by -1. int daemon_unblock_sigs (int except,...) Unblock all signals except those passed. int daemon_unblock_sigsv (const int except[]) Same as daemon_unblock_sigs() but takes an array of signals, terminated by -1. int daemon_reset_sigs (int except,...) Reset all signal handlers except those passed. int daemon_reset_sigsv (const int except[]) Same as daemon_reset_sigs() but takes an array of signals, terminated by -1.</p><h2>Detailed Description</h2>
<p>Contains an API for doing a daemonizing fork().</p>
<p>You may daemonize by calling <b>daemon_fork()</b>, a function similar to the plain fork(). If you want to return a return value of the initialization procedure of the child from the parent, you may use the daemon_retval_xxx() functions.</p>
<p>Definition in file <b>dfork.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define DAEMON_CLOSE_ALL_AVAILABLE 1</h3>
<p>This variable is defined to 1 iff <b>daemon_close_all()</b> and <b>daemon_close_allv()</b> are supported.</p>
<p><b>Since</b></p>
<p>0.11</p>
<p><b>See also</b></p>
<p><b>daemon_close_all()</b>, <b>daemon_close_allv()</b></p>
<p>Definition at line <b>106</b> of file <b>dfork.h</b>.</p> <h3>#define DAEMON_RESET_SIGS_AVAILABLE 1</h3>
<p>This variable is defined to 1 iff <b>daemon_reset_sigs()</b> and <b>daemon_reset_sigsv()</b> are supported.</p>
<p><b>Since</b></p>
<p>0.13</p>
<p><b>See also</b></p>
<p><b>daemon_reset_sigs()</b>, <b>daemon_reset_sigsv()</b></p>
<p>Definition at line <b>142</b> of file <b>dfork.h</b>.</p> <h3>#define DAEMON_UNBLOCK_SIGS_AVAILABLE 1</h3>
<p>This variable is defined to 1 iff <b>daemon_unblock_sigs()</b> and <b>daemon_unblock_sigsv()</b> are supported.</p>
<p><b>Since</b></p>
<p>0.13</p>
<p><b>See also</b></p>
<p><b>daemon_unblock_sigs()</b>, <b>daemon_unblock_sigsv()</b></p>
<p>Definition at line <b>124</b> of file <b>dfork.h</b>.</p> <h2>Function Documentation</h2> <h3>int daemon_close_all (int except_fd, ...)</h3>
<p>Close all file descriptors except those passed. List needs to be terminated by -1. FDs 0, 1, 2 will be kept open anyway.</p>
<p><b>Since</b></p>
<p>0.11</p>
<p><b>See also</b></p>
<p><b>DAEMON_CLOSE_ALL_AVAILABLE</b></p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h3>int daemon_close_allv (const int except_fds[])</h3>
<p>Same as daemon_close_all but takes an array of fds, terminated by -1.</p>
<p><b>Since</b></p>
<p>0.11</p>
<p><b>See also</b></p>
<p><b>DAEMON_CLOSE_ALL_AVAILABLE</b></p> <h3>pid_t daemon_fork (void )</h3>
<p>Does a daemonizing fork(). For the new daemon process STDIN, STDOUT, STDERR are connected to /dev/null, the process is a session leader, the current directory is changed to /, the umask is set to 777.</p>
<p><b>Returns</b></p>
<p>On success, the PID of the child process is returned in the parent's thread of execution, and a 0 is returned in the child's thread of execution. On failure, -1 will be returned in the parent's context, no child process will be created, and errno will be set appropriately.</p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h3>int daemon_reset_sigs (int except, ...)</h3>
<p>Reset all signal handlers except those passed. List needs to be terminated by -1.</p>
<p><b>Since</b></p>
<p>0.13</p>
<p><b>See also</b></p>
<p><b>DAEMON_RESET_SIGS_AVAILABLE</b></p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h3>int daemon_reset_sigsv (const int except[])</h3>
<p>Same as <b>daemon_reset_sigs()</b> but takes an array of signals, terminated by -1.</p>
<p><b>Since</b></p>
<p>0.13</p>
<p><b>See also</b></p>
<p><b>DAEMON_RESET_SIGS_AVAILABLE</b></p> <h3>void daemon_retval_done (void )</h3>
<p>Frees the resources allocated by <b>daemon_retval_init()</b>. This should be called if neither <b>daemon_retval_wait()</b> nor <b>daemon_retval_send()</b> is called in the current process. The resources allocated by <b>daemon_retval_init()</b> should be freed in both parent and daemon process. This may be achieved by using <b>daemon_retval_wait()</b> resp. <b>daemon_retval_send()</b>, or by using <b>daemon_retval_done()</b>.</p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h3>int daemon_retval_init (void )</h3>
<p>Allocate and initialize resources required by the daemon_retval_xxx() functions. These functions allow the child to send a value to the parent after completing its initialisation. Call this in the parent before forking.</p>
<p><b>Returns</b></p>
<p>zero on success, nonzero on failure.</p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h3>int daemon_retval_send (int s)</h3>
<p>Send the specified integer to the parent process. Do not send -1 because this signifies a library error. Should be called just once from the daemon process only. A subsequent call to <b>daemon_retval_done()</b> in the daemon is ignored.</p>
<p><b>Parameters</b></p>
<p><i>s</i> The integer to pass to <b>daemon_retval_wait()</b> in the parent process</p>
<p><b>Returns</b></p>
<p>Zero on success, nonzero on failure.</p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h3>int daemon_retval_wait (int timeout)</h3>
<p>Return the value sent by the child via the <b>daemon_retval_send()</b> function, but wait only the specified number of seconds before timing out and returning a negative number. Should be called just once from the parent process only. A subsequent call to <b>daemon_retval_done()</b> in the parent is ignored.</p>

<p><b>Parameters</b></p>
<p><i>timeout</i> Thetimeout in seconds</p>
<p><b>Returns</b></p>
<p>The integer passed <b>daemon_retval_send()</b> in the daemon process, or -1 on failure.</p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h3>int daemon_unblock_sigs (int except, ...)</h3>
<p>Unblock all signals except those passed. List needs to be terminated by -1.</p>
<p><b>Since</b></p>
<p>0.13</p>
<p><b>See also</b></p>
<p><b>DAEMON_UNBLOCK_SIGS_AVAILABLE</b></p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h3>int daemon_unblock_sigsv (const int except[])</h3>
<p>Same as <b>daemon_unblock_sigs()</b> but takes an array of signals, terminated by -1.</p>
<p><b>Since</b></p>
<p>0.13</p>
<p><b>See also</b></p>
<p><b>DAEMON_UNBLOCK_SIGS_AVAILABLE</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libdaemon from the source code.</p>
