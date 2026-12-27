---
title: "sd-event(3)"
name: "sd-event"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd-event/"
description: "sd-event – A generic event loop implementation"
---

<p>sd-event – A generic event loop implementation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;</code></pre><p>pkg-config --cflags --libs libsystemd</p><h2>DESCRIPTION</h2>
<p>sd-event.h is part of <b>libsystemd</b>(3) and provides a generic event loop implementation, based on Linux <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7).</p>
<p>See <b>sd_event_new</b>(3), <b>sd_event_run</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_add_memory_pressure</b>(3), <b>sd_event_source_unref</b>(3), <b>sd_event_source_set_priority</b>(3), <b>sd_event_source_set_enabled</b>(3), <b>sd_event_source_set_userdata</b>(3), <b>sd_event_source_get_event</b>(3), <b>sd_event_source_get_pending</b>(3), <b>sd_event_source_set_description</b>(3), <b>sd_event_source_set_prepare</b>(3), <b>sd_event_source_set_ratelimit</b>(3), <b>sd_event_wait</b>(3), <b>sd_event_get_fd</b>(3), <b>sd_event_set_watchdog</b>(3), <b>sd_event_exit</b>(3), <b>sd_event_now</b>(3) for more information about the functions available.</p>
<p>The event loop design is targeted on running a separate instance of the event loop in each thread; it has no concept of distributing events from a single event loop instance onto multiple worker threads. Dispatching events is strictly ordered and subject to configurable priorities. In each event loop iteration a single event source is dispatched. Each time an event source is dispatched the kernel is polled for new events, before the next event source is dispatched. The event loop is designed to honor priorities and provide fairness within each priority. It is not designed to provide optimal throughput, as this contradicts these goals due the limitations of the underlying <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) primitives.</p>
<p>The event loop implementation provides the following features:</p>

<p>1.I/O event sources, based on <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7)'s file descriptor watching, including edge triggered events (<b>EPOLLET</b>). See <b>sd_event_add_io</b>(3).</p>

<p>2.Timer event sources, based on <b><a href="/docs/linux/man/2-timerfd_create/">timerfd_create</a></b>(2), supporting the <b>CLOCK_MONOTONIC</b>, <b>CLOCK_REALTIME</b>, <b>CLOCK_BOOTTIME</b> clocks, as well as the <b>CLOCK_REALTIME_ALARM</b> and <b>CLOCK_BOOTTIME_ALARM</b> clocks that can resume the system from suspend. When creating timer events a required accuracy parameter may be specified which allows coalescing of timer events to minimize power consumption. See <b>sd_event_add_time</b>(3).</p>

<p>3.UNIX process signal events, based on <b><a href="/docs/linux/man/2-signalfd/">signalfd</a></b>(2), including full support for real-time signals, and queued parameters. See <b>sd_event_add_signal</b>(3).</p>

<p>4.Child process state change events, based on <b><a href="/docs/linux/man/2-waitid/">waitid</a></b>(2). See <b>sd_event_add_child</b>(3).</p>

<p>5.Static event sources, of three types: defer, post and exit, for invoking calls in each event loop, after other event sources or at event loop termination. See <b>sd_event_add_defer</b>(3).</p>

<p>6.Event sources may be assigned a 64-bit priority value, that controls the order in which event sources are dispatched if multiple are pending simultaneously. See <b>sd_event_source_set_priority</b>(3).</p>

<p>7.The event loop may automatically send watchdog notification messages to the service manager. See <b>sd_event_set_watchdog</b>(3).</p>

<p>8.The event loop may be integrated into foreign event loops, such as the GLib one. See <b>sd_event_get_fd</b>(3) for an example.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd_event_new</b>(3), <b>sd_event_run</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_add_memory_pressure</b>(3), <b>sd_event_source_unref</b>(3), <b>sd_event_source_set_priority</b>(3), <b>sd_event_source_set_enabled</b>(3), <b>sd_event_source_set_userdata</b>(3), <b>sd_event_source_get_event</b>(3), <b>sd_event_source_get_pending</b>(3), <b>sd_event_source_set_description</b>(3), <b>sd_event_source_set_prepare</b>(3), <b>sd_event_source_set_ratelimit</b>(3), <b>sd_event_wait</b>(3), <b>sd_event_get_fd</b>(3), <b>sd_event_set_watchdog</b>(3), <b>sd_event_exit</b>(3), <b>sd_event_now</b>(3), <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7), <b><a href="/docs/linux/man/2-timerfd_create/">timerfd_create</a></b>(2), <b><a href="/docs/linux/man/2-signalfd/">signalfd</a></b>(2), <b><a href="/docs/linux/man/2-waitid/">waitid</a></b>(2)</p>
