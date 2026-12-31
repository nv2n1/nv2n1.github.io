---
title: "wl_listener(3)"
name: "wl_listener"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_listener/"
description: "wl_listener – A single listener for Wayland signals."
---

<p>wl_listener – A single listener for Wayland signals.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-core.h&gt;</code></pre><h3>Data Fields</h3><p>struct wl_list link wl_notify_func_t notify</p><h2>Detailed Description</h2>
<p>A single listener for Wayland signals.</p>
<p><b>wl_listener</b> provides the means to listen for <b>wl_signal</b> notifications. Many Wayland objects use <b>wl_listener</b> for notification of significant events like object destruction.</p>

<p>Clients should create <b>wl_listener</b> objects manually and can register them as listeners to signals using wl_signal_add(), assuming the signal is directly accessible. For opaque structs like <b>wl_event_loop</b>, adding a listener should be done through provided accessor methods. A listener can only listen to one signal at a time.</p>

<pre>struct wl_listener your_listener;
your_listener.notify = your_callback_method;
// Direct access
wl_signal_add(&amp;some_object-&gt;destroy_signal, &amp;your_listener);
// Accessor access
wl_event_loop *loop = ...;
wl_event_loop_add_destroy_listener(loop, &amp;your_listener);</pre>
<p>If the listener is part of a larger struct, <b>wl_container_of</b> can be used to retrieve a pointer to it:</p>

<pre>void your_listener(struct wl_listener *listener, void *data)
{
        struct your_data *data;
        your_data = wl_container_of(listener, data, your_member_name);
}</pre>
<p>If you need to remove a listener from a signal, use wl_list_remove().</p>

<pre>wl_list_remove(&amp;your_listener.link);</pre>
<p><b>See also</b></p>
<p><b>wl_signal</b></p> <h2>Field Documentation</h2> <h3>struct <b>wl_list</b> wl_listener::link</h3>
<p>Part of <b>wl_signal::listener_list</b></p> <h3><b>wl_notify_func_t</b> wl_listener::notify</h3>
<p>Callback function pointer</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
