---
title: "wayland_server_zwp_tablet_pad_group_v2_t(3)"
name: "wayland_server_zwp_tablet_pad_group_v2_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_tablet_pad_group_v2_t/"
description: "wayland::server::zwp_tablet_pad_group_v2_t – a set of buttons, rings and strips"
---

<p>wayland::server::zwp_tablet_pad_group_v2_t – a set of buttons, rings and strips</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the pad object void buttons (array_t const &amp;buttons, bool post=true)
buttons announced void ring (bool post=true)
ring announced void strip (bool post=true)
strip announced void modes (uint32_t modes, bool post=true)
mode-switch ability announced void done (bool post=true)
tablet group description events sequence complete void mode_switch (uint32_t time, uint32_t serial, uint32_t mode, bool post=true)
mode switch event bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t buttons_since_version = 1 Minimum protocol version required for the buttons function. static constexpr std::uint32_t ring_since_version = 1 Minimum protocol version required for the ring function. static constexpr std::uint32_t strip_since_version = 1 Minimum protocol version required for the strip function. static constexpr std::uint32_t modes_since_version = 1 Minimum protocol version required for the modes function. static constexpr std::uint32_t done_since_version = 1 Minimum protocol version required for the done function. static constexpr std::uint32_t mode_switch_since_version = 1 Minimum protocol version required for the mode_switch function.</p><h2>Detailed Description</h2>
<p>a set of buttons, rings and strips</p>
<p>A pad group describes a distinct (sub)set of buttons, rings and strips present in the tablet. The criteria of this grouping is usually positional, eg. if a tablet has buttons on the left and right side, 2 groups will be presented. The physical arrangement of groups is undisclosed and may change on the fly.</p>

<p>Pad groups will announce their features during pad initialization. Between the corresponding wp_tablet_pad.group event and wp_tablet_pad_group.done, the pad group will announce the buttons, rings and strips contained in it, plus the number of supported modes.</p>

<p>Modes are a mechanism to allow multiple groups of actions for every element in the pad group. The number of groups and available modes in each is persistent across device plugs. The current mode is user-switchable, it will be announced through the wp_tablet_pad_group.mode_switch event both whenever it is switched, and after wp_tablet_pad.enter.</p>

<p>The current mode logically applies to all elements in the pad group, although it is at clients' discretion whether to actually perform different actions, and/or issue the respective .set_feedback requests to notify the compositor. See the wp_tablet_pad_group.mode_switch event for more details.</p>
<p>Definition at line <b>5994</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zwp_tablet_pad_group_v2_t::buttons (array_t const &amp; buttons, bool post = true)</h3>
<p>buttons announced</p>
<p><b>Parameters</b></p>
<p><i>buttons</i> buttons in this group</p>
<p>Sent on wp_tablet_pad_group initialization to announce the available buttons in the group. Button indices start at 0, a button may only be in one group at a time.</p>

<p>This event is first sent in the initial burst of events before the wp_tablet_pad_group.done event.</p>

<p>Some buttons are reserved by the compositor. These buttons may not be assigned to any wp_tablet_pad_group. Compositors may broadcast this event in the case of changes to the mapping of these reserved buttons. If the compositor happens to reserve all buttons in a group, this event will be sent with an empty array.</p>
<p>Definition at line <b>6839</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_tablet_pad_group_v2_t::done (bool post = true)</h3>
<p>tablet group description events sequence complete This event is sent immediately to signal the end of the initial burst of descriptive events. A client may consider the static description of the tablet to be complete and finalize initialization of the tablet group.</p>
<p>Definition at line <b>6859</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void zwp_tablet_pad_group_v2_t::mode_switch (uint32_t time, uint32_t serial, uint32_t mode, bool post = true)</h3>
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
<p>Definition at line <b>6864</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_tablet_pad_group_v2_t::modes (uint32_t modes, bool post = true)</h3>
<p>mode-switch ability announced</p>
<p><b>Parameters</b></p>
<p><i>modes</i> the number of modes</p>
<p>Sent on wp_tablet_pad_group initialization to announce that the pad group may switch between modes. A client may use a mode to store a specific configuration for buttons, rings and strips and use the wl_tablet_pad_group.mode_switch event to toggle between these configurations. Mode indices start at 0.</p>

<p>Switching modes is compositor-dependent. See the wp_tablet_pad_group.mode_switch event for more details.</p>

<p>This event is sent in the initial burst of events before the wp_tablet_pad_group.done event. This event is only sent when more than more than one mode is available.</p>
<p>Definition at line <b>6854</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_tablet_pad_group_v2_t::on_destroy ()</h3>
<p>destroy the pad object Destroy the wp_tablet_pad_group object. Objects created from this object are unaffected and should be destroyed separately.</p>
<p>Definition at line <b>6833</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void zwp_tablet_pad_group_v2_t::ring (bool post = true)</h3>
<p>ring announced Sent on wp_tablet_pad_group initialization to announce available rings. One event is sent for each ring available on this pad group.</p>

<p>This event is sent in the initial burst of events before the wp_tablet_pad_group.done event.</p>
<p>Definition at line <b>6844</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_tablet_pad_group_v2_t::strip (bool post = true)</h3>
<p>strip announced Sent on wp_tablet_pad initialization to announce available strips. One event is sent for each strip available on this pad group.</p>

<p>This event is sent in the initial burst of events before the wp_tablet_pad_group.done event.</p>
<p>Definition at line <b>6849</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_tablet_pad_group_v2_t::buttons_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>buttons</b> function.</p>
<p>Definition at line <b>6049</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_tablet_pad_group_v2_t::done_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>done</b> function.</p>
<p>Definition at line <b>6116</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_tablet_pad_group_v2_t::mode_switch_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>mode_switch</b> function.</p>
<p>Definition at line <b>6156</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_tablet_pad_group_v2_t::modes_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>modes</b> function.</p>
<p>Definition at line <b>6102</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_tablet_pad_group_v2_t::ring_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>ring</b> function.</p>
<p>Definition at line <b>6064</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_tablet_pad_group_v2_t::strip_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>strip</b> function.</p>
<p>Definition at line <b>6079</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
