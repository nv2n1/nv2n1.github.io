---
title: "wayland_server_zwp_tablet_pad_strip_v2_t(3)"
name: "wayland_server_zwp_tablet_pad_strip_v2_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_tablet_pad_strip_v2_t/"
description: "wayland::server::zwp_tablet_pad_strip_v2_t – pad strip"
---

<p>wayland::server::zwp_tablet_pad_strip_v2_t – pad strip</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(std::string, uint32_t)&gt; &amp; on_set_feedback ()
set compositor feedback std::function&lt; void()&gt; &amp; on_destroy ()
destroy the strip object void source (zwp_tablet_pad_strip_v2_source const &amp;source, bool post=true)
strip event source void position (uint32_t position, bool post=true)
position changed void stop (bool post=true)
interaction stopped void frame (uint32_t time, bool post=true)
end of a strip event sequence bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t source_since_version = 1 Minimum protocol version required for the source function. static constexpr std::uint32_t position_since_version = 1 Minimum protocol version required for the position function. static constexpr std::uint32_t stop_since_version = 1 Minimum protocol version required for the stop function. static constexpr std::uint32_t frame_since_version = 1 Minimum protocol version required for the frame function.</p><h2>Detailed Description</h2>
<p>pad strip</p>
<p>A linear interaction area, such as the strips found in Wacom Cintiq models.</p>

<p>Events on a strip are logically grouped by the wl_tablet_pad_strip.frame event.</p>
<p>Definition at line <b>5805</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zwp_tablet_pad_strip_v2_t::frame (uint32_t time, bool post = true)</h3>
<p>end of a strip event sequence</p>
<p><b>Parameters</b></p>
<p><i>time</i> timestamp with millisecond granularity</p>
<p>Indicates the end of a set of events that represent one logical hardware strip event. A client is expected to accumulate the data in all events within the frame before proceeding.</p>

<p>All wp_tablet_pad_strip events before a wp_tablet_pad_strip.frame event belong logically together. For example, on termination of a finger interaction on a strip the compositor will send a wp_tablet_pad_strip.source event, a wp_tablet_pad_strip.stop event and a wp_tablet_pad_strip.frame event.</p>

<p>A wp_tablet_pad_strip.frame event is sent for every logical event group, even if the group only contains a single wp_tablet_pad_strip event. Specifically, a client may get a sequence: position, frame, position, frame, etc.</p>
<p>Definition at line <b>6793</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zwp_tablet_pad_strip_v2_t::on_destroy ()</h3>
<p>destroy the strip object This destroys the client's resource for this strip object.</p>
<p>Definition at line <b>6772</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(std::string, uint32_t)&gt; &amp; zwp_tablet_pad_strip_v2_t::on_set_feedback ()</h3>
<p>set compositor feedback</p>
<p><b>Parameters</b></p>
<p><i>description</i> strip description
<br/>
<i>serial</i> serial of the mode switch event</p>
<p>Requests the compositor to use the provided feedback string associated with this strip. This request should be issued immediately after a wp_tablet_pad_group.mode_switch event from the corresponding group is received, or whenever the strip is mapped to a different action. See wp_tablet_pad_group.mode_switch for more details.</p>

<p>Clients are encouraged to provide context-aware descriptions for the actions associated with the strip, and compositors may use this information to offer visual feedback about the button layout (eg. on-screen displays).</p>

<p>The provided string 'description' is a UTF-8 encoded string to be associated with this ring, and is considered user-visible; general internationalization rules apply.</p>

<p>The serial argument will be that of the last wp_tablet_pad_group.mode_switch event received for the group of this strip. Requests providing other serials than the most recent one will be ignored.</p>
<p>Definition at line <b>6766</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_tablet_pad_strip_v2_t::position (uint32_t position, bool post = true)</h3>
<p>position changed</p>
<p><b>Parameters</b></p>
<p><i>position</i> the current position</p>
<p>Sent whenever the position on a strip changes.</p>

<p>The position is normalized to a range of [0, 65535], the 0-value represents the top-most and/or left-most position of the strip in the pad's current rotation.</p>
<p>Definition at line <b>6783</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void zwp_tablet_pad_strip_v2_t::source (zwp_tablet_pad_strip_v2_source const &amp; source, bool post = true)</h3>
<p>strip event source</p>
<p><b>Parameters</b></p>
<p><i>source</i> the event source</p>
<p>Source information for strip events.</p>

<p>This event does not occur on its own. It is sent before a wp_tablet_pad_strip.frame event and carries the source information for all events within that frame.</p>

<p>The source specifies how this event was generated. If the source is wp_tablet_pad_strip.source.finger, a wp_tablet_pad_strip.stop event will be sent when the user lifts their finger off the device.</p>

<p>This event is optional. If the source is unknown for an interaction, no event is sent.</p>
<p>Definition at line <b>6778</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_tablet_pad_strip_v2_t::stop (bool post = true)</h3>
<p>interaction stopped Stop notification for strip events.</p>

<p>For some wp_tablet_pad_strip.source types, a wp_tablet_pad_strip.stop event is sent to notify a client that the interaction with the strip has terminated. This enables the client to implement kinetic scrolling. See the wp_tablet_pad_strip.source documentation for information on when this event may be generated.</p>

<p>Any wp_tablet_pad_strip.position events with the same source after this event should be considered as the start of a new interaction.</p>
<p>Definition at line <b>6788</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_tablet_pad_strip_v2_t::frame_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>frame</b> function.</p>
<p>Definition at line <b>5948</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_tablet_pad_strip_v2_t::position_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>position</b> function.</p>
<p>Definition at line <b>5903</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_tablet_pad_strip_v2_t::source_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>source</b> function.</p>
<p>Definition at line <b>5887</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_tablet_pad_strip_v2_t::stop_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>stop</b> function.</p>
<p>Definition at line <b>5923</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
