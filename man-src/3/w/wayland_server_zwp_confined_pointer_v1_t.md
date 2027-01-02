---
title: "wayland_server_zwp_confined_pointer_v1_t(3)"
name: "wayland_server_zwp_confined_pointer_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_confined_pointer_v1_t/"
description: "wayland::server::zwp_confined_pointer_v1_t – confined pointer object"
---

<p>wayland::server::zwp_confined_pointer_v1_t – confined pointer object</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the confined pointer object std::function&lt; void(region_t)&gt; &amp; on_set_region ()
set a new confine region void confined (bool post=true)
pointer confined void unconfined (bool post=true)
pointer unconfined bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t confined_since_version = 1 Minimum protocol version required for the confined function. static constexpr std::uint32_t unconfined_since_version = 1 Minimum protocol version required for the unconfined function.</p><h2>Detailed Description</h2>
<p>confined pointer object</p>
<p>The wp_confined_pointer interface represents a confined pointer state.</p>

<p>This object will send the event 'confined' when the confinement is activated. Whenever the confinement is activated, it is guaranteed that the surface the pointer is confined to will already have received pointer focus and that the pointer will be within the region passed to the request creating this object. It is up to the compositor to decide whether this requires some user interaction and if the pointer will warp to within the passed region if outside.</p>

<p>To unconfine the pointer, send the destroy request. This will also destroy the wp_confined_pointer object.</p>

<p>If the compositor decides to unconfine the pointer the unconfined event is sent. The wp_confined_pointer object is at this point defunct and should be destroyed.</p>
<p>Definition at line <b>3002</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zwp_confined_pointer_v1_t::confined (bool post = true)</h3>
<p>pointer confined Notification that the pointer confinement of the seat's pointer is activated.</p>
<p>Definition at line <b>5509</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zwp_confined_pointer_v1_t::on_destroy ()</h3>
<p>destroy the confined pointer object Destroy the confined pointer object. If applicable, the compositor will unconfine the pointer.</p>
<p>Definition at line <b>5497</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>region_t</b>)&gt; &amp; zwp_confined_pointer_v1_t::on_set_region ()</h3>
<p>set a new confine region</p>
<p><b>Parameters</b></p>
<p><i>region</i> region of surface</p>
<p>Set a new region used to confine the pointer.</p>

<p>The new confine region is double-buffered. The new confine region will only take effect when the associated surface gets its pending state applied. See wl_surface.commit for details.</p>

<p>If the confinement is active when the new confinement region is applied and the pointer ends up outside of newly applied region, the pointer may warped to a position within the new confinement region. If warped, a wl_pointer.motion event will be emitted, but no wp_relative_pointer.relative_motion event.</p>

<p>The compositor may also, instead of using the new region, unconfine the pointer.</p>

<p>For details about the confine region, see wp_confined_pointer.</p>
<p>Definition at line <b>5503</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void zwp_confined_pointer_v1_t::unconfined (bool post = true)</h3>
<p>pointer unconfined Notification that the pointer confinement of the seat's pointer is no longer active. If this is a oneshot pointer confinement (see wp_pointer_constraints.lifetime) this object is now defunct and should be destroyed. If this is a persistent pointer confinement (see wp_pointer_constraints.lifetime) this pointer confinement may again reactivate in the future.</p>
<p>Definition at line <b>5514</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_confined_pointer_v1_t::confined_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>confined</b> function.</p>
<p>Definition at line <b>3070</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_confined_pointer_v1_t::unconfined_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>unconfined</b> function.</p>
<p>Definition at line <b>3086</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
