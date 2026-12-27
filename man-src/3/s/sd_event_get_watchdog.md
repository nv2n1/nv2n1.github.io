---
title: "sd_event_get_watchdog(3)"
name: "sd_event_get_watchdog"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_get_watchdog/"
description: "sd_event_set_watchdog, sd_event_get_watchdog – Enable event loop watchdog support"
---

<p>sd_event_set_watchdog, sd_event_get_watchdog – Enable event loop watchdog support</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
int sd_event_set_watchdog(sd_event *event, int b);
int sd_event_get_watchdog(sd_event *event);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_set_watchdog()</b> may be used to enable or disable automatic watchdog notification support in the event loop object specified in the <i>event</i> parameter. Specifically, depending on the <i>b</i> boolean argument this will make sure the event loop wakes up in regular intervals and sends watchdog notification messages to the service manager, if this was requested by the service manager. Watchdog support is determined with <b><a href="/docs/linux/man/3-sd_watchdog_enabled/">sd_watchdog_enabled</a></b>(3), and watchdog messages are sent with <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3). See the <i>WatchdogSec=</i> setting in <b><a href="/docs/linux/man/5-systemd-service/">systemd.service</a></b>(5) for details on how to enable watchdog support for a service and the protocol used. The wake-up interval is chosen as half the watchdog timeout declared by the service manager via the <i>$WATCHDOG_USEC</i> environment variable. If the service manager did not request watchdog notifications, or if the process was not invoked by the service manager this call with a true <i>b</i> parameter executes no operation. Passing a false <i>b</i> parameter will disable the automatic sending of watchdog notification messages if it was enabled before. Newly allocated event loop objects have this feature disabled.</p>
<p>The first watchdog notification message is sent immediately when <b>sd_event_set_watchdog()</b> is invoked with a true <i>b</i> parameter.</p>
<p>The watchdog logic is designed to allow the service manager to automatically detect services that ceased processing of incoming events, and thus appear &quot;hung&quot;. Watchdog notifications are sent out only at the beginning of each event loop iteration. If an event source dispatch function blocks for an excessively long time and does not return execution to the event loop quickly, this might hence cause the notification message to be delayed, and possibly result in abnormal program termination, as configured in the service unit file.</p>
<p><b>sd_event_get_watchdog()</b> may be used to determine whether watchdog support was previously requested by a call to <b>sd_event_set_watchdog()</b> with a true <i>b</i> parameter and successfully enabled.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_event_set_watchdog()</b> and <b>sd_event_get_watchdog()</b> return a non-zero positive integer if the service manager requested watchdog support and watchdog support was successfully enabled. They return zero if the service manager did not request watchdog support, or if watchdog support was explicitly disabled with a false <i>b</i> parameter. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ECHILD</b></p>
<p>The event loop has been created in a different process, library or module instance.</p>
<p><b>-EINVAL</b></p>
<p>The passed event loop object was invalid.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_set_watchdog()</b> and <b>sd_event_get_watchdog()</b> were added in version 229.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-event</b>(3), <b>sd_event_new</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b><a href="/docs/linux/man/3-sd_watchdog_enabled/">sd_watchdog_enabled</a></b>(3), <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3), <b><a href="/docs/linux/man/5-systemd-service/">systemd.service</a></b>(5)</p>
