---
title: "wayland_server_zwp_input_timestamps_manager_v1_t(3)"
name: "wayland_server_zwp_input_timestamps_manager_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_input_timestamps_manager_v1_t/"
description: "wayland::server::zwp_input_timestamps_manager_v1_t – context object for high-resolution input timestamps"
---

<p>wayland::server::zwp_input_timestamps_manager_v1_t – context object for high-resolution input timestamps</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the input timestamps manager object std::function&lt; void(zwp_input_timestamps_v1_t, keyboard_t)&gt; &amp; on_get_keyboard_timestamps ()
subscribe to high-resolution keyboard timestamp events std::function&lt; void(zwp_input_timestamps_v1_t, pointer_t)&gt; &amp; on_get_pointer_timestamps ()
subscribe to high-resolution pointer timestamp events std::function&lt; void(zwp_input_timestamps_v1_t, touch_t)&gt; &amp; on_get_touch_timestamps ()
subscribe to high-resolution touch timestamp events bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>context object for high-resolution input timestamps</p>
<p>A global interface used for requesting high-resolution timestamps for input events.</p>
<p>Definition at line <b>1216</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
<p>Retrieve the interface name (class) of a resource object.</p>

<p><b>Returns</b></p>
<p>Interface name of the resource object.</p> <h3>client_t wayland::server::resource_t::get_client () const [inherited]</h3>
<p>Get the associated client</p>

<p><b>Returns</b></p>
<p>the client that owns the resource.</p> <h3>uint32_t wayland::server::resource_t::get_id () const [inherited]</h3>
<p>Get the internal ID of the resource</p>

<p><b>Returns</b></p>
<p>the internal ID of the resource</p> <h3>unsigned int wayland::server::resource_t::get_version () const [inherited]</h3>
<p>Get interface version</p>

<p><b>Returns</b></p>
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zwp_input_timestamps_manager_v1_t::on_destroy ()</h3>
<p>destroy the input timestamps manager object Informs the server that the client will no longer be using this protocol object. Existing objects created by this object are not affected.</p>
<p>Definition at line <b>4721</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_input_timestamps_v1_t</b>, <b>keyboard_t</b>)&gt; &amp; zwp_input_timestamps_manager_v1_t::on_get_keyboard_timestamps ()</h3>
<p>subscribe to high-resolution keyboard timestamp events</p>
<p><b>Parameters</b></p>
<p><i>id</i>
<br/>
<i>keyboard</i> the wl_keyboard object for which to get timestamp events</p>
<p>Creates a new input timestamps object that represents a subscription to high-resolution timestamp events for all wl_keyboard events that carry a timestamp.</p>

<p>If the associated wl_keyboard object is invalidated, either through client action (e.g. release) or server-side changes, the input timestamps object becomes inert and the client should destroy it by calling zwp_input_timestamps_v1.destroy.</p>
<p>Definition at line <b>4727</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_input_timestamps_v1_t</b>, <b>pointer_t</b>)&gt; &amp; zwp_input_timestamps_manager_v1_t::on_get_pointer_timestamps ()</h3>
<p>subscribe to high-resolution pointer timestamp events</p>
<p><b>Parameters</b></p>
<p><i>id</i>
<br/>
<i>pointer</i> the wl_pointer object for which to get timestamp events</p>
<p>Creates a new input timestamps object that represents a subscription to high-resolution timestamp events for all wl_pointer events that carry a timestamp.</p>

<p>If the associated wl_pointer object is invalidated, either through client action (e.g. release) or server-side changes, the input timestamps object becomes inert and the client should destroy it by calling zwp_input_timestamps_v1.destroy.</p>
<p>Definition at line <b>4733</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_input_timestamps_v1_t</b>, <b>touch_t</b>)&gt; &amp; zwp_input_timestamps_manager_v1_t::on_get_touch_timestamps ()</h3>
<p>subscribe to high-resolution touch timestamp events</p>
<p><b>Parameters</b></p>
<p><i>id</i>
<br/>
<i>touch</i> the wl_touch object for which to get timestamp events</p>
<p>Creates a new input timestamps object that represents a subscription to high-resolution timestamp events for all wl_touch events that carry a timestamp.</p>

<p>If the associated wl_touch object becomes invalid, either through client action (e.g. release) or server-side changes, the input timestamps object becomes inert and the client should destroy it by calling zwp_input_timestamps_v1.destroy.</p>
<p>Definition at line <b>4739</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
