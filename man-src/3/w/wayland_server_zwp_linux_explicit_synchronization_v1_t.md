---
title: "wayland_server_zwp_linux_explicit_synchronization_v1_t(3)"
name: "wayland_server_zwp_linux_explicit_synchronization_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_linux_explicit_synchronization_v1_t/"
description: "wayland::server::zwp_linux_explicit_synchronization_v1_t – protocol for providing explicit synchronization"
---

<p>wayland::server::zwp_linux_explicit_synchronization_v1_t – protocol for providing explicit synchronization</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy explicit synchronization factory object std::function&lt; void(zwp_linux_surface_synchronization_v1_t, surface_t)&gt; &amp; on_get_synchronization ()
extend surface interface for explicit synchronization void post_synchronization_exists (std::string const &amp;msg)
Post error: the surface already has a synchronization object associated. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>protocol for providing explicit synchronization</p>
<p>This global is a factory interface, allowing clients to request explicit synchronization for buffers on a per-surface basis.</p>

<p>See zwp_linux_surface_synchronization_v1 for more information.</p>

<p>This interface is derived from Chromium's zcr_linux_explicit_synchronization_v1.</p>

<p>Warning! The protocol described in this file is experimental and backward incompatible changes may be made. Backward compatible changes may be added together with the corresponding interface version bump. Backward incompatible changes are done by bumping the version number in the protocol and interface names and resetting the interface version. Once the protocol is to be declared stable, the 'z' prefix and the version number in the protocol and interface names are removed and the interface version number is reset.</p>
<p>Definition at line <b>2349</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zwp_linux_explicit_synchronization_v1_t::on_destroy ()</h3>
<p>destroy explicit synchronization factory object Destroy this explicit synchronization factory object. Other objects, including zwp_linux_surface_synchronization_v1 objects created by this factory, shall not be affected by this request.</p>
<p>Definition at line <b>5198</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_linux_surface_synchronization_v1_t</b>, <b>surface_t</b>)&gt; &amp; zwp_linux_explicit_synchronization_v1_t::on_get_synchronization ()</h3>
<p>extend surface interface for explicit synchronization</p>
<p><b>Parameters</b></p>
<p><i>id</i> the new synchronization interface id
<br/>
<i>surface</i> the surface</p>
<p>Instantiate an interface extension for the given wl_surface to provide explicit synchronization.</p>

<p>If the given wl_surface already has an explicit synchronization object associated, the synchronization_exists protocol error is raised.</p>

<p>Graphics APIs, like EGL or Vulkan, that manage the buffer queue and commits of a wl_surface themselves, are likely to be using this extension internally. If a client is using such an API for a wl_surface, it should not directly use this extension on that surface, to avoid raising a synchronization_exists protocol error.</p>
<p>Definition at line <b>5204</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>void zwp_linux_explicit_synchronization_v1_t::post_synchronization_exists (std::string const &amp; msg)</h3>
<p>Post error: the surface already has a synchronization object associated.</p>
<p>Definition at line <b>5210</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
