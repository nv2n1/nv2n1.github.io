---
title: "wayland_server_zwp_pointer_constraints_v1_t(3)"
name: "wayland_server_zwp_pointer_constraints_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_pointer_constraints_v1_t/"
description: "wayland::server::zwp_pointer_constraints_v1_t – constrain the movement of a pointer"
---

<p>wayland::server::zwp_pointer_constraints_v1_t – constrain the movement of a pointer</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the pointer constraints manager object std::function&lt; void(zwp_locked_pointer_v1_t, surface_t, pointer_t, region_t, zwp_pointer_constraints_v1_lifetime)&gt; &amp; on_lock_pointer ()
lock pointer to a position std::function&lt; void(zwp_confined_pointer_v1_t, surface_t, pointer_t, region_t, zwp_pointer_constraints_v1_lifetime)&gt; &amp; on_confine_pointer ()
confine pointer to a region void post_already_constrained (std::string const &amp;msg)
Post error: pointer constraint already requested on that surface. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>constrain the movement of a pointer</p>
<p>The global interface exposing pointer constraining functionality. It exposes two requests: lock_pointer for locking the pointer to its position, and confine_pointer for locking the pointer to a region.</p>

<p>The lock_pointer and confine_pointer requests create the objects wp_locked_pointer and wp_confined_pointer respectively, and the client can use these objects to interact with the lock.</p>

<p>For any surface, only one lock or confinement may be active across all wl_pointer objects of the same seat. If a lock or confinement is requested when another lock or confinement is active or requested on the same surface and with any of the wl_pointer objects of the same seat, an 'already_constrained' error will be raised.</p>
<p>Definition at line <b>2711</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void(<b>zwp_confined_pointer_v1_t</b>, <b>surface_t</b>, <b>pointer_t</b>, <b>region_t</b>, zwp_pointer_constraints_v1_lifetime)&gt; &amp; zwp_pointer_constraints_v1_t::on_confine_pointer ()</h3>
<p>confine pointer to a region</p>
<p><b>Parameters</b></p>
<p><i>id</i>
<br/>
<i>surface</i> surface to lock pointer to
<br/>
<i>pointer</i> the pointer that should be confined
<br/>
<i>region</i> region of surface
<br/>
<i>lifetime</i> confinement lifetime</p>
<p>The confine_pointer request lets the client request to confine the pointer cursor to a given region. This request may not take effect immediately; in the future, when the compositor deems implementation- specific constraints are satisfied, the pointer confinement will be activated and the compositor sends a confined event.</p>

<p>The intersection of the region passed with this request and the input region of the surface is used to determine where the pointer must be in order for the confinement to activate. It is up to the compositor whether to warp the pointer or require some kind of user interaction for the confinement to activate. If the region is null the surface input region is used.</p>

<p>The request will create a new object wp_confined_pointer which is used to interact with the confinement as well as receive updates about its state. See the the description of wp_confined_pointer for further information.</p>
<p>Definition at line <b>5382</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_pointer_constraints_v1_t::on_destroy ()</h3>
<p>destroy the pointer constraints manager object Used by the client to notify the server that it will no longer use this pointer constraints object.</p>
<p>Definition at line <b>5370</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_locked_pointer_v1_t</b>, <b>surface_t</b>, <b>pointer_t</b>, <b>region_t</b>, zwp_pointer_constraints_v1_lifetime)&gt; &amp; zwp_pointer_constraints_v1_t::on_lock_pointer ()</h3>
<p>lock pointer to a position</p>
<p><b>Parameters</b></p>
<p><i>id</i>
<br/>
<i>surface</i> surface to lock pointer to
<br/>
<i>pointer</i> the pointer that should be locked
<br/>
<i>region</i> region of surface
<br/>
<i>lifetime</i> lock lifetime</p>
<p>The lock_pointer request lets the client request to disable movements of the virtual pointer (i.e. the cursor), effectively locking the pointer to a position. This request may not take effect immediately; in the future, when the compositor deems implementation-specific constraints are satisfied, the pointer lock will be activated and the compositor sends a locked event.</p>

<p>The protocol provides no guarantee that the constraints are ever satisfied, and does not require the compositor to send an error if the constraints cannot ever be satisfied. It is thus possible to request a lock that will never activate.</p>

<p>There may not be another pointer constraint of any kind requested or active on the surface for any of the wl_pointer objects of the seat of the passed pointer when requesting a lock. If there is, an error will be raised. See general pointer lock documentation for more details.</p>

<p>The intersection of the region passed with this request and the input region of the surface is used to determine where the pointer must be in order for the lock to activate. It is up to the compositor whether to warp the pointer or require some kind of user interaction for the lock to activate. If the region is null the surface input region is used.</p>

<p>A surface may receive pointer focus without the lock being activated.</p>

<p>The request creates a new object wp_locked_pointer which is used to interact with the lock as well as receive updates about its state. See the the description of wp_locked_pointer for further information.</p>

<p>Note that while a pointer is locked, the wl_pointer objects of the corresponding seat will not emit any wl_pointer.motion events, but relative motion events will still be emitted via wp_relative_pointer objects of the same seat. wl_pointer.axis and wl_pointer.button events are unaffected.</p>
<p>Definition at line <b>5376</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_pointer_constraints_v1_t::post_already_constrained (std::string const &amp; msg)</h3>
<p>Post error: pointer constraint already requested on that surface.</p>
<p>Definition at line <b>5388</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
