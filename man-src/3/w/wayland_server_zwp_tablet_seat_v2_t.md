---
title: "wayland_server_zwp_tablet_seat_v2_t(3)"
name: "wayland_server_zwp_tablet_seat_v2_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_tablet_seat_v2_t/"
description: "wayland::server::zwp_tablet_seat_v2_t – controller object for graphic tablet devices of a seat"
---

<p>wayland::server::zwp_tablet_seat_v2_t – controller object for graphic tablet devices of a seat</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
release the memory for the tablet seat object void tablet_added (bool post=true)
new device notification void tool_added (bool post=true)
a new tool has been used with a tablet void pad_added (bool post=true)
new pad notification bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t tablet_added_since_version = 1 Minimum protocol version required for the tablet_added function. static constexpr std::uint32_t tool_added_since_version = 1 Minimum protocol version required for the tool_added function. static constexpr std::uint32_t pad_added_since_version = 1 Minimum protocol version required for the pad_added function.</p><h2>Detailed Description</h2>
<p>controller object for graphic tablet devices of a seat</p>
<p>An object that provides access to the graphics tablets available on this seat. After binding to this interface, the compositor sends a set of wp_tablet_seat.tablet_added and wp_tablet_seat.tool_added events.</p>
<p>Definition at line <b>4856</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zwp_tablet_seat_v2_t::on_destroy ()</h3>
<p>release the memory for the tablet seat object Destroy the wp_tablet_seat object. Objects created from this object are unaffected and should be destroyed separately.</p>
<p>Definition at line <b>6435</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_tablet_seat_v2_t::pad_added (bool post = true)</h3>
<p>new pad notification</p>
<p><b>Returns</b></p>
<p>the newly added pad</p>
<p>This event is sent whenever a new pad is known to the system. Typically, pads are physically attached to tablets and a pad_added event is sent immediately after the wp_tablet_seat.tablet_added. However, some standalone pad devices logically attach to tablets at runtime, and the client must wait for wp_tablet_pad.enter to know the tablet a pad is attached to.</p>

<p>This event only provides the object id of the pad. All further features (buttons, strips, rings) are sent through the wp_tablet_pad interface.</p>
<p>Definition at line <b>6451</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void zwp_tablet_seat_v2_t::tablet_added (bool post = true)</h3>
<p>new device notification</p>
<p><b>Returns</b></p>
<p>the newly added graphics tablet</p>
<p>This event is sent whenever a new tablet becomes available on this seat. This event only provides the object id of the tablet, any static information about the tablet (device name, vid/pid, etc.) is sent through the wp_tablet interface.</p>
<p>Definition at line <b>6441</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_tablet_seat_v2_t::tool_added (bool post = true)</h3>
<p>a new tool has been used with a tablet</p>
<p><b>Returns</b></p>
<p>the newly added tablet tool</p>
<p>This event is sent whenever a tool that has not previously been used with a tablet comes into use. This event only provides the object id of the tool; any static information about the tool (capabilities, type, etc.) is sent through the wp_tablet_tool interface.</p>
<p>Definition at line <b>6446</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_tablet_seat_v2_t::pad_added_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>pad_added</b> function.</p>
<p>Definition at line <b>4939</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_tablet_seat_v2_t::tablet_added_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>tablet_added</b> function.</p>
<p>Definition at line <b>4903</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_tablet_seat_v2_t::tool_added_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>tool_added</b> function.</p>
<p>Definition at line <b>4918</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
