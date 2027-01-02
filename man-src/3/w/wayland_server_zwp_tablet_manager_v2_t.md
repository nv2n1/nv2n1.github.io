---
title: "wayland_server_zwp_tablet_manager_v2_t(3)"
name: "wayland_server_zwp_tablet_manager_v2_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_tablet_manager_v2_t/"
description: "wayland::server::zwp_tablet_manager_v2_t – controller object for graphic tablet devices"
---

<p>wayland::server::zwp_tablet_manager_v2_t – controller object for graphic tablet devices</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(zwp_tablet_seat_v2_t, seat_t)&gt; &amp; on_get_tablet_seat ()
get the tablet seat std::function&lt; void()&gt; &amp; on_destroy ()
release the memory for the tablet manager object bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>controller object for graphic tablet devices</p>
<p>An object that provides access to the graphics tablets available on this system. All tablets are associated with a seat, to get access to the actual tablets, use wp_tablet_manager.get_tablet_seat.</p>
<p>Definition at line <b>4799</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zwp_tablet_manager_v2_t::on_destroy ()</h3>
<p>release the memory for the tablet manager object Destroy the wp_tablet_manager object. Objects created from this object are unaffected and should be destroyed separately.</p>
<p>Definition at line <b>6395</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_tablet_seat_v2_t</b>, <b>seat_t</b>)&gt; &amp; zwp_tablet_manager_v2_t::on_get_tablet_seat ()</h3>
<p>get the tablet seat</p>
<p><b>Parameters</b></p>
<p><i>tablet_seat</i>
<br/>
<i>seat</i> The wl_seat object to retrieve the tablets for</p>
<p>Get the wp_tablet_seat object for the given seat. This object provides access to all graphics tablets in this seat.</p>
<p>Definition at line <b>6389</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
