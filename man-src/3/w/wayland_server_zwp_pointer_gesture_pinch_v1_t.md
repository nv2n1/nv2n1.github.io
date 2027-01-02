---
title: "wayland_server_zwp_pointer_gesture_pinch_v1_t(3)"
name: "wayland_server_zwp_pointer_gesture_pinch_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_pointer_gesture_pinch_v1_t/"
description: "wayland::server::zwp_pointer_gesture_pinch_v1_t – a pinch gesture object"
---

<p>wayland::server::zwp_pointer_gesture_pinch_v1_t – a pinch gesture object</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the pinch gesture object void begin (uint32_t serial, uint32_t time, surface_t const &amp;surface, uint32_t fingers, bool post=true)
multi-finger pinch begin void update (uint32_t time, double dx, double dy, double scale, double rotation, bool post=true)
multi-finger pinch motion void end (uint32_t serial, uint32_t time, int32_t cancelled, bool post=true)
multi-finger pinch end bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t begin_since_version = 1 Minimum protocol version required for the begin function. static constexpr std::uint32_t update_since_version = 1 Minimum protocol version required for the update function. static constexpr std::uint32_t end_since_version = 1 Minimum protocol version required for the end function.</p><h2>Detailed Description</h2>
<p>a pinch gesture object</p>
<p>A pinch gesture object notifies a client about a multi-finger pinch gesture detected on an indirect input device such as a touchpad. The gesture is usually initiated by multiple fingers moving towards each other or away from each other, or by two or more fingers rotating around a logical center of gravity. The precise conditions of when such a gesture is detected are implementation-dependent.</p>

<p>A gesture consists of three stages: begin, update (optional) and end. There cannot be multiple simultaneous hold, pinch or swipe gestures on a same pointer/seat, how compositors prevent these situations is implementation-dependent.</p>

<p>A gesture may be cancelled by the compositor or the hardware. Clients should not consider performing permanent or irreversible actions until the end of a gesture has been received.</p>
<p>Definition at line <b>3313</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zwp_pointer_gesture_pinch_v1_t::begin (uint32_t serial, uint32_t time, <b>surface_t</b> const &amp; surface, uint32_t fingers, bool post = true)</h3>
<p>multi-finger pinch begin</p>
<p><b>Parameters</b></p>
<p><i>serial</i>
<br/>
<i>time</i> timestamp with millisecond granularity
<br/>
<i>surface</i>
<br/>
<i>fingers</i> number of fingers</p>
<p>This event is sent when a multi-finger pinch gesture is detected on the device.</p>
<p>Definition at line <b>5675</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_pointer_gesture_pinch_v1_t::end (uint32_t serial, uint32_t time, int32_t cancelled, bool post = true)</h3>
<p>multi-finger pinch end</p>
<p><b>Parameters</b></p>
<p><i>serial</i>
<br/>
<i>time</i> timestamp with millisecond granularity
<br/>
<i>cancelled</i> 1 if the gesture was cancelled, 0 otherwise</p>
<p>This event is sent when a multi-finger pinch gesture ceases to be valid. This may happen when one or more fingers are lifted or the gesture is cancelled.</p>

<p>When a gesture is cancelled, the client should undo state changes caused by this gesture. What causes a gesture to be cancelled is implementation-dependent.</p>
<p>Definition at line <b>5685</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zwp_pointer_gesture_pinch_v1_t::on_destroy ()</h3>
<p>destroy the pinch gesture object</p>
<p>Definition at line <b>5669</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void zwp_pointer_gesture_pinch_v1_t::update (uint32_t time, double dx, double dy, double scale, double rotation, bool post = true)</h3>
<p>multi-finger pinch motion</p>
<p><b>Parameters</b></p>
<p><i>time</i> timestamp with millisecond granularity
<br/>
<i>dx</i> delta x coordinate in surface coordinate space
<br/>
<i>dy</i> delta y coordinate in surface coordinate space
<br/>
<i>scale</i> scale relative to the initial finger position
<br/>
<i>rotation</i> angle in degrees cw relative to the previous event</p>
<p>This event is sent when a multi-finger pinch gesture changes the position of the logical center, the rotation or the relative scale.</p>

<p>The dx and dy coordinates are relative coordinates in the surface coordinate space of the logical center of the gesture.</p>

<p>The scale factor is an absolute scale compared to the pointer_gesture_pinch.begin event, e.g. a scale of 2 means the fingers are now twice as far apart as on pointer_gesture_pinch.begin.</p>

<p>The rotation is the relative angle in degrees clockwise compared to the previous pointer_gesture_pinch.begin or pointer_gesture_pinch.update event.</p>
<p>Definition at line <b>5680</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_pointer_gesture_pinch_v1_t::begin_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>begin</b> function.</p>
<p>Definition at line <b>3358</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_pointer_gesture_pinch_v1_t::end_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>end</b> function.</p>
<p>Definition at line <b>3405</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_pointer_gesture_pinch_v1_t::update_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>update</b> function.</p>
<p>Definition at line <b>3385</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
