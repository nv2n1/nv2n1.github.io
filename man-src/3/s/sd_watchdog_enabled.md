---
title: "sd_watchdog_enabled(3)"
name: "sd_watchdog_enabled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_watchdog_enabled/"
description: "sd_watchdog_enabled – Check whether the service manager expects watchdog keep-alive notifications from a service"
---

<p>sd_watchdog_enabled – Check whether the service manager expects watchdog keep-alive notifications from a service</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-daemon.h&gt;
int
    sd_watchdog_enabled(int unset_environment,
    uint64_t *usec);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_watchdog_enabled()</b> may be called by a service to detect whether the service manager expects regular keep-alive watchdog notification events from it, and the timeout after which the manager will act on the service if it did not get such a notification.</p>
<p>If the <i>$WATCHDOG_USEC</i> environment variable is set, and the <i>$WATCHDOG_PID</i> variable is unset or set to the PID of the current process, the service manager expects notifications from this process. The manager will usually terminate a service when it does not get a notification message within the specified time after startup and after each previous message. It is recommended that a daemon sends a keep-alive notification message to the service manager every half of the time returned here. Notification messages may be sent with <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3) with a message string of &quot;WATCHDOG=1&quot;.</p>
<p>If the <i>unset_environment</i> parameter is non-zero, <b>sd_watchdog_enabled()</b> will unset the <i>$WATCHDOG_USEC</i> and <i>$WATCHDOG_PID</i> environment variables before returning (regardless of whether the function call itself succeeded or not). Those variables are no longer inherited by child processes. Further calls to <b>sd_watchdog_enabled()</b> will also return with zero.</p>
<p>If the <i>usec</i> parameter is non-<b>NULL</b>, <b>sd_watchdog_enabled()</b> will write the timeout in μs for the watchdog logic to it.</p>
<p>To enable service supervision with the watchdog logic, use <i>WatchdogSec=</i> in service files. See <b><a href="/docs/linux/man/5-systemd-service/">systemd.service</a></b>(5) for details.</p>
<p>Use <b>sd_event_set_watchdog</b>(3) to enable automatic watchdog support in <b>sd-event</b>(3)-based event loops.</p> <h2>RETURN VALUE</h2>
<p>On failure, this call returns a negative errno-style error code. If the service manager expects watchdog keep-alive notification messages to be sent, &gt; 0 is returned, otherwise 0 is returned. Only if the return value is &gt; 0, the <i>usec</i> parameter is valid after the call.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p>
<p>Internally, this function parses the <i>$WATCHDOG_PID</i> and <i>$WATCHDOG_USEC</i> environment variable. The call will ignore these variables if <i>$WATCHDOG_PID</i> does not contain the PID of the current process, under the assumption that in that case, the variables were set for a different process further up the process tree.</p> <h2>ENVIRONMENT</h2>
<p><i>$WATCHDOG_PID</i></p>
<p>Set by the system manager for supervised process for which watchdog support is enabled, and contains the PID of that process. See above for details.</p><p>Added in version 209.</p> <p><i>$WATCHDOG_USEC</i></p>
<p>Set by the system manager for supervised process for which watchdog support is enabled, and contains the watchdog timeout in μs. See above for details.</p><p>Added in version 209.</p> <h2>HISTORY</h2>
<p><b>sd_watchdog_enabled()</b> was added in version 209.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-daemon/">sd-daemon</a></b>(3), <b><a href="/docs/linux/man/7-daemon/">daemon</a></b>(7), <b><a href="/docs/linux/man/5-systemd-service/">systemd.service</a></b>(5), <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3), <b>sd_event_set_watchdog</b>(3)</p>
