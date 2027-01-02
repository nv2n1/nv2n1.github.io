---
title: "wayland_server_zwp_pointer_gesture_hold_v1_t(3)"
name: "wayland_server_zwp_pointer_gesture_hold_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_pointer_gesture_hold_v1_t/"
description: "wayland::server::zwp_pointer_gesture_hold_v1_t – a hold gesture object"
---

<p>wayland::server::zwp_pointer_gesture_hold_v1_t – a hold gesture object</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the hold gesture object void begin (uint32_t serial, uint32_t time, surface_t const &amp;surface, uint32_t fingers, bool post=true)
multi-finger hold begin bool can_begin () const
Check whether the begin function is available with the currently bound version of the protocol. void end (uint32_t serial, uint32_t time, int32_t cancelled, bool post=true)
multi-finger hold end bool can_end () const
Check whether the end function is available with the currently bound version of the protocol. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t begin_since_version = 3 Minimum protocol version required for the begin function. static constexpr std::uint32_t end_since_version = 3 Minimum protocol version required for the end function.</p><h2>Detailed Description</h2>
<p>a hold gesture object</p>
<p>A hold gesture object notifies a client about a single- or multi-finger hold gesture detected on an indirect input device such as a touchpad. The gesture is usually initiated by one or more fingers being held down without significant movement. The precise conditions of when such a gesture is detected are implementation-dependent.</p>

<p>In particular, this gesture may be used to cancel kinetic scrolling.</p>

<p>A hold gesture consists of two stages: begin and end. Unlike pinch and swipe there is no update stage. There cannot be multiple simultaneous hold, pinch or swipe gestures on a same pointer/seat, how compositors prevent these situations is implementation-dependent.</p>

<p>A gesture may be cancelled by the compositor or the hardware. Clients should not consider performing permanent or irreversible actions until the end of a gesture has been received.</p>
<p>Definition at line <b>3433</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zwp_pointer_gesture_hold_v1_t::begin (uint32_t serial, uint32_t time, <b>surface_t</b> const &amp; surface, uint32_t fingers, bool post = true)</h3>
<p>multi-finger hold begin</p>
<p><b>Parameters</b></p>
<p><i>serial</i>
<br/>
<i>time</i> timestamp with millisecond granularity
<br/>
<i>surface</i>
<br/>
<i>fingers</i> number of fingers</p>
<p>This event is sent when a hold gesture is detected on the device.</p>
<p>Definition at line <b>5727</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>bool zwp_pointer_gesture_hold_v1_t::can_begin () const</h3>
<p>Check whether the <b>begin</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>5732</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>bool zwp_pointer_gesture_hold_v1_t::can_end () const</h3>
<p>Check whether the <b>end</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>5742</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_pointer_gesture_hold_v1_t::end (uint32_t serial, uint32_t time, int32_t cancelled, bool post = true)</h3>
<p>multi-finger hold end</p>
<p><b>Parameters</b></p>
<p><i>serial</i>
<br/>
<i>time</i> timestamp with millisecond granularity
<br/>
<i>cancelled</i> 1 if the gesture was cancelled, 0 otherwise</p>
<p>This event is sent when a hold gesture ceases to be valid. This may happen when the holding fingers are lifted or the gesture is cancelled, for example if the fingers move past an implementation-defined threshold, the finger count changes or the hold gesture changes into a different type of gesture.</p>

<p>When a gesture is cancelled, the client may need to undo state changes caused by this gesture. What causes a gesture to be cancelled is implementation-dependent.</p>
<p>Definition at line <b>5737</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zwp_pointer_gesture_hold_v1_t::on_destroy ()</h3>
<p>destroy the hold gesture object</p>
<p>Definition at line <b>5721</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_pointer_gesture_hold_v1_t::begin_since_version = 3 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>begin</b> function.</p>
<p>Definition at line <b>3477</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_pointer_gesture_hold_v1_t::end_since_version = 3 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>end</b> function.</p>
<p>Definition at line <b>3504</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
