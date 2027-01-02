---
title: "wayland_server_zwp_input_timestamps_v1_t(3)"
name: "wayland_server_zwp_input_timestamps_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_input_timestamps_v1_t/"
description: "wayland::server::zwp_input_timestamps_v1_t – context object for input timestamps"
---

<p>wayland::server::zwp_input_timestamps_v1_t – context object for input timestamps</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the input timestamps object void timestamp (uint32_t tv_sec_hi, uint32_t tv_sec_lo, uint32_t tv_nsec, bool post=true)
high-resolution timestamp event bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t timestamp_since_version = 1 Minimum protocol version required for the timestamp function.</p><h2>Detailed Description</h2>
<p>context object for input timestamps</p>
<p>Provides high-resolution timestamp events for a set of subscribed input events. The set of subscribed input events is determined by the zwp_input_timestamps_manager_v1 request used to create this object.</p>
<p>Definition at line <b>1314</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zwp_input_timestamps_v1_t::on_destroy ()</h3>
<p>destroy the input timestamps object Informs the server that the client will no longer be using this protocol object. After the server processes the request, no more timestamp events will be emitted.</p>
<p>Definition at line <b>4785</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void zwp_input_timestamps_v1_t::timestamp (uint32_t tv_sec_hi, uint32_t tv_sec_lo, uint32_t tv_nsec, bool post = true)</h3>
<p>high-resolution timestamp event</p>
<p><b>Parameters</b></p>
<p><i>tv_sec_hi</i> high 32 bits of the seconds part of the timestamp
<br/>
<i>tv_sec_lo</i> low 32 bits of the seconds part of the timestamp
<br/>
<i>tv_nsec</i> nanoseconds part of the timestamp</p>
<p>The timestamp event is associated with the first subsequent input event carrying a timestamp which belongs to the set of input events this object is subscribed to.</p>

<p>The timestamp provided by this event is a high-resolution version of the timestamp argument of the associated input event. The provided timestamp is in the same clock domain and is at least as accurate as the associated input event timestamp.</p>

<p>The timestamp is expressed as tv_sec_hi, tv_sec_lo, tv_nsec triples, each component being an unsigned 32-bit value. Whole seconds are in tv_sec which is a 64-bit value combined from tv_sec_hi and tv_sec_lo, and the additional fractional part in tv_nsec as nanoseconds. Hence, for valid timestamps tv_nsec must be in [0, 999999999].</p>
<p>Definition at line <b>4791</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_input_timestamps_v1_t::timestamp_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>timestamp</b> function.</p>
<p>Definition at line <b>1374</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
