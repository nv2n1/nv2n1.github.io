---
title: "wayland_server_pointer_t(3)"
name: "wayland_server_pointer_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_pointer_t/"
description: "wayland::server::pointer_t – pointer input device"
---

<p>wayland::server::pointer_t – pointer input device</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(uint32_t, surface_t, int32_t, int32_t)&gt; &amp; on_set_cursor ()
set the pointer surface std::function&lt; void()&gt; &amp; on_release ()
release the pointer object void enter (uint32_t serial, surface_t const &amp;surface, double surface_x, double surface_y, bool post=true)
enter event void leave (uint32_t serial, surface_t const &amp;surface, bool post=true)
leave event void motion (uint32_t time, double surface_x, double surface_y, bool post=true)
pointer motion event void button (uint32_t serial, uint32_t time, uint32_t button, pointer_button_state const &amp;state, bool post=true)
pointer button event void axis (uint32_t time, pointer_axis const &amp;axis, double value, bool post=true)
axis event void frame (bool post=true)
end of a pointer event sequence bool can_frame () const
Check whether the frame function is available with the currently bound version of the protocol. void axis_source (pointer_axis_source const &amp;axis_source, bool post=true)
axis source event bool can_axis_source () const
Check whether the axis_source function is available with the currently bound version of the protocol. void axis_stop (uint32_t time, pointer_axis const &amp;axis, bool post=true)
axis stop event bool can_axis_stop () const
Check whether the axis_stop function is available with the currently bound version of the protocol. void axis_discrete (pointer_axis const &amp;axis, int32_t discrete, bool post=true)
axis click event bool can_axis_discrete () const
Check whether the axis_discrete function is available with the currently bound version of the protocol. void axis_value120 (pointer_axis const &amp;axis, int32_t value120, bool post=true)
axis high-resolution scroll event bool can_axis_value120 () const
Check whether the axis_value120 function is available with the currently bound version of the protocol. void post_role (std::string const &amp;msg)
Post error: given wl_surface has another role. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t enter_since_version = 1 Minimum protocol version required for the enter function. static constexpr std::uint32_t leave_since_version = 1 Minimum protocol version required for the leave function. static constexpr std::uint32_t motion_since_version = 1 Minimum protocol version required for the motion function. static constexpr std::uint32_t button_since_version = 1 Minimum protocol version required for the button function. static constexpr std::uint32_t axis_since_version = 1 Minimum protocol version required for the axis function. static constexpr std::uint32_t frame_since_version = 5 Minimum protocol version required for the frame function. static constexpr std::uint32_t axis_source_since_version = 5 Minimum protocol version required for the axis_source function. static constexpr std::uint32_t axis_stop_since_version = 5 Minimum protocol version required for the axis_stop function. static constexpr std::uint32_t axis_discrete_since_version = 5 Minimum protocol version required for the axis_discrete function. static constexpr std::uint32_t axis_value120_since_version = 8 Minimum protocol version required for the axis_value120 function.</p><h2>Detailed Description</h2>
<p>pointer input device</p>
<p>The wl_pointer interface represents one or more input devices, such as mice, which control the pointer location and pointer_focus of a seat.</p>

<p>The wl_pointer interface generates motion, enter and leave events for the surfaces that the pointer is located over, and button and axis events for button presses, button releases and scrolling.</p>
<p>Definition at line <b>2810</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void pointer_t::axis (uint32_t time, pointer_axis const &amp; axis, double value, bool post = true)</h3>
<p>axis event</p>
<p><b>Parameters</b></p>
<p><i>time</i> timestamp with millisecond granularity
<br/>
<i>axis</i> axis type
<br/>
<i>value</i> length of vector in surface-local coordinate space</p>
<p>Scroll and other axis notifications.</p>

<p>For scroll events (vertical and horizontal scroll axes), the value parameter is the length of a vector along the specified axis in a coordinate space identical to those of motion events, representing a relative movement along the specified axis.</p>

<p>For devices that support movements non-parallel to axes multiple axis events will be emitted.</p>

<p>When applicable, for example for touch pads, the server can choose to emit scroll events where the motion vector is equivalent to a motion event vector.</p>

<p>When applicable, a client can transform its content relative to the scroll distance.</p>
<p>Definition at line <b>2688</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void pointer_t::axis_discrete (pointer_axis const &amp; axis, int32_t discrete, bool post = true)</h3>
<p>axis click event</p>
<p><b>Parameters</b></p>
<p><i>axis</i> axis type
<br/>
<i>discrete</i> number of steps</p>
<p>Discrete step information for scroll and other axes.</p>

<p>This event carries the axis value of the wl_pointer.axis event in discrete steps (e.g. mouse wheel clicks).</p>

<p>This event is deprecated with wl_pointer version 8 - this event is not sent to clients supporting version 8 or later.</p>

<p>This event does not occur on its own, it is coupled with a wl_pointer.axis event that represents this axis value on a continuous scale. The protocol guarantees that each axis_discrete event is always followed by exactly one axis event with the same axis number within the same wl_pointer.frame. Note that the protocol allows for other events to occur between the axis_discrete and its coupled axis event, including other axis_discrete or axis events.</p>

<p>This event is optional; continuous scrolling devices like two-finger scrolling on touchpads do not have discrete steps and do not generate this event.</p>

<p>The discrete value carries the directional information. e.g. a value of -2 is two steps towards the negative direction of this axis.</p>

<p>The axis number is identical to the axis number in the associated axis event.</p>

<p>The order of wl_pointer.axis_discrete and wl_pointer.axis_source is not guaranteed.</p>
<p>Definition at line <b>2723</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void pointer_t::axis_source (pointer_axis_source const &amp; axis_source, bool post = true)</h3>
<p>axis source event</p>
<p><b>Parameters</b></p>
<p><i>axis_source</i> source of the axis event</p>
<p>Source information for scroll and other axes.</p>

<p>This event does not occur on its own. It is sent before a wl_pointer.frame event and carries the source information for all events within that frame.</p>

<p>The source specifies how this event was generated. If the source is wl_pointer.axis_source.finger, a wl_pointer.axis_stop event will be sent when the user lifts the finger off the device.</p>

<p>If the source is wl_pointer.axis_source.wheel, wl_pointer.axis_source.wheel_tilt or wl_pointer.axis_source.continuous, a wl_pointer.axis_stop event may or may not be sent. Whether a compositor sends an axis_stop event for these sources is hardware-specific and implementation-dependent; clients must not rely on receiving an axis_stop event for these scroll sources and should treat scroll sequences from these scroll sources as unterminated by default.</p>

<p>This event is optional. If the source is unknown for a particular axis event sequence, no event is sent. Only one wl_pointer.axis_source event is permitted per frame.</p>

<p>The order of wl_pointer.axis_discrete and wl_pointer.axis_source is not guaranteed.</p>
<p>Definition at line <b>2703</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void pointer_t::axis_stop (uint32_t time, pointer_axis const &amp; axis, bool post = true)</h3>
<p>axis stop event</p>
<p><b>Parameters</b></p>
<p><i>time</i> timestamp with millisecond granularity
<br/>
<i>axis</i> the axis stopped with this event</p>
<p>Stop notification for scroll and other axes.</p>

<p>For some wl_pointer.axis_source types, a wl_pointer.axis_stop event is sent to notify a client that the axis sequence has terminated. This enables the client to implement kinetic scrolling. See the wl_pointer.axis_source documentation for information on when this event may be generated.</p>

<p>Any wl_pointer.axis events with the same axis_source after this event should be considered as the start of a new axis motion.</p>

<p>The timestamp is to be interpreted identical to the timestamp in the wl_pointer.axis event. The timestamp value may be the same as a preceding wl_pointer.axis event.</p>
<p>Definition at line <b>2713</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void pointer_t::axis_value120 (pointer_axis const &amp; axis, int32_t value120, bool post = true)</h3>
<p>axis high-resolution scroll event</p>
<p><b>Parameters</b></p>
<p><i>axis</i> axis type
<br/>
<i>value120</i> scroll distance as fraction of 120</p>
<p>Discrete high-resolution scroll information.</p>

<p>This event carries high-resolution wheel scroll information, with each multiple of 120 representing one logical scroll step (a wheel detent). For example, an axis_value120 of 30 is one quarter of a logical scroll step in the positive direction, a value120 of -240 are two logical scroll steps in the negative direction within the same hardware event. Clients that rely on discrete scrolling should accumulate the value120 to multiples of 120 before processing the event.</p>

<p>The value120 must not be zero.</p>

<p>This event replaces the wl_pointer.axis_discrete event in clients supporting wl_pointer version 8 or later.</p>

<p>Where a wl_pointer.axis_source event occurs in the same wl_pointer.frame, the axis source applies to this event.</p>

<p>The order of wl_pointer.axis_value120 and wl_pointer.axis_source is not guaranteed.</p>
<p>Definition at line <b>2733</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void pointer_t::button (uint32_t serial, uint32_t time, uint32_t button, pointer_button_state const &amp; state, bool post = true)</h3>
<p>pointer button event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the button event
<br/>
<i>time</i> timestamp with millisecond granularity
<br/>
<i>button</i> button that produced the event
<br/>
<i>state</i> physical state of the button</p>
<p>Mouse button click and release notifications.</p>

<p>The location of the click is given by the last motion or enter event. The time argument is a timestamp with millisecond granularity, with an undefined base.</p>

<p>The button is a button code as defined in the Linux kernel's linux/input-event-codes.h header file, e.g. BTN_LEFT.</p>

<p>Any 16-bit button code value is reserved for future additions to the kernel's event code list. All other button codes above 0xFFFF are currently undefined but may be used in future versions of this protocol.</p>
<p>Definition at line <b>2683</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>bool pointer_t::can_axis_discrete () const</h3>
<p>Check whether the <b>axis_discrete</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2728</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>bool pointer_t::can_axis_source () const</h3>
<p>Check whether the <b>axis_source</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2708</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>bool pointer_t::can_axis_stop () const</h3>
<p>Check whether the <b>axis_stop</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2718</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>bool pointer_t::can_axis_value120 () const</h3>
<p>Check whether the <b>axis_value120</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2738</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>bool pointer_t::can_frame () const</h3>
<p>Check whether the <b>frame</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2698</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void pointer_t::enter (uint32_t serial, <b>surface_t</b> const &amp; surface, double surface_x, double surface_y, bool post = true)</h3>
<p>enter event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the enter event
<br/>
<i>surface</i> surface entered by the pointer
<br/>
<i>surface_x</i> surface-local x coordinate
<br/>
<i>surface_y</i> surface-local y coordinate</p>
<p>Notification that this seat's pointer is focused on a certain surface.</p>

<p>When a seat's focus enters a surface, the pointer image is undefined and a client should respond to this event by setting an appropriate pointer image with the set_cursor request.</p>
<p>Definition at line <b>2668</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void pointer_t::frame (bool post = true)</h3>
<p>end of a pointer event sequence Indicates the end of a set of events that logically belong together. A client is expected to accumulate the data in all events within the frame before proceeding.</p>

<p>All wl_pointer events before a wl_pointer.frame event belong logically together. For example, in a diagonal scroll motion the compositor will send an optional wl_pointer.axis_source event, two wl_pointer.axis events (horizontal and vertical) and finally a wl_pointer.frame event. The client may use this information to calculate a diagonal vector for scrolling.</p>

<p>When multiple wl_pointer.axis events occur within the same frame, the motion vector is the combined motion of all events. When a wl_pointer.axis and a wl_pointer.axis_stop event occur within the same frame, this indicates that axis movement in one axis has stopped but continues in the other axis. When multiple wl_pointer.axis_stop events occur within the same frame, this indicates that these axes stopped in the same instance.</p>

<p>A wl_pointer.frame event is sent for every logical event group, even if the group only contains a single wl_pointer event. Specifically, a client may get a sequence: motion, frame, button, frame, axis, frame, axis_stop, frame.</p>

<p>The wl_pointer.enter and wl_pointer.leave events are logical events generated by the compositor and not the hardware. These events are also grouped by a wl_pointer.frame. When a pointer moves from one surface to another, a compositor should group the wl_pointer.leave event within the same wl_pointer.frame. However, a client must not rely on wl_pointer.leave and wl_pointer.enter being in the same wl_pointer.frame. Compositor-specific policies may require the wl_pointer.leave and wl_pointer.enter event being split across multiple wl_pointer.frame groups.</p>
<p>Definition at line <b>2693</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void pointer_t::leave (uint32_t serial, <b>surface_t</b> const &amp; surface, bool post = true)</h3>
<p>leave event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the leave event
<br/>
<i>surface</i> surface left by the pointer</p>
<p>Notification that this seat's pointer is no longer focused on a certain surface.</p>

<p>The leave notification is sent before the enter notification for the new focus.</p>
<p>Definition at line <b>2673</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void pointer_t::motion (uint32_t time, double surface_x, double surface_y, bool post = true)</h3>
<p>pointer motion event</p>
<p><b>Parameters</b></p>
<p><i>time</i> timestamp with millisecond granularity
<br/>
<i>surface_x</i> surface-local x coordinate
<br/>
<i>surface_y</i> surface-local y coordinate</p>
<p>Notification of pointer location change. The arguments surface_x and surface_y are the location relative to the focused surface.</p>
<p>Definition at line <b>2678</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; pointer_t::on_release ()</h3>
<p>release the pointer object Using this request a client can tell the server that it is not going to use the pointer object anymore.</p>

<p>This request destroys the pointer proxy object, so clients must not call wl_pointer_destroy() after using this request.</p>
<p>Definition at line <b>2662</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, <b>surface_t</b>, int32_t, int32_t)&gt; &amp; pointer_t::on_set_cursor ()</h3>
<p>set the pointer surface</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the enter event
<br/>
<i>surface</i> pointer surface
<br/>
<i>hotspot_x</i> surface-local x coordinate
<br/>
<i>hotspot_y</i> surface-local y coordinate</p>
<p>Set the pointer surface, i.e., the surface that contains the pointer image (cursor). This request gives the surface the role of a cursor. If the surface already has another role, it raises a protocol error.</p>

<p>The cursor actually changes only if the pointer focus for this device is one of the requesting client's surfaces or the surface parameter is the current pointer surface. If there was a previous surface set with this request it is replaced. If surface is NULL, the pointer image is hidden.</p>

<p>The parameters hotspot_x and hotspot_y define the position of the pointer surface relative to the pointer location. Its top-left corner is always at (x, y) - (hotspot_x, hotspot_y), where (x, y) are the coordinates of the pointer location, in surface-local coordinates.</p>

<p>On surface.attach requests to the pointer surface, hotspot_x and hotspot_y are decremented by the x and y parameters passed to the request. Attach must be confirmed by wl_surface.commit as usual.</p>

<p>The hotspot can also be updated by passing the currently set pointer surface to this request with new values for hotspot_x and hotspot_y.</p>

<p>The current and pending input regions of the wl_surface are cleared, and wl_surface.set_input_region is ignored until the wl_surface is no longer used as the cursor. When the use as a cursor ends, the current and pending input regions become undefined, and the wl_surface is unmapped.</p>

<p>The serial parameter must match the latest wl_pointer.enter serial number sent to the client. Otherwise the request will be ignored.</p>
<p>Definition at line <b>2656</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>void pointer_t::post_role (std::string const &amp; msg)</h3>
<p>Post error: given wl_surface has another role.</p>
<p>Definition at line <b>2743</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::pointer_t::axis_discrete_since_version = 5 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>axis_discrete</b> function.</p>
<p>Definition at line <b>3163</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::pointer_t::axis_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>axis</b> function.</p>
<p>Definition at line <b>3001</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::pointer_t::axis_source_since_version = 5 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>axis_source</b> function.</p>
<p>Definition at line <b>3086</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::pointer_t::axis_stop_since_version = 5 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>axis_stop</b> function.</p>
<p>Definition at line <b>3117</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::pointer_t::axis_value120_since_version = 8 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>axis_value120</b> function.</p>
<p>Definition at line <b>3201</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::pointer_t::button_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>button</b> function.</p>
<p>Definition at line <b>2972</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::pointer_t::enter_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>enter</b> function.</p>
<p>Definition at line <b>2911</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::pointer_t::frame_since_version = 5 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>frame</b> function.</p>
<p>Definition at line <b>3045</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::pointer_t::leave_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>leave</b> function.</p>
<p>Definition at line <b>2928</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::pointer_t::motion_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>motion</b> function.</p>
<p>Definition at line <b>2944</b> of file <b>wayland-server-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
