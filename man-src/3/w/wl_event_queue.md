---
title: "wl_event_queue(3)"
name: "wl_event_queue"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_event_queue/"
description: "wl_event_queue – A queue for wl_proxy object events."
---

<p>wl_event_queue – A queue for <b>wl_proxy</b> object events.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-core.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>void wl_event_queue_destroy (struct wl_event_queue *queue)</code></pre><h2>Detailed Description</h2>
<p>A queue for <b>wl_proxy</b> object events.</p>
<p>Event queues allows the events on a display to be handled in a thread-safe manner. See <b>wl_display</b> for details.</p> <h2>Member Function Documentation</h2> <h3>void wl_event_queue_destroy (struct <b>wl_event_queue</b> * queue)</h3>
<p>Destroy an event queue</p>

<p><b>Parameters</b></p>
<p><i>queue</i> The event queue to be destroyed</p>
<p>Destroy the given event queue. Any pending event on that queue is discarded.</p>

<p>The <b>wl_display</b> object used to create the queue should not be destroyed until all event queues created with it are destroyed with this function.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
