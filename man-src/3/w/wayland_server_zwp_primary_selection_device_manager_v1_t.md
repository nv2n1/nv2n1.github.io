---
title: "wayland_server_zwp_primary_selection_device_manager_v1_t(3)"
name: "wayland_server_zwp_primary_selection_device_manager_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_primary_selection_device_manager_v1_t/"
description: "wayland::server::zwp_primary_selection_device_manager_v1_t – X primary selection emulation."
---

<p>wayland::server::zwp_primary_selection_device_manager_v1_t – X primary selection emulation.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(zwp_primary_selection_source_v1_t)&gt; &amp; on_create_source ()
create a new primary selection source std::function&lt; void(zwp_primary_selection_device_v1_t, seat_t)&gt; &amp; on_get_device ()
create a new primary selection device std::function&lt; void()&gt; &amp; on_destroy ()
destroy the primary selection device manager bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>X primary selection emulation.</p>
<p>The primary selection device manager is a singleton global object that provides access to the primary selection. It allows to create wp_primary_selection_source objects, as well as retrieving the per-seat wp_primary_selection_device objects.</p>
<p>Definition at line <b>3524</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void(<b>zwp_primary_selection_source_v1_t</b>)&gt; &amp; zwp_primary_selection_device_manager_v1_t::on_create_source ()</h3>
<p>create a new primary selection source</p>
<p><b>Parameters</b></p>
<p><i>id</i></p>
<p>Create a new primary selection source.</p>
<p>Definition at line <b>5778</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_primary_selection_device_manager_v1_t::on_destroy ()</h3>
<p>destroy the primary selection device manager Destroy the primary selection device manager.</p>
<p>Definition at line <b>5790</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(zwp_primary_selection_device_v1_t, <b>seat_t</b>)&gt; &amp; zwp_primary_selection_device_manager_v1_t::on_get_device ()</h3>
<p>create a new primary selection device</p>
<p><b>Parameters</b></p>
<p><i>id</i>
<br/>
<i>seat</i></p>
<p>Create a new data device for a given seat.</p>
<p>Definition at line <b>5784</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
