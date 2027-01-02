---
title: "wayland_server_touch_t(3)"
name: "wayland_server_touch_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_touch_t/"
description: "wayland::server::touch_t – touchscreen input device"
---

<p>wayland::server::touch_t – touchscreen input device</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_release ()
release the touch object void down (uint32_t serial, uint32_t time, surface_t const &amp;surface, int32_t id, double x, double y, bool post=true)
touch down event and beginning of a touch sequence void up (uint32_t serial, uint32_t time, int32_t id, bool post=true)
end of a touch event sequence void motion (uint32_t time, int32_t id, double x, double y, bool post=true)
update of touch point coordinates void frame (bool post=true)
end of touch frame event void cancel (bool post=true)
touch session cancelled void shape (int32_t id, double major, double minor, bool post=true)
update shape of touch point bool can_shape () const
Check whether the shape function is available with the currently bound version of the protocol. void orientation (int32_t id, double orientation, bool post=true)
update orientation of touch point bool can_orientation () const
Check whether the orientation function is available with the currently bound version of the protocol. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t down_since_version = 1 Minimum protocol version required for the down function. static constexpr std::uint32_t up_since_version = 1 Minimum protocol version required for the up function. static constexpr std::uint32_t motion_since_version = 1 Minimum protocol version required for the motion function. static constexpr std::uint32_t frame_since_version = 1 Minimum protocol version required for the frame function. static constexpr std::uint32_t cancel_since_version = 1 Minimum protocol version required for the cancel function. static constexpr std::uint32_t shape_since_version = 6 Minimum protocol version required for the shape function. static constexpr std::uint32_t orientation_since_version = 6 Minimum protocol version required for the orientation function.</p><h2>Detailed Description</h2>
<p>touchscreen input device</p>
<p>The wl_touch interface represents a touchscreen associated with a seat.</p>

<p>Touch interactions can consist of one or more contacts. For each contact, a series of events is generated, starting with a down event, followed by zero or more motion events, and ending with an up event. Events relating to the same contact point can be identified by the ID of the sequence.</p>
<p>Definition at line <b>3492</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>bool touch_t::can_orientation () const</h3>
<p>Check whether the <b>orientation</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2906</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>bool touch_t::can_shape () const</h3>
<p>Check whether the <b>shape</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2896</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void touch_t::cancel (bool post = true)</h3>
<p>touch session cancelled Sent if the compositor decides the touch stream is a global gesture. No further events are sent to the clients from that particular gesture. Touch cancellation applies to all touch points currently active on this client's surface. The client is responsible for finalizing the touch points, future touch points on this surface may reuse the touch point ID.</p>
<p>Definition at line <b>2886</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void touch_t::down (uint32_t serial, uint32_t time, <b>surface_t</b> const &amp; surface, int32_t id, double x, double y, bool post = true)</h3>
<p>touch down event and beginning of a touch sequence</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the touch down event
<br/>
<i>time</i> timestamp with millisecond granularity
<br/>
<i>surface</i> surface touched
<br/>
<i>id</i> the unique ID of this touch point
<br/>
<i>x</i> surface-local x coordinate
<br/>
<i>y</i> surface-local y coordinate</p>
<p>A new touch point has appeared on the surface. This touch point is assigned a unique ID. Future events from this touch point reference this ID. The ID ceases to be valid after a touch up event and may be reused in the future.</p>
<p>Definition at line <b>2866</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void touch_t::frame (bool post = true)</h3>
<p>end of touch frame event Indicates the end of a set of events that logically belong together. A client is expected to accumulate the data in all events within the frame before proceeding.</p>

<p>A wl_touch.frame terminates at least one event but otherwise no guarantee is provided about the set of events within a frame. A client must assume that any state not updated in a frame is unchanged from the previously known state.</p>
<p>Definition at line <b>2881</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void touch_t::motion (uint32_t time, int32_t id, double x, double y, bool post = true)</h3>
<p>update of touch point coordinates</p>
<p><b>Parameters</b></p>
<p><i>time</i> timestamp with millisecond granularity
<br/>
<i>id</i> the unique ID of this touch point
<br/>
<i>x</i> surface-local x coordinate
<br/>
<i>y</i> surface-local y coordinate</p>
<p>A touch point has changed coordinates.</p>
<p>Definition at line <b>2876</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; touch_t::on_release ()</h3>
<p>release the touch object</p>
<p>Definition at line <b>2860</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void touch_t::orientation (int32_t id, double orientation, bool post = true)</h3>
<p>update orientation of touch point</p>
<p><b>Parameters</b></p>
<p><i>id</i> the unique ID of this touch point
<br/>
<i>orientation</i> angle between major axis and positive surface y-axis in degrees</p>
<p>Sent when a touchpoint has changed its orientation.</p>

<p>This event does not occur on its own. It is sent before a wl_touch.frame event and carries the new shape information for any previously reported, or new touch points of that frame.</p>

<p>Other events describing the touch point such as wl_touch.down, wl_touch.motion or wl_touch.shape may be sent within the same wl_touch.frame. A client should treat these events as a single logical touch point update. The order of wl_touch.shape, wl_touch.orientation and wl_touch.motion is not guaranteed. A wl_touch.down event is guaranteed to occur before the first wl_touch.orientation event for this touch ID but both events may occur within the same wl_touch.frame.</p>

<p>The orientation describes the clockwise angle of a touchpoint's major axis to the positive surface y-axis and is normalized to the -180 to +180 degree range. The granularity of orientation depends on the touch device, some devices only support binary rotation values between 0 and 90 degrees.</p>

<p>This event is only sent by the compositor if the touch device supports orientation reports.</p>
<p>Definition at line <b>2901</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void touch_t::shape (int32_t id, double major, double minor, bool post = true)</h3>
<p>update shape of touch point</p>
<p><b>Parameters</b></p>
<p><i>id</i> the unique ID of this touch point
<br/>
<i>major</i> length of the major axis in surface-local coordinates
<br/>
<i>minor</i> length of the minor axis in surface-local coordinates</p>
<p>Sent when a touchpoint has changed its shape.</p>

<p>This event does not occur on its own. It is sent before a wl_touch.frame event and carries the new shape information for any previously reported, or new touch points of that frame.</p>

<p>Other events describing the touch point such as wl_touch.down, wl_touch.motion or wl_touch.orientation may be sent within the same wl_touch.frame. A client should treat these events as a single logical touch point update. The order of wl_touch.shape, wl_touch.orientation and wl_touch.motion is not guaranteed. A wl_touch.down event is guaranteed to occur before the first wl_touch.shape event for this touch ID but both events may occur within the same wl_touch.frame.</p>

<p>A touchpoint shape is approximated by an ellipse through the major and minor axis length. The major axis length describes the longer diameter of the ellipse, while the minor axis length describes the shorter diameter. Major and minor are orthogonal and both are specified in surface-local coordinates. The center of the ellipse is always at the touchpoint location as reported by wl_touch.down or wl_touch.move.</p>

<p>This event is only sent by the compositor if the touch device supports shape reports. The client has to make reasonable assumptions about the shape if it did not receive this event.</p>
<p>Definition at line <b>2891</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void touch_t::up (uint32_t serial, uint32_t time, int32_t id, bool post = true)</h3>
<p>end of a touch event sequence</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the touch up event
<br/>
<i>time</i> timestamp with millisecond granularity
<br/>
<i>id</i> the unique ID of this touch point</p>
<p>The touch point has disappeared. No further events will be sent for this touch point and the touch point's ID is released and may be reused in a future touch down event.</p>
<p>Definition at line <b>2871</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::touch_t::cancel_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>cancel</b> function.</p>
<p>Definition at line <b>3606</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::touch_t::down_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>down</b> function.</p>
<p>Definition at line <b>3541</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::touch_t::frame_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>frame</b> function.</p>
<p>Definition at line <b>3590</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::touch_t::motion_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>motion</b> function.</p>
<p>Definition at line <b>3572</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::touch_t::orientation_since_version = 6 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>orientation</b> function.</p>
<p>Definition at line <b>3684</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::touch_t::shape_since_version = 6 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>shape</b> function.</p>
<p>Definition at line <b>3644</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::touch_t::up_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>up</b> function.</p>
<p>Definition at line <b>3557</b> of file <b>wayland-server-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
