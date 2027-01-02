---
title: "wayland_event_queue_t(3)"
name: "wayland_event_queue_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_event_queue_t/"
description: "wayland::event_queue_t – A queue for proxy_t object events."
---

<p>wayland::event_queue_t – A queue for <b>proxy_t</b> object events.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client.hpp&gt;</code></pre><p>Inherits wayland::detail::refcounted_wrapper&lt; wl_event_queue &gt;.</p><h2>Detailed Description</h2>
<p>A queue for <b>proxy_t</b> object events.</p>
<p>Event queues allows the events on a display to be handled in a thread-safe manner. See <b>display_t</b> for details.</p>
<p>Definition at line <b>65</b> of file <b>wayland-client.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
