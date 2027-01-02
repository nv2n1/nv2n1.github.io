---
title: "wayland_server_zwp_pointer_gestures_v1_t(3)"
name: "wayland_server_zwp_pointer_gestures_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_pointer_gestures_v1_t/"
description: "wayland::server::zwp_pointer_gestures_v1_t – touchpad gestures"
---

<p>wayland::server::zwp_pointer_gestures_v1_t – touchpad gestures</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(zwp_pointer_gesture_swipe_v1_t, pointer_t)&gt; &amp; on_get_swipe_gesture ()
get swipe gesture std::function&lt; void(zwp_pointer_gesture_pinch_v1_t, pointer_t)&gt; &amp; on_get_pinch_gesture ()
get pinch gesture std::function&lt; void()&gt; &amp; on_release ()
destroy the pointer gesture object std::function&lt; void(zwp_pointer_gesture_hold_v1_t, pointer_t)&gt; &amp; on_get_hold_gesture ()
get hold gesture bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>touchpad gestures</p>
<p>A global interface to provide semantic touchpad gestures for a given pointer.</p>

<p>Three gestures are currently supported: swipe, pinch, and hold. Pinch and swipe gestures follow a three-stage cycle: begin, update, end, hold gestures follow a two-stage cycle: begin and end. All gestures are identified by a unique id.</p>

<p>Warning! The protocol described in this file is experimental and backward incompatible changes may be made. Backward compatible changes may be added together with the corresponding interface version bump. Backward incompatible changes are done by bumping the version number in the protocol and interface names and resetting the interface version. Once the protocol is to be declared stable, the 'z' prefix and the version number in the protocol and interface names are removed and the interface version number is reset.</p>
<p>Definition at line <b>3113</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void(<b>zwp_pointer_gesture_hold_v1_t</b>, <b>pointer_t</b>)&gt; &amp; zwp_pointer_gestures_v1_t::on_get_hold_gesture ()</h3>
<p>get hold gesture</p>
<p><b>Parameters</b></p>
<p><i>id</i>
<br/>
<i>pointer</i></p>
<p>Create a hold gesture object. See the wl_pointer_gesture_hold interface for details.</p>
<p>Definition at line <b>5571</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_pointer_gesture_pinch_v1_t</b>, <b>pointer_t</b>)&gt; &amp; zwp_pointer_gestures_v1_t::on_get_pinch_gesture ()</h3>
<p>get pinch gesture</p>
<p><b>Parameters</b></p>
<p><i>id</i>
<br/>
<i>pointer</i></p>
<p>Create a pinch gesture object. See the wl_pointer_gesture_pinch interface for details.</p>
<p>Definition at line <b>5559</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_pointer_gesture_swipe_v1_t</b>, <b>pointer_t</b>)&gt; &amp; zwp_pointer_gestures_v1_t::on_get_swipe_gesture ()</h3>
<p>get swipe gesture</p>
<p><b>Parameters</b></p>
<p><i>id</i>
<br/>
<i>pointer</i></p>
<p>Create a swipe gesture object. See the wl_pointer_gesture_swipe interface for details.</p>
<p>Definition at line <b>5553</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_pointer_gestures_v1_t::on_release ()</h3>
<p>destroy the pointer gesture object Destroy the pointer gesture object. Swipe, pinch and hold objects created via this gesture object remain valid.</p>
<p>Definition at line <b>5565</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
