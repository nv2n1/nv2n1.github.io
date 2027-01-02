---
title: "wayland_zwp_tablet_pad_ring_v2_t(3)"
name: "wayland_zwp_tablet_pad_ring_v2_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_zwp_tablet_pad_ring_v2_t/"
description: "wayland::zwp_tablet_pad_ring_v2_t – pad ring"
---

<p>wayland::zwp_tablet_pad_ring_v2_t – pad ring</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void set_feedback (std::string const &amp;description, uint32_t serial) set compositor feedback std::function&lt; void(zwp_tablet_pad_ring_v2_source)&gt; &amp; on_source () ring event source std::function&lt; void(double)&gt; &amp; on_angle () angle changed std::function&lt; void()&gt; &amp; on_stop () interaction stopped std::function&lt; void(uint32_t)&gt; &amp; on_frame () end of a ring event sequence uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t set_feedback_since_version = 1 Minimum protocol version required for the set_feedback function.</p><h2>Detailed Description</h2>
<p>pad ring</p>
<p>A circular interaction area, such as the touch ring on the Wacom Intuos Pro series tablets.</p>

<p>Events on a ring are logically grouped by the wl_tablet_pad_ring.frame event.</p>
<p>Definition at line <b>4934</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>std::function&lt; void(double)&gt; &amp; zwp_tablet_pad_ring_v2_t::on_angle ()</h3>
<p>angle changed</p>
<p><b>Parameters</b></p>
<p><i>degrees</i> the current angle in degrees</p>
<p>Sent whenever the angle on a ring changes.</p>

<p>The angle is provided in degrees clockwise from the logical north of the ring in the pad's current rotation.</p>
<p>Definition at line <b>7712</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; zwp_tablet_pad_ring_v2_t::on_frame ()</h3>
<p>end of a ring event sequence</p>
<p><b>Parameters</b></p>
<p><i>time</i> timestamp with millisecond granularity</p>
<p>Indicates the end of a set of ring events that logically belong together. A client is expected to accumulate the data in all events within the frame before proceeding.</p>

<p>All wp_tablet_pad_ring events before a wp_tablet_pad_ring.frame event belong logically together. For example, on termination of a finger interaction on a ring the compositor will send a wp_tablet_pad_ring.source event, a wp_tablet_pad_ring.stop event and a wp_tablet_pad_ring.frame event.</p>

<p>A wp_tablet_pad_ring.frame event is sent for every logical event group, even if the group only contains a single wp_tablet_pad_ring event. Specifically, a client may get a sequence: angle, frame, angle, frame, etc.</p>
<p>Definition at line <b>7722</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(zwp_tablet_pad_ring_v2_source)&gt; &amp; zwp_tablet_pad_ring_v2_t::on_source ()</h3>
<p>ring event source</p>
<p><b>Parameters</b></p>
<p><i>source</i> the event source</p>
<p>Source information for ring events.</p>

<p>This event does not occur on its own. It is sent before a wp_tablet_pad_ring.frame event and carries the source information for all events within that frame.</p>

<p>The source specifies how this event was generated. If the source is wp_tablet_pad_ring.source.finger, a wp_tablet_pad_ring.stop event will be sent when the user lifts the finger off the device.</p>

<p>This event is optional. If the source is unknown for an interaction, no event is sent.</p>
<p>Definition at line <b>7707</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_tablet_pad_ring_v2_t::on_stop ()</h3>
<p>interaction stopped Stop notification for ring events.</p>

<p>For some wp_tablet_pad_ring.source types, a wp_tablet_pad_ring.stop event is sent to notify a client that the interaction with the ring has terminated. This enables the client to implement kinetic scrolling. See the wp_tablet_pad_ring.source documentation for information on when this event may be generated.</p>

<p>Any wp_tablet_pad_ring.angle events with the same source after this event should be considered as the start of a new interaction.</p>
<p>Definition at line <b>7717</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void zwp_tablet_pad_ring_v2_t::set_feedback (std::string const &amp; description, uint32_t serial)</h3>
<p>set compositor feedback</p>
<p><b>Parameters</b></p>
<p><i>description</i> ring description
<br/>
<i>serial</i> serial of the mode switch event</p>
<p>Request that the compositor use the provided feedback string associated with this ring. This request should be issued immediately after a wp_tablet_pad_group.mode_switch event from the corresponding group is received, or whenever the ring is mapped to a different action. See wp_tablet_pad_group.mode_switch for more details.</p>

<p>Clients are encouraged to provide context-aware descriptions for the actions associated with the ring; compositors may use this information to offer visual feedback about the button layout (eg. on-screen displays).</p>

<p>The provided string 'description' is a UTF-8 encoded string to be associated with this ring, and is considered user-visible; general internationalization rules apply.</p>

<p>The serial argument will be that of the last wp_tablet_pad_group.mode_switch event received for the group of this ring. Requests providing other serials than the most recent one will be ignored.</p>
<p>Definition at line <b>7701</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::zwp_tablet_pad_ring_v2_t::set_feedback_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_feedback</b> function.</p>
<p>Definition at line <b>4989</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
