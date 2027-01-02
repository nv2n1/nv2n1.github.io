---
title: "wayland_zwp_tablet_pad_group_v2_t(3)"
name: "wayland_zwp_tablet_pad_group_v2_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_zwp_tablet_pad_group_v2_t/"
description: "wayland::zwp_tablet_pad_group_v2_t – a set of buttons, rings and strips"
---

<p>wayland::zwp_tablet_pad_group_v2_t – a set of buttons, rings and strips</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>std::function&lt; void(array_t)&gt; &amp; on_buttons () buttons announced std::function&lt; void(zwp_tablet_pad_ring_v2_t)&gt; &amp; on_ring () ring announced std::function&lt; void(zwp_tablet_pad_strip_v2_t)&gt; &amp; on_strip () strip announced std::function&lt; void(uint32_t)&gt; &amp; on_modes () mode-switch ability announced std::function&lt; void()&gt; &amp; on_done () tablet group description events sequence complete std::function&lt; void(uint32_t, uint32_t, uint32_t)&gt; &amp; on_mode_switch () mode switch event uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h2>Detailed Description</h2>
<p>a set of buttons, rings and strips</p>
<p>A pad group describes a distinct (sub)set of buttons, rings and strips present in the tablet. The criteria of this grouping is usually positional, eg. if a tablet has buttons on the left and right side, 2 groups will be presented. The physical arrangement of groups is undisclosed and may change on the fly.</p>

<p>Pad groups will announce their features during pad initialization. Between the corresponding wp_tablet_pad.group event and wp_tablet_pad_group.done, the pad group will announce the buttons, rings and strips contained in it, plus the number of supported modes.</p>

<p>Modes are a mechanism to allow multiple groups of actions for every element in the pad group. The number of groups and available modes in each is persistent across device plugs. The current mode is user-switchable, it will be announced through the wp_tablet_pad_group.mode_switch event both whenever it is switched, and after wp_tablet_pad.enter.</p>

<p>The current mode logically applies to all elements in the pad group, although it is at clients' discretion whether to actually perform different actions, and/or issue the respective .set_feedback requests to notify the compositor. See the wp_tablet_pad_group.mode_switch event for more details.</p>
<p>Definition at line <b>5250</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>std::function&lt; void(array_t)&gt; &amp; zwp_tablet_pad_group_v2_t::on_buttons ()</h3>
<p>buttons announced</p>
<p><b>Parameters</b></p>
<p><i>buttons</i> buttons in this group</p>
<p>Sent on wp_tablet_pad_group initialization to announce the available buttons in the group. Button indices start at 0, a button may only be in one group at a time.</p>

<p>This event is first sent in the initial burst of events before the wp_tablet_pad_group.done event.</p>

<p>Some buttons are reserved by the compositor. These buttons may not be assigned to any wp_tablet_pad_group. Compositors may broadcast this event in the case of changes to the mapping of these reserved buttons. If the compositor happens to reserve all buttons in a group, this event will be sent with an empty array.</p>
<p>Definition at line <b>7899</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_tablet_pad_group_v2_t::on_done ()</h3>
<p>tablet group description events sequence complete This event is sent immediately to signal the end of the initial burst of descriptive events. A client may consider the static description of the tablet to be complete and finalize initialization of the tablet group.</p>
<p>Definition at line <b>7919</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t, uint32_t)&gt; &amp; zwp_tablet_pad_group_v2_t::on_mode_switch ()</h3>
<p>mode switch event</p>
<p><b>Parameters</b></p>
<p><i>time</i> the time of the event with millisecond granularity
<br/>
<i>serial</i>
<br/>
<i>mode</i> the new mode of the pad</p>
<p>Notification that the mode was switched.</p>

<p>A mode applies to all buttons, rings and strips in a group simultaneously, but a client is not required to assign different actions for each mode. For example, a client may have mode-specific button mappings but map the ring to vertical scrolling in all modes. Mode indices start at 0.</p>

<p>Switching modes is compositor-dependent. The compositor may provide visual cues to the client about the mode, e.g. by toggling LEDs on the tablet device. Mode-switching may be software-controlled or controlled by one or more physical buttons. For example, on a Wacom Intuos Pro, the button inside the ring may be assigned to switch between modes.</p>

<p>The compositor will also send this event after wp_tablet_pad.enter on each group in order to notify of the current mode. Groups that only feature one mode will use mode=0 when emitting this event.</p>

<p>If a button action in the new mode differs from the action in the previous mode, the client should immediately issue a wp_tablet_pad.set_feedback request for each changed button.</p>

<p>If a ring or strip action in the new mode differs from the action in the previous mode, the client should immediately issue a wp_tablet_ring.set_feedback or wp_tablet_strip.set_feedback request for each changed ring or strip.</p>
<p>Definition at line <b>7924</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; zwp_tablet_pad_group_v2_t::on_modes ()</h3>
<p>mode-switch ability announced</p>
<p><b>Parameters</b></p>
<p><i>modes</i> the number of modes</p>
<p>Sent on wp_tablet_pad_group initialization to announce that the pad group may switch between modes. A client may use a mode to store a specific configuration for buttons, rings and strips and use the wl_tablet_pad_group.mode_switch event to toggle between these configurations. Mode indices start at 0.</p>

<p>Switching modes is compositor-dependent. See the wp_tablet_pad_group.mode_switch event for more details.</p>

<p>This event is sent in the initial burst of events before the wp_tablet_pad_group.done event. This event is only sent when more than more than one mode is available.</p>
<p>Definition at line <b>7914</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_tablet_pad_ring_v2_t</b>)&gt; &amp; zwp_tablet_pad_group_v2_t::on_ring ()</h3>
<p>ring announced</p>
<p><b>Parameters</b></p>
<p><i>ring</i></p>
<p>Sent on wp_tablet_pad_group initialization to announce available rings. One event is sent for each ring available on this pad group.</p>

<p>This event is sent in the initial burst of events before the wp_tablet_pad_group.done event.</p>
<p>Definition at line <b>7904</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_tablet_pad_strip_v2_t</b>)&gt; &amp; zwp_tablet_pad_group_v2_t::on_strip ()</h3>
<p>strip announced</p>
<p><b>Parameters</b></p>
<p><i>strip</i></p>
<p>Sent on wp_tablet_pad initialization to announce available strips. One event is sent for each strip available on this pad group.</p>

<p>This event is sent in the initial burst of events before the wp_tablet_pad_group.done event.</p>
<p>Definition at line <b>7909</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
