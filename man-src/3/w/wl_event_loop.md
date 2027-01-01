---
title: "wl_event_loop(3)"
name: "wl_event_loop"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_event_loop/"
description: "wl_event_loop – An event loop context."
---

<p>wl_event_loop – An event loop context.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-core.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>struct wl_event_loop * wl_event_loop_create (void)
void wl_event_loop_destroy (struct wl_event_loop *loop)
void wl_event_loop_dispatch_idle (struct wl_event_loop *loop)
int wl_event_loop_dispatch (struct wl_event_loop *loop, int timeout)
int wl_event_loop_get_fd (struct wl_event_loop *loop)
void wl_event_loop_add_destroy_listener (struct wl_event_loop *loop, struct wl_listener *listener)
struct wl_listener * wl_event_loop_get_destroy_listener (struct wl_event_loop *loop, wl_notify_func_t notify)</code></pre><h2>Detailed Description</h2>
<p>An event loop context.</p>
<p>Usually you create an event loop context, add sources to it, and call <b>wl_event_loop_dispatch()</b> in a loop to process events.</p>

<p><b>See also</b></p>
<p><b>wl_event_source</b></p> <h2>Member Function Documentation</h2> <h3>void wl_event_loop_add_destroy_listener (struct <b>wl_event_loop</b> * loop, struct <b>wl_listener</b> * listener)</h3>
<p>Register a destroy listener for an event loop context</p>

<p><b>Parameters</b></p>
<p><i>loop</i> The event loop context whose destruction to listen for.
<br/>
<i>listener</i> The listener with the callback to be called.</p>
<p><b>See also</b></p>
<p><b>wl_listener</b></p> <h3>struct <b>wl_event_loop</b> * wl_event_loop_create (void )</h3>
<p>Create a new event loop context</p>

<p><b>Returns</b></p>
<p>A new event loop context object.</p>
<p>This creates a new event loop context. Initially this context is empty. Event sources need to be explicitly added to it.</p>

<p>Normally the event loop is run by calling <b>wl_event_loop_dispatch()</b> in a loop until the program terminates. Alternatively, an event loop can be embedded in another event loop by its file descriptor, see <b>wl_event_loop_get_fd()</b>.</p> <h3>void wl_event_loop_destroy (struct <b>wl_event_loop</b> * loop)</h3>
<p>Destroy an event loop context</p>

<p><b>Parameters</b></p>
<p><i>loop</i> The event loop to be destroyed.</p>
<p>This emits the event loop destroy signal, closes the event loop file descriptor, and frees loop.</p>

<p>If the event loop has existing sources, those cannot be safely removed afterwards. Therefore one must call <b>wl_event_source_remove()</b> on all event sources before destroying the event loop context.</p> <h3>int wl_event_loop_dispatch (struct <b>wl_event_loop</b> * loop, int timeout)</h3>
<p>Wait for events and dispatch them</p>

<p><b>Parameters</b></p>
<p><i>loop</i> The event loop whose sources to wait for.
<br/>
<i>timeout</i> The polling timeout in milliseconds.</p>
<p><b>Returns</b></p>
<p>0 for success, -1 for polling (or timer update) error.</p>
<p>All the associated event sources are polled. This function blocks until any event source delivers an event (idle sources excluded), or the timeout expires. A timeout of -1 disables the timeout, causing the function to block indefinitely. A timeout of zero causes the poll to always return immediately.</p>

<p>All idle sources are dispatched before blocking. An idle source is destroyed when it is dispatched. After blocking, all other ready sources are dispatched. Then, idle sources are dispatched again, in case the dispatched events created idle sources. Finally, all sources marked with <b>wl_event_source_check()</b> are dispatched in a loop until their dispatch functions all return zero.</p> <h3>void wl_event_loop_dispatch_idle (struct <b>wl_event_loop</b> * loop)</h3>
<p>Dispatch the idle sources</p>

<p><b>Parameters</b></p>
<p><i>loop</i> The event loop whose idle sources are dispatched.</p>
<p><b>See also</b></p>
<p><b>wl_event_loop_add_idle()</b></p> <h3>struct <b>wl_listener</b> * wl_event_loop_get_destroy_listener (struct <b>wl_event_loop</b> * loop, <b>wl_notify_func_t</b> notify)</h3>
<p>Get the listener struct for the specified callback</p>

<p><b>Parameters</b></p>
<p><i>loop</i> The event loop context to inspect.
<br/>
<i>notify</i> The destroy callback to find.</p>
<p><b>Returns</b></p>
<p>The <b>wl_listener</b> registered to the event loop context with the given callback pointer.</p> <h3>int wl_event_loop_get_fd (struct <b>wl_event_loop</b> * loop)</h3>
<p>Get the event loop file descriptor</p>

<p><b>Parameters</b></p>
<p><i>loop</i> The event loop context.</p>
<p><b>Returns</b></p>
<p>The aggregate file descriptor.</p>
<p>This function returns the aggregate file descriptor, that represents all the event sources (idle sources excluded) associated with the given event loop context. When any event source makes an event available, it will be reflected in the aggregate file descriptor.</p>

<p>When the aggregate file descriptor delivers an event, one can call <b>wl_event_loop_dispatch()</b> on the event loop context to dispatch all the available events.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
