---
title: "auplugin(3)"
name: "auplugin"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auplugin/"
description: "auplugin_init, auplugin_stop, auplugin_event_loop, auplugin_event_feed – plugin event processing helpers"
---

<p>auplugin_init, auplugin_stop, auplugin_event_loop, auplugin_event_feed – plugin event processing helpers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auplugin.h&gt;
int auplugin_init(int inbound_fd, unsigned queue_size, int q_flags, const char *path);
void auplugin_stop(void);
void auplugin_event_loop(auplugin_callback_ptr callback);
int auplugin_event_feed(auparse_callback_ptr callback, unsigned timer_interval, auplugin_timer_callback_ptr timer_cb);</code></pre><h2>DESCRIPTION</h2>
<p><b>auplugin_init</b> initializes the plugin framework. The <i>inbound_fd</i> parameter specifies the file descriptor that will provide audit messages, typically standard input. The <i>queue_size</i> argument controls the maximum number of events that may be queued for processing. The <i>q_flags</i> parameter selects in-memory or file-backed storage using the <b>AUPLUGIN_Q_*</b> constants defined in <b>auplugin.h</b>. If <i>q_flags</i> includes <b>AUPLUGIN_Q_IN_FILE,</b> <i>path</i> specifies the backing file. Any events already present in the file are queued on startup so plugins resume processing previously unhandled records. The library maintains global state for its queue and worker threads. Only one plugin instance is supported, so callers must not invoke auplugin_init() concurrently from multiple threads. The function returns 0 on success or -1 if initialization fails.</p>
<p><b>auplugin_stop</b> signals the framework to terminate. It is normally called from a SIGTERM handler or other shutdown logic.</p>
<p><b>auplugin_event_loop</b> starts a worker thread to deliver queued events to the supplied <i>callback</i> function one record at a time. The function blocks in the caller until <b>auplugin_stop</b> is invoked.</p>
<p><b>auplugin_event_feed</b> behaves like <b>auplugin_event_loop</b>, except that queued events are fed to libauparse. The provided <i>callback</i> must match the <b>auparse_callback_ptr</b> type. The <i>timer_interval</i> argument specifies how many seconds the worker thread will wait for new records. A value of 0 disables the timer logic. When the interval elapses, <b>auparse_feed_age_events</b> is called to flush aged events. If <i>timer_cb</i> is not <b>NULL,</b> it is invoked with the interval before the flush. Passing a <i>timer_cb</i> of <b>NULL</b> keeps the default behaviour of calling <b>auparse_feed_age_events</b> only. The function returns 0 on success or -1 if libauparse could not be initialized.</p>
<p>Plugins can query queue statistics with <b>auplugin_queue_depth</b>, <b>auplugin_queue_max_depth</b>, and <b>auplugin_queue_overflow</b>. Register a callback with <b>auplugin_register_stats_callback</b>, and invoke it using <b>auplugin_report_stats</b>.</p> <h2>SIGNAL HANDLING</h2>
<p>Plugins should establish signal handlers with <a href="/docs/linux/man/2-sigaction/">sigaction</a>(2) before entering the event loop. The SIGTERM handler should call auplugin_stop() to shut down the worker thread. Handlers for other signals, such as SIGHUP or SIGUSR1, should set global flags that are processed in the event or timer callbacks.</p>
<p>Example:</p>
<pre>static volatile sig_atomic_t reload;
static void handler(int sig)
{
    if (sig == SIGTERM)
        auplugin_stop();
    else if (sig == SIGHUP)
        reload = 1;
}</pre> <h2>SEE ALSO</h2>
<p><b>auplugin_fgets</b>(3), <b><a href="/docs/linux/man/3-auparse_feed/">auparse_feed</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Steve Grubb</p>
