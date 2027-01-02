---
title: "wayland_server_zwp_locked_pointer_v1_t(3)"
name: "wayland_server_zwp_locked_pointer_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_locked_pointer_v1_t/"
description: "wayland::server::zwp_locked_pointer_v1_t – receive relative pointer motion events"
---

<p>wayland::server::zwp_locked_pointer_v1_t – receive relative pointer motion events</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the locked pointer object std::function&lt; void(double, double)&gt; &amp; on_set_cursor_position_hint ()
set the pointer cursor position hint std::function&lt; void(region_t)&gt; &amp; on_set_region ()
set a new lock region void locked (bool post=true)
lock activation event void unlocked (bool post=true)
lock deactivation event bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t locked_since_version = 1 Minimum protocol version required for the locked function. static constexpr std::uint32_t unlocked_since_version = 1 Minimum protocol version required for the unlocked function.</p><h2>Detailed Description</h2>
<p>receive relative pointer motion events</p>
<p>The wp_locked_pointer interface represents a locked pointer state.</p>

<p>While the lock of this object is active, the wl_pointer objects of the associated seat will not emit any wl_pointer.motion events.</p>

<p>This object will send the event 'locked' when the lock is activated. Whenever the lock is activated, it is guaranteed that the locked surface will already have received pointer focus and that the pointer will be within the region passed to the request creating this object.</p>

<p>To unlock the pointer, send the destroy request. This will also destroy the wp_locked_pointer object.</p>

<p>If the compositor decides to unlock the pointer the unlocked event is sent. See wp_locked_pointer.unlock for details.</p>

<p>When unlocking, the compositor may warp the cursor position to the set cursor position hint. If it does, it will not result in any relative motion events emitted via wp_relative_pointer.</p>

<p>If the surface the lock was requested on is destroyed and the lock is not yet activated, the wp_locked_pointer object is now defunct and must be destroyed.</p>
<p>Definition at line <b>2881</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void zwp_locked_pointer_v1_t::locked (bool post = true)</h3>
<p>lock activation event Notification that the pointer lock of the seat's pointer is activated.</p>
<p>Definition at line <b>5450</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_locked_pointer_v1_t::on_destroy ()</h3>
<p>destroy the locked pointer object Destroy the locked pointer object. If applicable, the compositor will unlock the pointer.</p>
<p>Definition at line <b>5432</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(double, double)&gt; &amp; zwp_locked_pointer_v1_t::on_set_cursor_position_hint ()</h3>
<p>set the pointer cursor position hint</p>
<p><b>Parameters</b></p>
<p><i>surface_x</i> surface-local x coordinate
<br/>
<i>surface_y</i> surface-local y coordinate</p>
<p>Set the cursor position hint relative to the top left corner of the surface.</p>

<p>If the client is drawing its own cursor, it should update the position hint to the position of its own cursor. A compositor may use this information to warp the pointer upon unlock in order to avoid pointer jumps.</p>

<p>The cursor position hint is double buffered. The new hint will only take effect when the associated surface gets it pending state applied. See wl_surface.commit for details.</p>
<p>Definition at line <b>5438</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>region_t</b>)&gt; &amp; zwp_locked_pointer_v1_t::on_set_region ()</h3>
<p>set a new lock region</p>
<p><b>Parameters</b></p>
<p><i>region</i> region of surface</p>
<p>Set a new region used to lock the pointer.</p>

<p>The new lock region is double-buffered. The new lock region will only take effect when the associated surface gets its pending state applied. See wl_surface.commit for details.</p>

<p>For details about the lock region, see wp_locked_pointer.</p>
<p>Definition at line <b>5444</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void zwp_locked_pointer_v1_t::unlocked (bool post = true)</h3>
<p>lock deactivation event Notification that the pointer lock of the seat's pointer is no longer active. If this is a oneshot pointer lock (see wp_pointer_constraints.lifetime) this object is now defunct and should be destroyed. If this is a persistent pointer lock (see wp_pointer_constraints.lifetime) this pointer lock may again reactivate in the future.</p>
<p>Definition at line <b>5455</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_locked_pointer_v1_t::locked_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>locked</b> function.</p>
<p>Definition at line <b>2959</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_locked_pointer_v1_t::unlocked_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>unlocked</b> function.</p>
<p>Definition at line <b>2975</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
