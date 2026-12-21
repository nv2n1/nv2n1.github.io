---

title: "closelog(3)"
name: "closelog"
section: "3"
letter: "c"
url: "/docs/linux/man/3-closelog/"
description: "closelog, openlog, syslog, vsyslog – send messages to the system logger"
---

<p>closelog, openlog, syslog, vsyslog – send messages to the system logger</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;syslog.h&gt;
void openlog(const char *ident, int option, int facility);
void syslog(int priority, const char *format, ...);
void closelog(void);
void vsyslog(int priority, const char *format, va_list ap);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>vsyslog():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2> <h3>openlog()</h3>
<p><b>openlog</b>() opens a connection to the system logger for a program.</p>
<p>The string pointed to by <i>ident</i> is prepended to every message, and is typically set to the program name. If <i>ident</i> is NULL, the program name is used. (POSIX.1-2008 does not specify the behavior when <i>ident</i> is NULL.)</p>
<p>The <i>option</i> argument specifies flags which control the operation of <b>openlog</b>() and subsequent calls to <b>syslog</b>(). The <i>facility</i> argument establishes a default to be used if none is specified in subsequent calls to <b>syslog</b>(). The values that may be specified for <i>option</i> and <i>facility</i> are described below.</p>
<p>The use of <b>openlog</b>() is optional; it will automatically be called by <b>syslog</b>() if necessary, in which case <i>ident</i> will default to NULL.</p> <h3>syslog() and vsyslog()</h3>
<p><b>syslog</b>() generates a log message, which will be distributed by <b>syslogd</b>(8).</p>
<p>The <i>priority</i> argument is formed by ORing together a <i>facility</i> value and a <i>level</i> value (described below). If no <i>facility</i> value is ORed into <i>priority</i>, then the default value set by <b>openlog</b>() is used, or, if there was no preceding <b>openlog</b>() call, a default of <b>LOG_USER</b> is employed.</p>
<p>The remaining arguments are a <i>format</i>, as in <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), and any arguments required by the <i>format</i>, except that the two-character sequence <b>%m</b> will be replaced by the error message string <i>strerror</i>(<i>errno</i>). The format string need not include a terminating newline character.</p>
<p>The function <b>vsyslog</b>() performs the same task as <b>syslog</b>() with the difference that it takes a set of arguments which have been obtained using the <b><a href="/docs/linux/man/3-stdarg/">stdarg</a></b>(3) variable argument list macros.</p> <h3>closelog()</h3>
<p><b>closelog</b>() closes the file descriptor being used to write to the system logger. The use of <b>closelog</b>() is optional.</p> <h3>Values for <i>option</i></h3>
<p>The <i>option</i> argument to <b>openlog</b>() is a bit mask constructed by ORing together any of the following values:</p>
<dl> 
<dt><b>LOG_CONS</b></dt> 
<dd>Write directly to the system console if there is an error while sending to the system logger.</dd> 
<dt><b>LOG_NDELAY</b></dt> 
<dd>Open the connection immediately (normally, the connection is opened when the first message is logged). This may be useful, for example, if a subsequent <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) would make the pathname used internally by the logging facility unreachable.</dd> 
<dt><b>LOG_NOWAIT</b></dt> 
<dd>Don't wait for child processes that may have been created while logging the message. (The GNU C library does not create a child process, so this option has no effect on Linux.)</dd> 
<dt><b>LOG_ODELAY</b></dt> 
<dd>The converse of <b>LOG_NDELAY</b>; opening of the connection is delayed until <b>syslog</b>() is called. (This is the default, and need not be specified.)</dd> 
<dt><b>LOG_PERROR</b></dt> 
<dd>(Not in POSIX.1-2001 or POSIX.1-2008.) Also log the message to <i>stderr</i>.</dd> 
<dt><b>LOG_PID</b></dt> 
<dd>Include the caller's PID with each message.</dd>
</dl> <h3>Values for <i>facility</i></h3>
<p>The <i>facility</i> argument is used to specify what type of program is logging the message. This lets the configuration file specify that messages from different facilities will be handled differently.</p>
<dl> 
<dt><b>LOG_AUTH</b></dt> 
<dd>security/authorization messages</dd> 
<dt><b>LOG_AUTHPRIV</b></dt> 
<dd>security/authorization messages (private)</dd> 
<dt><b>LOG_CRON</b></dt> 
<dd>clock daemon (<b>cron</b> and <b>at</b>)</dd> 
<dt><b>LOG_DAEMON</b></dt> 
<dd>system daemons without separate facility value</dd> 
<dt><b>LOG_FTP</b></dt> 
<dd>ftp daemon</dd> 
<dt><b>LOG_KERN</b></dt> 
<dd>kernel messages (these can't be generated from user processes)</dd> 
<dt><b>LOG_LOCAL0</b> through <b>LOG_LOCAL7</b></dt> 
<dd>reserved for local use</dd> 
<dt><b>LOG_LPR</b></dt> 
<dd>line printer subsystem</dd> 
<dt><b>LOG_MAIL</b></dt> 
<dd>mail subsystem</dd> 
<dt><b>LOG_NEWS</b></dt> 
<dd>USENET news subsystem</dd> 
<dt><b>LOG_SYSLOG</b></dt> 
<dd>messages generated internally by <b>syslogd</b>(8)</dd> 
<dt><b>LOG_USER</b> (default)</dt> 
<dd>generic user-level messages</dd> 
<dt><b>LOG_UUCP</b></dt> 
<dd>UUCP subsystem</dd>
</dl> <h3>Values for <i>level</i></h3>
<p>This determines the importance of the message. The levels are, in order of decreasing importance:</p>
<dl> 
<dt><b>LOG_EMERG</b></dt> 
<dd>system is unusable</dd> 
<dt><b>LOG_ALERT</b></dt> 
<dd>action must be taken immediately</dd> 
<dt><b>LOG_CRIT</b></dt> 
<dd>critical conditions</dd> 
<dt><b>LOG_ERR</b></dt> 
<dd>error conditions</dd> 
<dt><b>LOG_WARNING</b></dt> 
<dd>warning conditions</dd> 
<dt><b>LOG_NOTICE</b></dt> 
<dd>normal, but significant, condition</dd> 
<dt><b>LOG_INFO</b></dt> 
<dd>informational message</dd> 
<dt><b>LOG_DEBUG</b></dt> 
<dd>debug-level message</dd>
</dl>
<p>The function <b><a href="/docs/linux/man/3-setlogmask/">setlogmask</a></b>(3) can be used to restrict logging to specified levels only.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>openlog (), closelog ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr> <tr> <td>syslog (), vsyslog ()</td> <td>Thread safety</td> <td>MT-Safe env locale</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>syslog</b>()</dt> 
 
<dt><b>openlog</b>()</dt> 
 
<dt><b>closelog</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>vsyslog</b>()</dt> 
<dd>None.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>syslog</b>()</dt> 
<dd>4.2BSD, SUSv2, POSIX.1-2001.</dd> 
<dt><b>openlog</b>()</dt> 
 
<dt><b>closelog</b>()</dt> 
<dd>4.3BSD, SUSv2, POSIX.1-2001.</dd> 
<dt><b>vsyslog</b>()</dt> 
<dd>4.3BSD-Reno.</dd>
</dl>
<p>POSIX.1-2001 specifies only the <b>LOG_USER</b> and <b>LOG_LOCAL*</b> values for <i>facility</i>. However, with the exception of <b>LOG_AUTHPRIV</b> and <b>LOG_FTP</b>, the other <i>facility</i> values appear on most UNIX systems.</p>
<p>The <b>LOG_PERROR</b> value for <i>option</i> is not specified by POSIX.1-2001 or POSIX.1-2008, but is available in most versions of UNIX.</p> <h2>NOTES</h2>
<p>The argument <i>ident</i> in the call of <b>openlog</b>() is probably stored as-is. Thus, if the string it points to is changed, <b>syslog</b>() may start prepending the changed string, and if the string it points to ceases to exist, the results are undefined. Most portable is to use a string constant.</p>
<p>Never pass a string with user-supplied data as a format, use the following instead:</p>

<pre>syslog(priority, &quot;%s&quot;, string);
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1), <b><a href="/docs/linux/man/1-logger/">logger</a></b>(1), <b><a href="/docs/linux/man/3-setlogmask/">setlogmask</a></b>(3), <b>syslog.conf</b>(5), <b>syslogd</b>(8)</p>
