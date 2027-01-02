---
title: "wayland_server_zwp_keyboard_shortcuts_inhibit_manager_v1_t(3)"
name: "wayland_server_zwp_keyboard_shortcuts_inhibit_manager_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_keyboard_shortcuts_inhibit_manager_v1_t/"
description: "wayland::server::zwp_keyboard_shortcuts_inhibit_manager_v1_t – context object for keyboard grab_manager"
---

<p>wayland::server::zwp_keyboard_shortcuts_inhibit_manager_v1_t – context object for keyboard grab_manager</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the keyboard shortcuts inhibitor object std::function&lt; void(zwp_keyboard_shortcuts_inhibitor_v1_t, surface_t, seat_t)&gt; &amp; on_inhibit_shortcuts ()
create a new keyboard shortcuts inhibitor object void post_already_inhibited (std::string const &amp;msg)
Post error: the shortcuts are already inhibited for this surface. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>context object for keyboard grab_manager</p>
<p>A global interface used for inhibiting the compositor keyboard shortcuts.</p>
<p>Definition at line <b>1386</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zwp_keyboard_shortcuts_inhibit_manager_v1_t::on_destroy ()</h3>
<p>destroy the keyboard shortcuts inhibitor object Destroy the keyboard shortcuts inhibitor manager.</p>
<p>Definition at line <b>4827</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_keyboard_shortcuts_inhibitor_v1_t</b>, <b>surface_t</b>, <b>seat_t</b>)&gt; &amp; zwp_keyboard_shortcuts_inhibit_manager_v1_t::on_inhibit_shortcuts ()</h3>
<p>create a new keyboard shortcuts inhibitor object</p>
<p><b>Parameters</b></p>
<p><i>id</i>
<br/>
<i>surface</i> the surface that inhibits the keyboard shortcuts behavior
<br/>
<i>seat</i> the wl_seat for which keyboard shortcuts should be disabled</p>
<p>Create a new keyboard shortcuts inhibitor object associated with the given surface for the given seat.</p>

<p>If shortcuts are already inhibited for the specified seat and surface, a protocol error &quot;already_inhibited&quot; is raised by the compositor.</p>
<p>Definition at line <b>4833</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_keyboard_shortcuts_inhibit_manager_v1_t::post_already_inhibited (std::string const &amp; msg)</h3>
<p>Post error: the shortcuts are already inhibited for this surface.</p>
<p>Definition at line <b>4839</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
