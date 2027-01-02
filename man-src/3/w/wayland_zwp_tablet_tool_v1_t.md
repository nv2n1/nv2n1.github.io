---
title: "wayland_zwp_tablet_tool_v1_t(3)"
name: "wayland_zwp_tablet_tool_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_zwp_tablet_tool_v1_t/"
description: "wayland::zwp_tablet_tool_v1_t – a physical tablet tool"
---

<p>wayland::zwp_tablet_tool_v1_t – a physical tablet tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void set_cursor (uint32_t serial, surface_t const &amp;surface, int32_t hotspot_x, int32_t hotspot_y) set the tablet tool's surface std::function&lt; void(zwp_tablet_tool_v1_type)&gt; &amp; on_type () tool type std::function&lt; void(uint32_t, uint32_t)&gt; &amp; on_hardware_serial () unique hardware serial number of the tool std::function&lt; void(uint32_t, uint32_t)&gt; &amp; on_hardware_id_wacom () hardware id notification in Wacom's format std::function&lt; void(zwp_tablet_tool_v1_capability)&gt; &amp; on_capability () tool capability notification std::function&lt; void()&gt; &amp; on_done () tool description events sequence complete std::function&lt; void()&gt; &amp; on_removed () tool removed std::function&lt; void(uint32_t, zwp_tablet_v1_t, surface_t)&gt; &amp; on_proximity_in () proximity in event std::function&lt; void()&gt; &amp; on_proximity_out () proximity out event std::function&lt; void(uint32_t)&gt; &amp; on_down () tablet tool is making contact std::function&lt; void()&gt; &amp; on_up () tablet tool is no longer making contact std::function&lt; void(double, double)&gt; &amp; on_motion () motion event std::function&lt; void(uint32_t)&gt; &amp; on_pressure () pressure change event std::function&lt; void(uint32_t)&gt; &amp; on_distance () distance change event std::function&lt; void(int32_t, int32_t)&gt; &amp; on_tilt () tilt change event std::function&lt; void(int32_t)&gt; &amp; on_rotation () z-rotation change event std::function&lt; void(int32_t)&gt; &amp; on_slider () Slider position change event. std::function&lt; void(int32_t, int32_t)&gt; &amp; on_wheel () Wheel delta event. std::function&lt; void(uint32_t, uint32_t, zwp_tablet_tool_v1_button_state)&gt; &amp; on_button () button event std::function&lt; void(uint32_t)&gt; &amp; on_frame () frame event uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t set_cursor_since_version = 1 Minimum protocol version required for the set_cursor function.</p><h2>Detailed Description</h2>
<p>a physical tablet tool</p>
<p>An object that represents a physical tool that has been, or is currently in use with a tablet in this seat. Each wp_tablet_tool object stays valid until the client destroys it; the compositor reuses the wp_tablet_tool object to indicate that the object's respective physical tool has come into proximity of a tablet again.</p>

<p>A wp_tablet_tool object's relation to a physical tool depends on the tablet's ability to report serial numbers. If the tablet supports this capability, then the object represents a specific physical tool and can be identified even when used on multiple tablets.</p>

<p>A tablet tool has a number of static characteristics, e.g. tool type, hardware_serial and capabilities. These capabilities are sent in an event sequence after the wp_tablet_seat.tool_added event before any actual events from this tool. This initial event sequence is terminated by a wp_tablet_tool.done event.</p>

<p>Tablet tool events are grouped by wp_tablet_tool.frame events. Any events received before a wp_tablet_tool.frame event should be considered part of the same hardware state change.</p>
<p>Definition at line <b>3668</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t, zwp_tablet_tool_v1_button_state)&gt; &amp; zwp_tablet_tool_v1_t::on_button ()</h3>
<p>button event</p>
<p><b>Parameters</b></p>
<p><i>serial</i>
<br/>
<i>button</i> The button whose state has changed
<br/>
<i>state</i> Whether the button was pressed or released</p>
<p>Sent whenever a button on the tool is pressed or released.</p>

<p>If a button is held down when the tool moves in or out of proximity, button events are generated by the compositor. See wp_tablet_tool.proximity_in and wp_tablet_tool.proximity_out for details.</p>
<p>Definition at line <b>7001</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(zwp_tablet_tool_v1_capability)&gt; &amp; zwp_tablet_tool_v1_t::on_capability ()</h3>
<p>tool capability notification</p>
<p><b>Parameters</b></p>
<p><i>capability</i> the capability</p>
<p>This event notifies the client of any capabilities of this tool, beyond the main set of x/y axes and tip up/down detection.</p>

<p>One event is sent for each extra capability available on this tool.</p>

<p>This event is sent in the initial burst of events before the wp_tablet_tool.done event.</p>
<p>Definition at line <b>6931</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; zwp_tablet_tool_v1_t::on_distance ()</h3>
<p>distance change event</p>
<p><b>Parameters</b></p>
<p><i>distance</i> The current distance value</p>
<p>Sent whenever the distance axis on a tool changes. The value of this event is normalized to a value between 0 and 65535.</p>

<p>Note that distance may be nonzero even when a tool is not in logical contact. See the down and up events for more details.</p>
<p>Definition at line <b>6976</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_tablet_tool_v1_t::on_done ()</h3>
<p>tool description events sequence complete This event signals the end of the initial burst of descriptive events. A client may consider the static description of the tool to be complete and finalize initialization of the tool.</p>
<p>Definition at line <b>6936</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; zwp_tablet_tool_v1_t::on_down ()</h3>
<p>tablet tool is making contact</p>
<p><b>Parameters</b></p>
<p><i>serial</i></p>
<p>Sent whenever the tablet tool comes in contact with the surface of the tablet.</p>

<p>If the tool is already in contact with the tablet when entering the input region, the client owning said region will receive a wp_tablet.proximity_in event, followed by a wp_tablet.down event and a wp_tablet.frame event.</p>

<p>Note that this event describes logical contact, not physical contact. On some devices, a compositor may not consider a tool in logical contact until a minimum physical pressure threshold is exceeded.</p>
<p>Definition at line <b>6956</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; zwp_tablet_tool_v1_t::on_frame ()</h3>
<p>frame event</p>
<p><b>Parameters</b></p>
<p><i>time</i> The time of the event with millisecond granularity</p>
<p>Marks the end of a series of axis and/or button updates from the tablet. The Wayland protocol requires axis updates to be sent sequentially, however all events within a frame should be considered one hardware event.</p>
<p>Definition at line <b>7006</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t)&gt; &amp; zwp_tablet_tool_v1_t::on_hardware_id_wacom ()</h3>
<p>hardware id notification in Wacom's format</p>
<p><b>Parameters</b></p>
<p><i>hardware_id_hi</i> the hardware id, most significant bits
<br/>
<i>hardware_id_lo</i> the hardware id, least significant bits</p>
<p>This event notifies the client of a hardware id available on this tool.</p>

<p>The hardware id is a device-specific 64-bit id that provides extra information about the tool in use, beyond the wl_tool.type enumeration. The format of the id is specific to tablets made by Wacom Inc. For example, the hardware id of a Wacom Grip Pen (a stylus) is 0x802.</p>

<p>This event is sent in the initial burst of events before the wp_tablet_tool.done event.</p>
<p>Definition at line <b>6926</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t)&gt; &amp; zwp_tablet_tool_v1_t::on_hardware_serial ()</h3>
<p>unique hardware serial number of the tool</p>
<p><b>Parameters</b></p>
<p><i>hardware_serial_hi</i> the unique serial number of the tool, most significant bits
<br/>
<i>hardware_serial_lo</i> the unique serial number of the tool, least significant bits</p>
<p>If the physical tool can be identified by a unique 64-bit serial number, this event notifies the client of this serial number.</p>

<p>If multiple tablets are available in the same seat and the tool is uniquely identifiable by the serial number, that tool may move between tablets.</p>

<p>Otherwise, if the tool has no serial number and this event is missing, the tool is tied to the tablet it first comes into proximity with. Even if the physical tool is used on multiple tablets, separate wp_tablet_tool objects will be created, one per tablet.</p>

<p>This event is sent in the initial burst of events before the wp_tablet_tool.done event.</p>
<p>Definition at line <b>6921</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(double, double)&gt; &amp; zwp_tablet_tool_v1_t::on_motion ()</h3>
<p>motion event</p>
<p><b>Parameters</b></p>
<p><i>x</i> surface-local x coordinate
<br/>
<i>y</i> surface-local y coordinate</p>
<p>Sent whenever a tablet tool moves.</p>
<p>Definition at line <b>6966</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; zwp_tablet_tool_v1_t::on_pressure ()</h3>
<p>pressure change event</p>
<p><b>Parameters</b></p>
<p><i>pressure</i> The current pressure value</p>
<p>Sent whenever the pressure axis on a tool changes. The value of this event is normalized to a value between 0 and 65535.</p>

<p>Note that pressure may be nonzero even when a tool is not in logical contact. See the down and up events for more details.</p>
<p>Definition at line <b>6971</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, <b>zwp_tablet_v1_t</b>, <b>surface_t</b>)&gt; &amp; zwp_tablet_tool_v1_t::on_proximity_in ()</h3>
<p>proximity in event</p>
<p><b>Parameters</b></p>
<p><i>serial</i>
<br/>
<i>tablet</i> The tablet the tool is in proximity of
<br/>
<i>surface</i> The current surface the tablet tool is over</p>
<p>Notification that this tool is focused on a certain surface.</p>

<p>This event can be received when the tool has moved from one surface to another, or when the tool has come back into proximity above the surface.</p>

<p>If any button is logically down when the tool comes into proximity, the respective button event is sent after the proximity_in event but within the same frame as the proximity_in event.</p>
<p>Definition at line <b>6946</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_tablet_tool_v1_t::on_proximity_out ()</h3>
<p>proximity out event Notification that this tool has either left proximity, or is no longer focused on a certain surface.</p>

<p>When the tablet tool leaves proximity of the tablet, button release events are sent for each button that was held down at the time of leaving proximity. These events are sent before the proximity_out event but within the same wp_tablet.frame.</p>

<p>If the tool stays within proximity of the tablet, but the focus changes from one surface to another, a button release event may not be sent until the button is actually released or the tool leaves the proximity of the tablet.</p>
<p>Definition at line <b>6951</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_tablet_tool_v1_t::on_removed ()</h3>
<p>tool removed This event is sent when the tool is removed from the system and will send no further events. Should the physical tool come back into proximity later, a new wp_tablet_tool object will be created.</p>

<p>It is compositor-dependent when a tool is removed. A compositor may remove a tool on proximity out, tablet removal or any other reason. A compositor may also keep a tool alive until shutdown.</p>

<p>If the tool is currently in proximity, a proximity_out event will be sent before the removed event. See wp_tablet_tool.proximity_out for the handling of any buttons logically down.</p>

<p>When this event is received, the client must wp_tablet_tool.destroy the object.</p>
<p>Definition at line <b>6941</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t)&gt; &amp; zwp_tablet_tool_v1_t::on_rotation ()</h3>
<p>z-rotation change event</p>
<p><b>Parameters</b></p>
<p><i>degrees</i> The current rotation of the Z axis</p>
<p>Sent whenever the z-rotation axis on the tool changes. The rotation value is in 0.01 of a degree clockwise from the tool's logical neutral position.</p>
<p>Definition at line <b>6986</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t)&gt; &amp; zwp_tablet_tool_v1_t::on_slider ()</h3>
<p>Slider position change event.</p>
<p><b>Parameters</b></p>
<p><i>position</i> The current position of slider</p>
<p>Sent whenever the slider position on the tool changes. The value is normalized between -65535 and 65535, with 0 as the logical neutral position of the slider.</p>

<p>The slider is available on e.g. the Wacom Airbrush tool.</p>
<p>Definition at line <b>6991</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t)&gt; &amp; zwp_tablet_tool_v1_t::on_tilt ()</h3>
<p>tilt change event</p>
<p><b>Parameters</b></p>
<p><i>tilt_x</i> The current value of the X tilt axis
<br/>
<i>tilt_y</i> The current value of the Y tilt axis</p>
<p>Sent whenever one or both of the tilt axes on a tool change. Each tilt value is in 0.01 of a degree, relative to the z-axis of the tablet. The angle is positive when the top of a tool tilts along the positive x or y axis.</p>
<p>Definition at line <b>6981</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(zwp_tablet_tool_v1_type)&gt; &amp; zwp_tablet_tool_v1_t::on_type ()</h3>
<p>tool type</p>
<p><b>Parameters</b></p>
<p><i>tool_type</i> the physical tool type</p>
<p>The tool type is the high-level type of the tool and usually decides the interaction expected from this tool.</p>

<p>This event is sent in the initial burst of events before the wp_tablet_tool.done event.</p>
<p>Definition at line <b>6916</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_tablet_tool_v1_t::on_up ()</h3>
<p>tablet tool is no longer making contact Sent whenever the tablet tool stops making contact with the surface of the tablet, or when the tablet tool moves out of the input region and the compositor grab (if any) is dismissed.</p>

<p>If the tablet tool moves out of the input region while in contact with the surface of the tablet and the compositor does not have an ongoing grab on the surface, the client owning said region will receive a wp_tablet.up event, followed by a wp_tablet.proximity_out event and a wp_tablet.frame event. If the compositor has an ongoing grab on this device, this event sequence is sent whenever the grab is dismissed in the future.</p>

<p>Note that this event describes logical contact, not physical contact. On some devices, a compositor may not consider a tool out of logical contact until physical pressure falls below a specific threshold.</p>
<p>Definition at line <b>6961</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t)&gt; &amp; zwp_tablet_tool_v1_t::on_wheel ()</h3>
<p>Wheel delta event.</p>
<p><b>Parameters</b></p>
<p><i>degrees</i> The wheel delta in 0.01 of a degree
<br/>
<i>clicks</i> The wheel delta in discrete clicks</p>
<p>Sent whenever the wheel on the tool emits an event. This event contains two values for the same axis change. The degrees value is in 0.01 of a degree in the same orientation as the wl_pointer.vertical_scroll axis. The clicks value is in discrete logical clicks of the mouse wheel. This value may be zero if the movement of the wheel was less than one logical click.</p>

<p>Clients should choose either value and avoid mixing degrees and clicks. The compositor may accumulate values smaller than a logical click and emulate click events when a certain threshold is met. Thus, wl_tablet_tool.wheel events with non-zero clicks values may have different degrees values.</p>
<p>Definition at line <b>6996</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void zwp_tablet_tool_v1_t::set_cursor (uint32_t serial, <b>surface_t</b> const &amp; surface, int32_t hotspot_x, int32_t hotspot_y)</h3>
<p>set the tablet tool's surface</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the enter event
<br/>
<i>surface</i>
<br/>
<i>hotspot_x</i> surface-local x coordinate
<br/>
<i>hotspot_y</i> surface-local y coordinate</p>
<p>Sets the surface of the cursor used for this tool on the given tablet. This request only takes effect if the tool is in proximity of one of the requesting client's surfaces or the surface parameter is the current pointer surface. If there was a previous surface set with this request it is replaced. If surface is NULL, the cursor image is hidden.</p>

<p>The parameters hotspot_x and hotspot_y define the position of the pointer surface relative to the pointer location. Its top-left corner is always at (x, y) - (hotspot_x, hotspot_y), where (x, y) are the coordinates of the pointer location, in surface-local coordinates.</p>

<p>On surface.attach requests to the pointer surface, hotspot_x and hotspot_y are decremented by the x and y parameters passed to the request. Attach must be confirmed by wl_surface.commit as usual.</p>

<p>The hotspot can also be updated by passing the currently set pointer surface to this request with new values for hotspot_x and hotspot_y.</p>

<p>The current and pending input regions of the wl_surface are cleared, and wl_surface.set_input_region is ignored until the wl_surface is no longer used as the cursor. When the use as a cursor ends, the current and pending input regions become undefined, and the wl_surface is unmapped.</p>

<p>This request gives the surface the role of a cursor. The role assigned by this request is the same as assigned by wl_pointer.set_cursor meaning the same surface can be used both as a wl_pointer cursor and a wp_tablet cursor. If the surface already has another role, it raises a protocol error. The surface may be used on multiple tablets and across multiple seats.</p>
<p>Definition at line <b>6910</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::zwp_tablet_tool_v1_t::set_cursor_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_cursor</b> function.</p>
<p>Definition at line <b>3753</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
