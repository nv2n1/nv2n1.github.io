---
title: "wayland_server_zwp_xwayland_keyboard_grab_manager_v1_t(3)"
name: "wayland_server_zwp_xwayland_keyboard_grab_manager_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_xwayland_keyboard_grab_manager_v1_t/"
description: "wayland::server::zwp_xwayland_keyboard_grab_manager_v1_t – context object for keyboard grab manager"
---

<p>wayland::server::zwp_xwayland_keyboard_grab_manager_v1_t – context object for keyboard grab manager</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the keyboard grab manager std::function&lt; void(zwp_xwayland_keyboard_grab_v1_t, surface_t, seat_t)&gt; &amp; on_grab_keyboard ()
grab the keyboard to a surface bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>context object for keyboard grab manager</p>
<p>A global interface used for grabbing the keyboard.</p>
<p>Definition at line <b>10017</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zwp_xwayland_keyboard_grab_manager_v1_t::on_destroy ()</h3>
<p>destroy the keyboard grab manager Destroy the keyboard grab manager.</p>
<p>Definition at line <b>8733</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_xwayland_keyboard_grab_v1_t</b>, <b>surface_t</b>, <b>seat_t</b>)&gt; &amp; zwp_xwayland_keyboard_grab_manager_v1_t::on_grab_keyboard ()</h3>
<p>grab the keyboard to a surface</p>
<p><b>Parameters</b></p>
<p><i>id</i>
<br/>
<i>surface</i> surface to report keyboard events to
<br/>
<i>seat</i> the seat for which the keyboard should be grabbed</p>
<p>The grab_keyboard request asks for a grab of the keyboard, forcing the keyboard focus for the given seat upon the given surface.</p>

<p>The protocol provides no guarantee that the grab is ever satisfied, and does not require the compositor to send an error if the grab cannot ever be satisfied. It is thus possible to request a keyboard grab that will never be effective.</p>

<p>The protocol:</p>

<p>does not guarantee that the grab itself is applied for a surface, the grab request may be silently ignored by the compositor, does not guarantee that any events are sent to this client even if the grab is applied to a surface, does not guarantee that events sent to this client are exhaustive, a compositor may filter some events for its own consumption, does not guarantee that events sent to this client are continuous, a compositor may change and reroute keyboard events while the grab is nominally active.</p>
<p>Definition at line <b>8739</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
