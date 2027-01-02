---
title: "dpid.h(3)"
name: "dpid-h"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpid-h/"
description: "dpid.h – Contains an API for manipulating PID files."
---

<p>dpid.h – Contains an API for manipulating PID files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;</code></pre><h3>Macros</h3><pre><code>#define DAEMON_PID_FILE_KILL_WAIT_AVAILABLE 1
This variable is defined to 1 iff daemon_pid_file_kill_wait() is supported.</code></pre><h3>Typedefs</h3><pre><code>typedef const char *(* daemon_pid_file_proc_t) (void)
Prototype of a function for generating the name of a PID file.</code></pre><h3>Functions</h3><p>const char * daemon_pid_file_proc_default (void) A function for creating a pid file name from daemon_pid_file_ident. int daemon_pid_file_create (void) Creates PID pid file for the current process. int daemon_pid_file_remove (void) Removes the PID file of the current process. pid_t daemon_pid_file_is_running (void) Returns the PID file of a running daemon, if available. int daemon_pid_file_kill (int s) Kills a running daemon, if available. int daemon_pid_file_kill_wait (int s, int m) Similar to daemon_pid_file_kill() but waits until the process died.</p><h3>Variables</h3><p>const char * daemon_pid_file_ident Identification string for the PID file name, only used when daemon_pid_file_proc is set to daemon_pid_file_proc_default(). daemon_pid_file_proc_t daemon_pid_file_proc A function pointer which is used to generate the name of the PID file to manipulate.</p><h2>Detailed Description</h2>
<p>Contains an API for manipulating PID files.</p>

<p>Definition in file <b>dpid.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define DAEMON_PID_FILE_KILL_WAIT_AVAILABLE 1</h3>
<p>This variable is defined to 1 iff <b>daemon_pid_file_kill_wait()</b> is supported.</p>
<p><b>Since</b></p>
<p>0.3</p>
<p><b>See also</b></p>
<p><b>daemon_pid_file_kill_wait()</b></p>
<p>Definition at line <b>82</b> of file <b>dpid.h</b>.</p> <h2>Typedef Documentation</h2> <h3>typedef const char *(* daemon_pid_file_proc_t) (void)</h3>
<p>Prototype of a function for generating the name of a PID file.</p>
<p>Definition at line <b>37</b> of file <b>dpid.h</b>.</p> <h2>Function Documentation</h2> <h3>int daemon_pid_file_create (void )</h3>
<p>Creates PID pid file for the current process.</p>
<p><b>Returns</b></p>
<p>zero on success, nonzero on failure</p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h3>pid_t daemon_pid_file_is_running (void )</h3>
<p>Returns the PID file of a running daemon, if available.</p>
<p><b>Returns</b></p>
<p>The PID or negative on failure</p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h3>int daemon_pid_file_kill (int s)</h3>
<p>Kills a running daemon, if available.</p>
<p><b>Parameters</b></p>
<p><i>s</i> The signal to send</p>
<p><b>Returns</b></p>
<p>zero on success, nonzero on failure</p> <h3>int daemon_pid_file_kill_wait (int s, int m)</h3>
<p>Similar to <b>daemon_pid_file_kill()</b> but waits until the process died. This functions is new in libdaemon 0.3. The macro DAEMON_PID_FILE_KILL_WAIT_AVAILABLE is defined iff libdaemon supports this function.</p>

<p><b>Parameters</b></p>
<p><i>s</i> The signal to send
<br/>
<i>m</i> Seconds to wait at maximum</p>
<p><b>Returns</b></p>
<p>zero on success, nonzero on failure (timeout condition is considered a failure)</p>
<p><b>Since</b></p>
<p>0.3</p>
<p><b>See also</b></p>
<p><b>DAEMON_PID_FILE_KILL_WAIT_AVAILABLE</b></p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h3>const char * daemon_pid_file_proc_default (void )</h3>
<p>A function for creating a pid file name from daemon_pid_file_ident.</p>
<p><b>Returns</b></p>
<p>The PID file path</p> <h3>int daemon_pid_file_remove (void )</h3>
<p>Removes the PID file of the current process.</p>
<p><b>Returns</b></p>
<p>zero on success, nonzero on failure</p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h2>Variable Documentation</h2> <h3>const char* daemon_pid_file_ident [extern]</h3>
<p>Identification string for the PID file name, only used when daemon_pid_file_proc is set to <b>daemon_pid_file_proc_default()</b>. Use <b>daemon_ident_from_argv0()</b> to generate an identification string from argv[0]</p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h3><b>daemon_pid_file_proc_t</b> daemon_pid_file_proc [extern]</h3>
<p>A function pointer which is used to generate the name of the PID file to manipulate. Points to <b>daemon_pid_file_proc_default()</b> by default.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libdaemon from the source code.</p>
