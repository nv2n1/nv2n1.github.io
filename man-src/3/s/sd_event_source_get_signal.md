---
title: "sd_event_source_get_signal(3)"
name: "sd_event_source_get_signal"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_source_get_signal/"
description: "sd_event_add_signal, sd_event_source_get_signal, sd_event_signal_handler_t, SD_EVENT_SIGNAL_PROCMASK – Add a UNIX process signal event source to an event loop"
---

<p>sd_event_add_signal, sd_event_source_get_signal, sd_event_signal_handler_t, SD_EVENT_SIGNAL_PROCMASK – Add a UNIX process signal event source to an event loop</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
typedef struct sd_event_source sd_event_source;
SD_EVENT_SIGNAL_PROCMASK
typedef int (*sd_event_signal_handler_t)(sd_event_source *s, const struct signalfd_siginfo *si, void *userdata);
int sd_event_add_signal(sd_event *event, sd_event_source **source, int signal, sd_event_signal_handler_t handler, void *userdata);
int sd_event_source_get_signal(sd_event_source *source);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_add_signal()</b> adds a new UNIX process signal event source to an event loop. The event loop object is specified in the <i>event</i> parameter, and the event source object is returned in the <i>source</i> parameter. The <i>signal</i> parameter specifies the numeric signal to be handled (see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)).</p>
<p>The <i>handler</i> parameter is a function to call when the signal is received or <b>NULL</b>. The handler function will be passed the <i>userdata</i> pointer, which may be chosen freely by the caller. The handler also receives a pointer to a signalfd_siginfo structure containing information about the received signal. See <b><a href="/docs/linux/man/2-signalfd/">signalfd</a></b>(2) for further information. The handler may return negative to signal an error (see below), other return values are ignored. If <i>handler</i> is <b>NULL</b>, a default handler that calls <b>sd_event_exit</b>(3) will be used.</p>
<p>Only a single handler may be installed for a specific signal. The signal must be blocked in all threads before this function is called (using <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2) or <b><a href="/docs/linux/man/3-pthread_sigmask/">pthread_sigmask</a></b>(3)). For convenience, if the special flag <b>SD_EVENT_SIGNAL_PROCMASK</b> is ORed into the specified signal the signal will be automatically masked as necessary, for the calling thread. Note that this only works reliably if the signal is already masked in all other threads of the process, or if there are no other threads at the moment of invocation.</p>
<p>By default, the event source is enabled permanently (<b>SD_EVENT_ON</b>), but this may be changed with <b>sd_event_source_set_enabled</b>(3). If the handler function returns a negative error code, it will either be disabled after the invocation, even if the <b>SD_EVENT_ON</b> mode was requested before, or it will cause the loop to terminate, see <b>sd_event_source_set_exit_on_failure</b>(3).</p>
<p>To destroy an event source object use <b>sd_event_source_unref</b>(3), but note that the event source is only removed from the event loop when all references to the event source are dropped. To make sure an event source does not fire anymore, even if it is still referenced, disable the event source using <b>sd_event_source_set_enabled</b>(3) with <b>SD_EVENT_OFF</b>.</p>
<p>If the second parameter of <b>sd_event_add_signal()</b> is <b>NULL</b> no reference to the event source object is returned. In this case, the event source is considered &quot;floating&quot;, and will be destroyed implicitly when the event loop itself is destroyed.</p>
<p>If the <i>handler</i> parameter to <b>sd_event_add_signal()</b> is <b>NULL</b>, and the event source fires, this will be considered a request to exit the event loop. In this case, the <i>userdata</i> parameter, cast to an integer, is passed as the exit code parameter to <b>sd_event_exit</b>(3).</p>
<p><b>sd_event_source_get_signal()</b> returns the configured signal number of an event source created previously with <b>sd_event_add_signal()</b>. It takes the event source object as the <i>source</i> parameter.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0 or a positive integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ENOMEM</b></p>
<p>Not enough memory to allocate an object.</p>
<p><b>-EINVAL</b></p>
<p>An invalid argument has been passed.</p>
<p><b>-EBUSY</b></p>
<p>A handler is already installed for this signal or the signal was not blocked previously.</p>
<p><b>-ESTALE</b></p>
<p>The event loop is already terminated.</p>
<p><b>-ECHILD</b></p>
<p>The event loop has been created in a different process, library or module instance.</p>
<p><b>-EDOM</b></p>
<p>The passed event source is not a signal event source.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_add_signal()</b>, <b>sd_event_signal_handler_t()</b>, and <b>sd_event_source_get_signal()</b> were added in version 217.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-event</b>(3), <b>sd_event_new</b>(3), <b>sd_event_now</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_source_set_enabled</b>(3), <b>sd_event_source_set_description</b>(3), <b>sd_event_source_set_userdata</b>(3), <b>sd_event_source_set_floating</b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7), <b><a href="/docs/linux/man/2-signalfd/">signalfd</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/3-pthread_sigmask/">pthread_sigmask</a></b>(3)</p>
