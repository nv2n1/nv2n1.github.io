---
title: "sd_journal_stream_fd_with_namespace(3)"
name: "sd_journal_stream_fd_with_namespace"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_journal_stream_fd_with_namespace/"
description: "sd_journal_stream_fd, sd_journal_stream_fd_with_namespace – Create log stream file descriptor to the journal"
---

<p>sd_journal_stream_fd, sd_journal_stream_fd_with_namespace – Create log stream file descriptor to the journal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-journal.h&gt;
int sd_journal_stream_fd(const char *identifier, int priority, int level_prefix);
int sd_journal_stream_fd_with_namespace(const char *name_space, const char *identifier, int priority, int level_prefix);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_journal_stream_fd()</b> may be used to create a log stream file descriptor. Log messages written to this file descriptor as simple newline-separated text strings are written to the journal. This file descriptor can be used internally by applications or be made standard output or standard error of other processes executed.</p>
<p><b>sd_journal_stream_fd()</b> takes a short program identifier string as first argument, which will be written to the journal as SYSLOG_IDENTIFIER= field for each log entry (see <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7) for more information). The second argument shall be the default priority level for all messages. The priority level is one of <b>LOG_EMERG</b>, <b>LOG_ALERT</b>, <b>LOG_CRIT</b>, <b>LOG_ERR</b>, <b>LOG_WARNING</b>, <b>LOG_NOTICE</b>, <b>LOG_INFO</b>, <b>LOG_DEBUG</b>, as defined in syslog.h, see <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) for details. The third argument is a boolean: if true kernel-style log level prefixes (such as <b>SD_WARNING</b>) are interpreted, see <b><a href="/docs/linux/man/3-sd-daemon/">sd-daemon</a></b>(3) for more information.</p>
<p><b>sd_journal_stream_fd_with_namespace()</b> is similar to <b>sd_journal_stream_fd()</b>, but takes an additional <i>name_space</i> parameter that specifies which journal namespace to operate on. If specified as <b>NULL</b> the call is identical to <b>sd_journal_stream_fd()</b>. For details about journal namespaces, see <b><a href="/docs/linux/man/8-systemd-journald-service/">systemd-journald.service</a></b>(8).</p>
<p>It is recommended that applications log UTF-8 messages only with this API, but this is not enforced.</p>
<p>Each invocation of these functions allocates a new log stream file descriptor, that is not shared with prior or later invocations. The file descriptor is write-only (its reading direction is shut down), and <b>O_NONBLOCK</b> is turned off initially.</p> <h2>RETURN VALUE</h2>
<p>The call returns a valid write-only file descriptor on success or a negative errno-style error code.</p> <h2>SIGNAL SAFETY</h2>
<p><b>sd_journal_stream_fd()</b> and <b>sd_journal_stream_fd_with_namespace()</b> are &quot;async signal safe&quot; in the meaning of <b><a href="/docs/linux/man/7-signal-safety/">signal-safety</a></b>(7).</p> <h2>NOTES</h2>
<p>All functions listed here are thread-safe and may be called in parallel from multiple threads.</p>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p> <h2>EXAMPLES</h2>
<p>Creating a log stream suitable for <b><a href="/docs/linux/man/3-fprintf/">fprintf</a></b>(3):</p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
#define _GNU_SOURCE 1
#include &lt;errno.h&gt;
#include &lt;syslog.h&gt;
#include &lt;stdio.h&gt;
#include &lt;unistd.h&gt;
#include &lt;systemd/sd-journal.h&gt;
#include &lt;systemd/sd-daemon.h&gt;
int main(int argc, char *argv[]) {
  int fd;
  FILE *log;
  fd = sd_journal_stream_fd(&quot;test&quot;, LOG_INFO, 1);
  if (fd &lt; 0) {
    fprintf(stderr, &quot;Failed to create stream fd: %s\n&quot;, strerror(-fd));
    return 1;
  }
  log = fdopen(fd, &quot;w&quot;);
  if (!log) {
    fprintf(stderr, &quot;Failed to create file object: %s\n&quot;, strerror(errno));
    close(fd);
    return 1;
  }
  fprintf(log, &quot;Hello World!\n&quot;);
  fprintf(log, SD_WARNING &quot;This is a warning!\n&quot;);
  fclose(log);
  return 0;
}</pre> <h2>HISTORY</h2>
<p><b>sd_journal_stream_fd()</b> was added in version 187.</p>
<p><b>sd_journal_stream_fd_with_namespace()</b> was added in version 256.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3), <b><a href="/docs/linux/man/3-sd-daemon/">sd-daemon</a></b>(3), <b><a href="/docs/linux/man/3-sd_journal_print/">sd_journal_print</a></b>(3), <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b><a href="/docs/linux/man/3-fprintf/">fprintf</a></b>(3), <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7)</p>
