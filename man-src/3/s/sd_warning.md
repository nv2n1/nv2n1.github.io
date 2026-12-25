---
title: "sd_warning(3)"
name: "sd_warning"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_warning/"
description: "sd-daemon, SD_EMERG, SD_ALERT, SD_CRIT, SD_ERR, SD_WARNING, SD_NOTICE, SD_INFO, SD_DEBUG – APIs for new-style daemons"
---

<p>sd-daemon, SD_EMERG, SD_ALERT, SD_CRIT, SD_ERR, SD_WARNING, SD_NOTICE, SD_INFO, SD_DEBUG – APIs for new-style daemons</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-daemon.h&gt;</code></pre><p>pkg-config --cflags --libs libsystemd</p><h2>DESCRIPTION</h2>
<p>sd-daemon.h is part of <b>libsystemd</b>(3) and provides APIs for new-style daemons, as implemented by the <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) service manager.</p>
<p>See <b><a href="/docs/linux/man/3-sd_listen_fds/">sd_listen_fds</a></b>(3), <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3), <b><a href="/docs/linux/man/3-sd_booted/">sd_booted</a></b>(3), <b><a href="/docs/linux/man/3-sd_is_fifo/">sd_is_fifo</a></b>(3), <b><a href="/docs/linux/man/3-sd_watchdog_enabled/">sd_watchdog_enabled</a></b>(3), and <b>sd_pidfd_get_inode_id</b>(3) for more information about the functions implemented. In addition to these functions, a couple of logging prefixes are defined as macros:</p>
 <pre>#define SD_EMERG   &quot;&lt;0&gt;&quot;  /* system is unusable */
#define SD_ALERT   &quot;&lt;1&gt;&quot;  /* action must be taken immediately */
#define SD_CRIT    &quot;&lt;2&gt;&quot;  /* critical conditions */
#define SD_ERR     &quot;&lt;3&gt;&quot;  /* error conditions */
#define SD_WARNING &quot;&lt;4&gt;&quot;  /* warning conditions */
#define SD_NOTICE  &quot;&lt;5&gt;&quot;  /* normal but significant condition */
#define SD_INFO    &quot;&lt;6&gt;&quot;  /* informational */
#define SD_DEBUG   &quot;&lt;7&gt;&quot;  /* debug-level messages */</pre> <p>These prefixes are intended to be used in conjunction with stderr-based logging (or stdout-based logging) as implemented by systemd. If a systemd service definition file is configured with <i>StandardError=journal</i> or <i>StandardError=kmsg</i> (and similar with <i>StandardOutput=</i>), these prefixes can be used to encode a log level in lines printed. This is similar to the kernel <b>printk()</b>-style logging. See <b>klogctl</b>(2) for more information.</p>
<p>The log levels are identical to <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3)'s log level system. To use these prefixes simply prefix every line with one of these strings. A line that is not prefixed will be logged at the default log level SD_INFO.</p>
<p><b>Example 1. Hello World</b></p>
<p>A daemon may log with the log level NOTICE by issuing this call:</p>
 <pre>fprintf(stderr, SD_NOTICE &quot;Hello World!\n&quot;);</pre> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd_listen_fds/">sd_listen_fds</a></b>(3), <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3), <b><a href="/docs/linux/man/3-sd_booted/">sd_booted</a></b>(3), <b><a href="/docs/linux/man/3-sd_is_fifo/">sd_is_fifo</a></b>(3), <b><a href="/docs/linux/man/3-sd_watchdog_enabled/">sd_watchdog_enabled</a></b>(3), <b>sd_pidfd_get_inode_id</b>(3), <b><a href="/docs/linux/man/7-daemon/">daemon</a></b>(7), <b><a href="/docs/linux/man/5-systemd-service/">systemd.service</a></b>(5), <b><a href="/docs/linux/man/5-systemd-socket/">systemd.socket</a></b>(5), <b><a href="/docs/linux/man/3-fprintf/">fprintf</a></b>(3), <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1)</p>
