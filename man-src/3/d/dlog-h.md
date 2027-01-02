---
title: "dlog.h(3)"
name: "dlog-h"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dlog-h/"
description: "dlog.h – Contains a robust API for logging messages."
---

<p>dlog.h – Contains a robust API for logging messages.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;syslog.h&gt;
#include &lt;stdarg.h&gt;</code></pre><h3>Macros</h3><pre><code>#define DAEMON_GCC_PRINTF_ATTR(a, b)
A macro for making use of GCCs printf compilation warnings. #define DAEMON_LOGV_AVAILABLE 1
This variable is defined to 1 iff daemon_logv() is supported. #define DAEMON_SET_VERBOSITY_AVAILABLE 1
This variable is defined to 1 iff daemon_set_verbosity() is available.</code></pre><h3>Enumerations</h3><p>enum daemon_log_flags { DAEMON_LOG_SYSLOG = 1, DAEMON_LOG_STDERR = 2, DAEMON_LOG_STDOUT = 4, DAEMON_LOG_AUTO = 8 } Specifies where to send the log messages to.</p><h3>Functions</h3><p>void daemon_log (int prio, const char *t,...) DAEMON_GCC_PRINTF_ATTR(2 Log a message using printf format strings using the specified syslog priority. void daemon_logv (int prio, const char *t, va_list ap) Same as daemon_log(), but without variadic arguments. char * daemon_ident_from_argv0 (char *argv0) Return a sensible syslog identification for daemon_log_ident generated from argv[0]. void daemon_set_verbosity (int verbosity_prio) Setter for the verbosity level of standard output.</p><h3>Variables</h3><p>enum daemon_log_flags daemon_log_use This variable is used to specify the log target(s) to use. const char * daemon_log_ident Specifies the syslog identification, use daemon_ident_from_argv0() to set this to a sensible value or generate your own.</p><h2>Detailed Description</h2>
<p>Contains a robust API for logging messages.</p>

<p>Definition in file <b>dlog.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define DAEMON_GCC_PRINTF_ATTR( a, b)</h3>
<p>A macro for making use of GCCs printf compilation warnings.</p>
<p>Definition at line <b>59</b> of file <b>dlog.h</b>.</p>
<p>Referenced by <b>daemon_log()</b>.</p> <h3>#define DAEMON_LOGV_AVAILABLE 1</h3>
<p>This variable is defined to 1 iff <b>daemon_logv()</b> is supported.</p>
<p><b>Since</b></p>
<p>0.11</p>
<p><b>See also</b></p>
<p><b>daemon_logv()</b></p>
<p>Definition at line <b>72</b> of file <b>dlog.h</b>.</p> <h3>#define DAEMON_SET_VERBOSITY_AVAILABLE 1</h3>
<p>This variable is defined to 1 iff <b>daemon_set_verbosity()</b> is available.</p>
<p><b>Since</b></p>
<p>0.14</p>
<p><b>See also</b></p>
<p><b>daemon_set_verbosity()</b></p>
<p>Definition at line <b>92</b> of file <b>dlog.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>daemon_log_flags</b></h3>
<p>Specifies where to send the log messages to. The global variable daemon_log_use takes values of this type.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>DAEMON_LOG_SYSLOG </i></b></dt> 
<dd>Log messages are written to syslog.</dd> 
<dt><b><i>DAEMON_LOG_STDERR </i></b></dt> 
<dd>Log messages are written to STDERR.</dd> 
<dt><b><i>DAEMON_LOG_STDOUT </i></b></dt> 
<dd>Log messages are written to STDOUT.</dd> 
<dt><b><i>DAEMON_LOG_AUTO </i></b></dt> 
<dd>If this is set a <b>daemon_fork()</b> will change this to DAEMON_LOG_SYSLOG in the daemon process.</dd>
</dl>
<p>Definition at line <b>38</b> of file <b>dlog.h</b>.</p> <h2>Function Documentation</h2> <h3>char * daemon_ident_from_argv0 (char * argv0)</h3>
<p>Return a sensible syslog identification for daemon_log_ident generated from argv[0]. This will return a pointer to the file name of argv[0], i.e. strrchr(argv[0], '\')+1</p>
<p><b>Parameters</b></p>
<p><i>argv0</i> argv[0] as passed to main()</p>
<p><b>Returns</b></p>
<p>The identification string</p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h3>void daemon_log (int prio, const char * t, ...)</h3>
<p>Log a message using printf format strings using the specified syslog priority.</p>
<p><b>Parameters</b></p>
<p><i>prio</i> The syslog priority (PRIO_xxx constants)
<br/>
<i>t,...</i> The text message to log</p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p>
<p>References <b>DAEMON_GCC_PRINTF_ATTR</b>.</p> <h3>void daemon_logv (int prio, const char * t, va_list ap)</h3>
<p>Same as <b>daemon_log()</b>, but without variadic arguments.</p>
<p><b>Since</b></p>
<p>0.11</p>
<p><b>See also</b></p>
<p><b>DAEMON_LOGV_AVAILABLE</b></p> <h3>void daemon_set_verbosity (int verbosity_prio)</h3>
<p>Setter for the verbosity level of standard output.</p>
<p><b>Parameters</b></p>
<p><i>verbosity_prio</i> Minimum priority level for messages to output on standard output/error</p>
<p>Allows to decide which messages to output on standard output/error streams. All messages are logged to syslog and this setting does not influence that.</p>

<p>The default value is LOG_WARNING.</p>

<p><b>Since</b></p>
<p>0.14</p>
<p><b>See also</b></p>
<p><b>DAEMON_SET_VERBOSITY_AVAILABLE</b></p> <h2>Variable Documentation</h2> <h3>const char* daemon_log_ident [extern]</h3>
<p>Specifies the syslog identification, use <b>daemon_ident_from_argv0()</b> to set this to a sensible value or generate your own.</p>
<p><b>Examples</b> <br/> <b>testd.c</b>.</p> <h3>enum <b>daemon_log_flags</b> daemon_log_use [extern]</h3>
<p>This variable is used to specify the log target(s) to use. Defaults to DAEMON_LOG_STDERR|DAEMON_LOG_AUTO</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libdaemon from the source code.</p>
