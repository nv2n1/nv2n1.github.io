---
title: "wl_event_source(3)"
name: "wl_event_source"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_event_source/"
description: "wl_event_source – An abstract event source."
---

<p>wl_event_source – An abstract event source.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-core.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef int(* wl_event_loop_fd_func_t) (int fd, uint32_t mask, void *data)
typedef int(* wl_event_loop_timer_func_t) (void *data)
typedef int(* wl_event_loop_signal_func_t) (int signal_number, void *data)
typedef void(* wl_event_loop_idle_func_t) (void *data)</code></pre><h3>Public Member Functions</h3><pre><code>struct wl_event_source * wl_event_loop_add_fd (struct wl_event_loop *loop, int fd, uint32_t mask, wl_event_loop_fd_func_t func, void *data)
int wl_event_source_fd_update (struct wl_event_source *source, uint32_t mask)
struct wl_event_source * wl_event_loop_add_timer (struct wl_event_loop *loop, wl_event_loop_timer_func_t func, void *data)
int wl_event_source_timer_update (struct wl_event_source *source, int ms_delay)
struct wl_event_source * wl_event_loop_add_signal (struct wl_event_loop *loop, int signal_number, wl_event_loop_signal_func_t func, void *data)
struct wl_event_source * wl_event_loop_add_idle (struct wl_event_loop *loop, wl_event_loop_idle_func_t func, void *data)
void wl_event_source_check (struct wl_event_source *source)
int wl_event_source_remove (struct wl_event_source *source)</code></pre><h2>Detailed Description</h2>
<p>An abstract event source.</p>
<p>This is the generic type for fd, timer, signal, and idle sources. Functions that operate on specific source types must not be used with a different type, even if the function signature allows it.</p> <h2>Member Typedef Documentation</h2> <h3>typedef int(* wl_event_loop_fd_func_t) (int fd, uint32_t mask, void *data)</h3>
<p>File descriptor dispatch function type</p>

<p>Functions of this type are used as callbacks for file descriptor events.</p>

<p><b>Parameters</b></p>
<p><i>fd</i> The file descriptor delivering the event.
<br/>
<i>mask</i> Describes the kind of the event as a bitwise-or of: WL_EVENT_READABLE, WL_EVENT_WRITABLE, WL_EVENT_HANGUP, WL_EVENT_ERROR.
<br/>
<i>data</i> The user data argument of the related <b>wl_event_loop_add_fd()</b> call.</p>
<p><b>Returns</b></p>
<p>If the event source is registered for re-check with <b>wl_event_source_check()</b>: 0 for all done, 1 for needing a re-check. If not registered, the return value is ignored and should be zero.</p>
<p><b>See also</b></p>
<p><b>wl_event_loop_add_fd()</b></p> <h3>typedef void(* wl_event_loop_idle_func_t) (void *data)</h3>
<p>Idle task function type</p>

<p>Functions of this type are used as callbacks before blocking in <b>wl_event_loop_dispatch()</b>.</p>

<p><b>Parameters</b></p>
<p><i>data</i> The user data argument of the related <b>wl_event_loop_add_idle()</b> call.</p>
<p><b>See also</b></p>
<p><b>wl_event_loop_add_idle()</b> <b>wl_event_loop_dispatch()</b></p> <h3>typedef int(* wl_event_loop_signal_func_t) (int signal_number, void *data)</h3>
<p>Signal dispatch function type</p>

<p>Functions of this type are used as callbacks for (POSIX) signals.</p>

<p><b>Parameters</b></p>
<p><i>signal_number</i>
<br/>
<i>data</i> The user data argument of the related <b>wl_event_loop_add_signal()</b> call.</p>
<p><b>Returns</b></p>
<p>If the event source is registered for re-check with <b>wl_event_source_check()</b>: 0 for all done, 1 for needing a re-check. If not registered, the return value is ignored and should be zero.</p>
<p><b>See also</b></p>
<p><b>wl_event_loop_add_signal()</b></p> <h3>typedef int(* wl_event_loop_timer_func_t) (void *data)</h3>
<p>Timer dispatch function type</p>

<p>Functions of this type are used as callbacks for timer expiry.</p>

<p><b>Parameters</b></p>
<p><i>data</i> The user data argument of the related <b>wl_event_loop_add_timer()</b> call.</p>
<p><b>Returns</b></p>
<p>If the event source is registered for re-check with <b>wl_event_source_check()</b>: 0 for all done, 1 for needing a re-check. If not registered, the return value is ignored and should be zero.</p>
<p><b>See also</b></p>
<p><b>wl_event_loop_add_timer()</b></p> <h2>Member Function Documentation</h2> <h3>struct <b>wl_event_source</b> * wl_event_loop_add_fd (struct <b>wl_event_loop</b> * loop, int fd, uint32_t mask, <b>wl_event_loop_fd_func_t</b> func, void * data)</h3>
<p>Create a file descriptor event source</p>

<p><b>Parameters</b></p>
<p><i>loop</i> The event loop that will process the new source.
<br/>
<i>fd</i> The file descriptor to watch.
<br/>
<i>mask</i> A bitwise-or of which events to watch for: WL_EVENT_READABLE, WL_EVENT_WRITABLE.
<br/>
<i>func</i> The file descriptor dispatch function.
<br/>
<i>data</i> User data.</p>
<p><b>Returns</b></p>
<p>A new file descriptor event source.</p>
<p>The given file descriptor is initially watched for the events given in mask. This can be changed as needed with <b>wl_event_source_fd_update()</b>.</p>

<p>If it is possible that program execution causes the file descriptor to be read while leaving the data in a buffer without actually processing it, it may be necessary to register the file descriptor source to be re-checked, see <b>wl_event_source_check()</b>. This will ensure that the dispatch function gets called even if the file descriptor is not readable or writable anymore. This is especially useful with IPC libraries that automatically buffer incoming data, possibly as a side-effect of other operations.</p>

<p><b>See also</b></p>
<p><b>wl_event_loop_fd_func_t</b></p> <h3>struct <b>wl_event_source</b> * wl_event_loop_add_idle (struct <b>wl_event_loop</b> * loop, <b>wl_event_loop_idle_func_t</b> func, void * data)</h3>
<p>Create an idle task</p>

<p><b>Parameters</b></p>
<p><i>loop</i> The event loop that will process the new task.
<br/>
<i>func</i> The idle task dispatch function.
<br/>
<i>data</i> User data.</p>
<p><b>Returns</b></p>
<p>A new idle task (an event source).</p>
<p>Idle tasks are dispatched before <b>wl_event_loop_dispatch()</b> goes to sleep. See <b>wl_event_loop_dispatch()</b> for more details.</p>

<p>Idle tasks fire once, and are automatically destroyed right after the callback function has been called.</p>

<p>An idle task can be cancelled before the callback has been called by <b>wl_event_source_remove()</b>. Calling <b>wl_event_source_remove()</b> after or from within the callback results in undefined behaviour.</p>

<p><b>See also</b></p>
<p><b>wl_event_loop_idle_func_t</b></p> <h3>struct <b>wl_event_source</b> * wl_event_loop_add_signal (struct <b>wl_event_loop</b> * loop, int signal_number, <b>wl_event_loop_signal_func_t</b> func, void * data)</h3>
<p>Create a POSIX signal event source</p>

<p><b>Parameters</b></p>
<p><i>loop</i> The event loop that will process the new source.
<br/>
<i>signal_number</i> Number of the signal to watch for.
<br/>
<i>func</i> The signal dispatch function.
<br/>
<i>data</i> User data.</p>
<p><b>Returns</b></p>
<p>A new signal event source.</p>
<p>This function blocks the normal delivery of the given signal in the calling thread, and creates a &quot;watch&quot; for it. Signal delivery no longer happens asynchronously, but by <b>wl_event_loop_dispatch()</b> calling the dispatch callback function func.</p>

<p>It is the caller's responsibility to ensure that all other threads have also blocked the signal.</p>

<p><b>See also</b></p>
<p><b>wl_event_loop_signal_func_t</b></p> <h3>struct <b>wl_event_source</b> * wl_event_loop_add_timer (struct <b>wl_event_loop</b> * loop, <b>wl_event_loop_timer_func_t</b> func, void * data)</h3>
<p>Create a timer event source</p>

<p><b>Parameters</b></p>
<p><i>loop</i> The event loop that will process the new source.
<br/>
<i>func</i> The timer dispatch function.
<br/>
<i>data</i> User data.</p>
<p><b>Returns</b></p>
<p>A new timer event source.</p>
<p>The timer is initially disarmed. It needs to be armed with a call to <b>wl_event_source_timer_update()</b> before it can trigger a dispatch call.</p>

<p><b>See also</b></p>
<p><b>wl_event_loop_timer_func_t</b></p> <h3>void wl_event_source_check (struct <b>wl_event_source</b> * source)</h3>
<p>Mark event source to be re-checked</p>

<p><b>Parameters</b></p>
<p><i>source</i> The event source to be re-checked.</p>
<p>This function permanently marks the event source to be re-checked after the normal dispatch of sources in <b>wl_event_loop_dispatch()</b>. Re-checking will keep iterating over all such event sources until the dispatch function for them all returns zero.</p>

<p>Re-checking is used on sources that may become ready to dispatch as a side-effect of dispatching themselves or other event sources, including idle sources. Re-checking ensures all the incoming events have been fully drained before <b>wl_event_loop_dispatch()</b> returns.</p> <h3>int wl_event_source_fd_update (struct <b>wl_event_source</b> * source, uint32_t mask)</h3>
<p>Update a file descriptor source's event mask</p>

<p><b>Parameters</b></p>
<p><i>source</i> The file descriptor event source to update.
<br/>
<i>mask</i> The new mask, a bitwise-or of: WL_EVENT_READABLE, WL_EVENT_WRITABLE.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure.</p>
<p>This changes which events, readable and/or writable, cause the dispatch callback to be called on.</p>

<p>File descriptors are usually writable to begin with, so they do not need to be polled for writable until a write actually fails. When a write fails, the event mask can be changed to poll for readable and writable, delivering a dispatch callback when it is possible to write more. Once all data has been written, the mask can be changed to poll only for readable to avoid busy-looping on dispatch.</p>

<p><b>See also</b></p>
<p><b>wl_event_loop_add_fd()</b></p> <h3>int wl_event_source_remove (struct <b>wl_event_source</b> * source)</h3>
<p>Remove an event source from its event loop</p>

<p><b>Parameters</b></p>
<p><i>source</i> The event source to be removed.</p>
<p><b>Returns</b></p>
<p>Zero.</p>
<p>The event source is removed from the event loop it was created for, and is effectively destroyed. This invalidates source . The dispatch function of the source will no longer be called through this source.</p> <h3>int wl_event_source_timer_update (struct <b>wl_event_source</b> * source, int ms_delay)</h3>
<p>Arm or disarm a timer</p>

<p><b>Parameters</b></p>
<p><i>source</i> The timer event source to modify.
<br/>
<i>ms_delay</i> The timeout in milliseconds.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure.</p>
<p>If the timeout is zero, the timer is disarmed.</p>

<p>If the timeout is non-zero, the timer is set to expire after the given timeout in milliseconds. When the timer expires, the dispatch function set with <b>wl_event_loop_add_timer()</b> is called once from <b>wl_event_loop_dispatch()</b>. If another dispatch is desired after another expiry, <b>wl_event_source_timer_update()</b> needs to be called again.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
