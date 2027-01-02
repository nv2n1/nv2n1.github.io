---
title: "wayland_touch_t(3)"
name: "wayland_touch_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_touch_t/"
description: "wayland::touch_t – touchscreen input device"
---

<p>wayland::touch_t – touchscreen input device</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void release () release the touch object bool can_release () const Check whether the release function is available with the currently bound version of the protocol. std::function&lt; void(uint32_t, uint32_t, surface_t, int32_t, double, double)&gt; &amp; on_down () touch down event and beginning of a touch sequence std::function&lt; void(uint32_t, uint32_t, int32_t)&gt; &amp; on_up () end of a touch event sequence std::function&lt; void(uint32_t, int32_t, double, double)&gt; &amp; on_motion () update of touch point coordinates std::function&lt; void()&gt; &amp; on_frame () end of touch frame event std::function&lt; void()&gt; &amp; on_cancel () touch session cancelled std::function&lt; void(int32_t, double, double)&gt; &amp; on_shape () update shape of touch point std::function&lt; void(int32_t, double)&gt; &amp; on_orientation () update orientation of touch point uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t release_since_version = 3 Minimum protocol version required for the release function.</p><h2>Detailed Description</h2>
<p>touchscreen input device</p>
<p>The wl_touch interface represents a touchscreen associated with a seat.</p>

<p>Touch interactions can consist of one or more contacts. For each contact, a series of events is generated, starting with a down event, followed by zero or more motion events, and ending with an up event. Events relating to the same contact point can be identified by the ID of the sequence.</p>
<p>Definition at line <b>3298</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
<p>Underlying wl_proxy type and properties of a <b>proxy_t</b> that affect construction, destruction, and event handling</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>standard </i></b></dt> 
<dd>C pointer is a standard type compatible with wl_proxy*. Events are dispatched and it is destructed when the <b>proxy_t</b> is destructed. User data is set.</dd> 
<dt><b><i>display </i></b></dt> 
<dd>C pointer is a wl_display*. No events are dispatched, wl_display_disconnect is called when the <b>proxy_t</b> is destructed. User data is set.</dd> 
<dt><b><i>foreign </i></b></dt> 
<dd>C pointer is a standard type compatible with wl_proxy*, but another library owns it and it should not be touched in a way that could affect the operation of the other library. No events are dispatched, wl_proxy_destroy is not called when the <b>proxy_t</b> is destructed, user data is not touched. Consequently, there is no reference counting for the <b>proxy_t</b>. Lifetime of such wrappers should preferably be short to minimize the chance that the owning library decides to destroy the wl_proxy.</dd> 
<dt><b><i>proxy_wrapper </i></b></dt> 
<dd>C pointer is a wl_proxy* that was constructed with wl_proxy_create_wrapper. No events are dispatched, wl_proxy_wrapper_destroy is called when the <b>proxy_t</b> is destroyed. Reference counting is active. A reference to the <b>proxy_t</b> creating this proxy wrapper is held to extend its lifetime until after the proxy wrapper is destroyed.</dd>
</dl>
<p>Definition at line <b>117</b> of file <b>wayland-client.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>wl_proxy * wayland::proxy_t::c_ptr () const [inherited]</h3>
<p>Get a pointer to the underlying C struct.</p>
<p><b>Returns</b></p>
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>bool touch_t::can_release () const</h3>
<p>Check whether the <b>release</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>3243</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
<p>Get the interface name (class) of a proxy object.</p>
<p><b>Returns</b></p>
<p>The interface name of the object associated with the proxy</p> <h3>uint32_t wayland::proxy_t::get_id () const [inherited]</h3>
<p>Get the id of a proxy object.</p>
<p><b>Returns</b></p>
<p>The id the object associated with the proxy</p> <h3>uint32_t wayland::proxy_t::get_version () const [inherited]</h3>
<p>Get the protocol object version of a proxy object. Gets the protocol object version of a proxy object, or 0 if the proxy was created with unversioned API.</p>

<p>A returned value of 0 means that no version information is available, so the caller must make safe assumptions about the object's real version.</p>

<p><b>display_t</b> will always return version 0.</p>

<p><b>Returns</b></p>
<p>The protocol object version of the proxy or 0</p> <h3><b>wrapper_type</b> wayland::proxy_t::get_wrapper_type () const [inline], [inherited]</h3>
<p>Get the type of a proxy object.</p>
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; touch_t::on_cancel ()</h3>
<p>touch session cancelled Sent if the compositor decides the touch stream is a global gesture. No further events are sent to the clients from that particular gesture. Touch cancellation applies to all touch points currently active on this client's surface. The client is responsible for finalizing the touch points, future touch points on this surface may reuse the touch point ID.</p>
<p>Definition at line <b>3269</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t, <b>surface_t</b>, int32_t, double, double)&gt; &amp; touch_t::on_down ()</h3>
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
<p>Definition at line <b>3249</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; touch_t::on_frame ()</h3>
<p>end of touch frame event Indicates the end of a set of events that logically belong together. A client is expected to accumulate the data in all events within the frame before proceeding.</p>

<p>A wl_touch.frame terminates at least one event but otherwise no guarantee is provided about the set of events within a frame. A client must assume that any state not updated in a frame is unchanged from the previously known state.</p>
<p>Definition at line <b>3264</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, int32_t, double, double)&gt; &amp; touch_t::on_motion ()</h3>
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
<p>Definition at line <b>3259</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(int32_t, double)&gt; &amp; touch_t::on_orientation ()</h3>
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
<p>Definition at line <b>3279</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(int32_t, double, double)&gt; &amp; touch_t::on_shape ()</h3>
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
<p>Definition at line <b>3274</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t, int32_t)&gt; &amp; touch_t::on_up ()</h3>
<p>end of a touch event sequence</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the touch up event
<br/>
<i>time</i> timestamp with millisecond granularity
<br/>
<i>id</i> the unique ID of this touch point</p>
<p>The touch point has disappeared. No further events will be sent for this touch point and the touch point's ID is released and may be reused in a future touch down event.</p>
<p>Definition at line <b>3254</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void touch_t::release ()</h3>
<p>release the touch object</p>
<p>Definition at line <b>3238</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::touch_t::release_since_version = 3 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>release</b> function.</p>
<p>Definition at line <b>3334</b> of file <b>wayland-client-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
