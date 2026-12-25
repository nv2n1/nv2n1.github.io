---
title: "sd_journal_suppress_location(3)"
name: "sd_journal_suppress_location"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_journal_suppress_location/"
description: "sd_journal_print, sd_journal_printv, sd_journal_send, sd_journal_sendv, sd_journal_perror, SD_JOURNAL_SUPPRESS_LOCATION, sd_journal_print_with_location, sd_journal_printv_with_location, sd_journal_send_with_location, sd_journal_sendv_with_location, sd_journal_perror_with_location – Submit log entries to the journal"
---

<p>sd_journal_print, sd_journal_printv, sd_journal_send, sd_journal_sendv, sd_journal_perror, SD_JOURNAL_SUPPRESS_LOCATION, sd_journal_print_with_location, sd_journal_printv_with_location, sd_journal_send_with_location, sd_journal_sendv_with_location, sd_journal_perror_with_location - Submit log entries to the journal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-journal.h&gt;
int sd_journal_print(int priority,
    const char *format, ...);
int sd_journal_printv(int priority,
    const char *format,
    va_list ap);
int
    sd_journal_send(const char *format,
  ...);
int
    sd_journal_sendv(const struct iovec *iov,
    int n);
int
    sd_journal_perror(const char *message);
int
    sd_journal_print_with_location(int priority,
    const char *file,
    const char *line,
    const char *func,
    const char *format, ...);
int
    sd_journal_printv_with_location(int priority,
    const char *file,
    const char *line,
    const char *func,
    const char *format,
    va_list ap);
int
    sd_journal_send_with_location(const char *file,
    const char *line,
    const char *func,
    const char *format, ...);
int
    sd_journal_sendv_with_location(const char *file,
    const char *line,
    const char *func,
    const struct iovec *iov,
    int n);
int
    sd_journal_perror_with_location(const char *file,
    const char *line,
    const char *func,
    const char *message);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_journal_print()</b> may be used to submit simple, plain text log entries to the system journal. The first argument is a priority value. This is followed by a format string and its parameters, similar to <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) or <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3). Note that currently the resulting message will be truncated to <b>LINE_MAX - 8</b>. The priority value is one of <b>LOG_EMERG</b>, <b>LOG_ALERT</b>, <b>LOG_CRIT</b>, <b>LOG_ERR</b>, <b>LOG_WARNING</b>, <b>LOG_NOTICE</b>, <b>LOG_INFO</b>, <b>LOG_DEBUG</b>, as defined in syslog.h, see <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) for details. It is recommended to use this call to submit log messages in the application locale or system locale and in UTF-8 format, but no such restrictions are enforced. Note that log messages written using this function are generally not expected to end in a new-line character. However, as all trailing whitespace (including spaces, new-lines, tabulators and carriage returns) are automatically stripped from the logged string, it is acceptable to specify one (or more). Empty lines (after trailing whitespace removal) are suppressed. On non-empty lines, leading whitespace (as well as inner whitespace) is left unmodified.</p>
<p><b>sd_journal_printv()</b> is similar to <b>sd_journal_print()</b> but takes a variable argument list encapsulated in an object of type <i>va_list</i> (see <b><a href="/docs/linux/man/3-stdarg/">stdarg</a></b>(3) for more information) instead of the format string. It is otherwise equivalent in behavior.</p>
<p><b>sd_journal_send()</b> may be used to submit structured log entries to the system journal. It takes a series of format strings, each immediately followed by their associated parameters, terminated by <b>NULL</b>. The strings passed should be of the format &quot;VARIABLE=value&quot;. The variable name must be in uppercase and consist only of characters, numbers and underscores, and may not begin with an underscore. (All assignments that do not follow this syntax will be ignored.) The value can be of any size and format. It is highly recommended to submit text strings formatted in the UTF-8 character encoding only, and submit binary fields only when formatting in UTF-8 strings is not sensible. A number of well-known fields are defined, see <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7) for details, but additional application defined fields may be used. A variable may be assigned more than one value per entry. If this function is used, trailing whitespace is automatically removed from each formatted field.</p>
<p><b>sd_journal_sendv()</b> is similar to <b>sd_journal_send()</b> but takes an array of <i>struct iovec</i> (as defined in uio.h, see <b><a href="/docs/linux/man/3-readv/">readv</a></b>(3) for details) instead of the format string. Each structure should reference one field of the entry to submit. The second argument specifies the number of structures in the array. <b>sd_journal_sendv()</b> is particularly useful to submit binary objects to the journal where that is necessary. Note that this function will not strip trailing whitespace of the passed fields, but passes the specified data along unmodified. This is different from both <b>sd_journal_print()</b> and <b>sd_journal_send()</b> described above, which are based on format strings, and do strip trailing whitespace.</p>
<p><b>sd_journal_perror()</b> is a similar to <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3) and writes a message to the journal that consists of the passed string, suffixed with &quot;: &quot; and a human-readable representation of the current error code stored in <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3). If the message string is passed as <b>NULL</b> or empty string, only the error string representation will be written, prefixed with nothing. An additional journal field ERRNO= is included in the entry containing the numeric error code formatted as decimal string. The log priority used is <b>LOG_ERR</b> (3).</p>
<p>Note that <b>sd_journal_send()</b> is a wrapper around <b>sd_journal_sendv()</b> to make it easier to use when only text strings shall be submitted. Also, the following two calls are mostly equivalent:</p>
 <pre>sd_journal_print(LOG_INFO, &quot;Hello World, this is PID %lu!&quot;, (unsigned long) getpid());
sd_journal_send(&quot;MESSAGE=Hello World, this is PID %lu!&quot;, (unsigned long) getpid(),
                &quot;PRIORITY=%i&quot;, LOG_INFO,
                NULL);</pre> <p>Note that these calls implicitly add fields for the source file, function name and code line where invoked. This is implemented with macros. If this is not desired, it can be turned off by defining <b>SD_JOURNAL_SUPPRESS_LOCATION</b> before including sd-journal.h.</p>
<p><b>sd_journal_print_with_location()</b>, <b>sd_journal_printv_with_location()</b>, <b>sd_journal_send_with_location()</b>, <b>sd_journal_sendv_with_location()</b>, and <b>sd_journal_perror_with_location()</b> are similar to their counterparts without &quot;_with_location&quot;, but accept additional parameters to explicitly set the source file name, function, and line. The arguments &quot;file&quot; and &quot;line&quot; must contain valid journal entries including the variable name, e.g. &quot;CODE_FILE=src/foo.c&quot; and &quot;CODE_LINE=666&quot;, while &quot;func&quot; must only contain the function name, i.e. the value without &quot;CODE_FUNC=&quot;. These variants are primarily useful when writing custom wrappers, for example in bindings for a different language.</p>
<p><b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) and <b>sd_journal_print()</b> may largely be used interchangeably functionality-wise. However, note that log messages logged via the former take a different path to the journal server than the later, and hence global chronological ordering between the two streams cannot be guaranteed. Using <b>sd_journal_print()</b> has the benefit of logging source code line, filenames, and functions as metadata along all entries, and guaranteeing chronological ordering with structured log entries that are generated via <b>sd_journal_send()</b>. Using <b>syslog()</b> has the benefit of being more portable.</p>
<p>These functions implement a client to the <b>Native Journal Protocol</b>[1].</p> <h2>RETURN VALUE</h2>
<p>The ten functions return 0 on success or a negative errno-style error code. The <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3) variable itself is not altered.</p>
<p>If <b><a href="/docs/linux/man/8-systemd-journald/">systemd-journald</a></b>(8) is not running (the socket is not present), those functions do nothing, and also return 0.</p> <h2>THREAD SAFETY</h2>
<p>All functions listed here are thread-safe and may be called in parallel from multiple threads.</p>
<p><b>sd_journal_sendv()</b> and <b>sd_journal_sendv_with_location()</b> are &quot;async signal safe&quot; in the meaning of <b><a href="/docs/linux/man/7-signal-safety/">signal-safety</a></b>(7).</p>
<p><b>sd_journal_print()</b>, <b>sd_journal_printv()</b>, <b>sd_journal_send()</b>, <b>sd_journal_perror()</b>, and their counterparts with &quot;_with_location&quot; are not async signal safe.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_journal_print()</b>, <b>sd_journal_printv()</b>, <b>sd_journal_send()</b>, and <b>sd_journal_sendv()</b> were added in version 187.</p>
<p><b>sd_journal_perror()</b> was added in version 188.</p>
<p><b>sd_journal_print_with_location()</b>, <b>sd_journal_printv_with_location()</b>, <b>sd_journal_send_with_location()</b>, <b>sd_journal_sendv_with_location()</b>, and <b>sd_journal_perror_with_location()</b> were added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_stream_fd/">sd_journal_stream_fd</a></b>(3), <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Native Journal Protocol</dd>
</dl>
<p>https://systemd.io/JOURNAL_NATIVE_PROTOCOL</p>
