---
title: "wayland_server_zwp_primary_selection_offer_v1_t(3)"
name: "wayland_server_zwp_primary_selection_offer_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_primary_selection_offer_v1_t/"
description: "wayland::server::zwp_primary_selection_offer_v1_t – offer to transfer primary selection contents"
---

<p>wayland::server::zwp_primary_selection_offer_v1_t – offer to transfer primary selection contents</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(std::string, int)&gt; &amp; on_receive ()
request that the data is transferred std::function&lt; void()&gt; &amp; on_destroy ()
destroy the primary selection offer void offer (std::string const &amp;mime_type, bool post=true)
advertise offered mime type bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t offer_since_version = 1 Minimum protocol version required for the offer function.</p><h2>Detailed Description</h2>
<p>offer to transfer primary selection contents</p>
<p>A wp_primary_selection_offer represents an offer to transfer the contents of the primary selection clipboard to the client. Similar to wl_data_offer, the offer also describes the mime types that the data can be converted to and provides the mechanisms for transferring the data directly to the client.</p>
<p>Definition at line <b>3679</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void zwp_primary_selection_offer_v1_t::offer (std::string const &amp; mime_type, bool post = true)</h3>
<p>advertise offered mime type</p>
<p><b>Parameters</b></p>
<p><i>mime_type</i></p>
<p>Sent immediately after creating announcing the wp_primary_selection_offer through wp_primary_selection_device.data_offer. One event is sent per offered mime type.</p>
<p>Definition at line <b>5901</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_primary_selection_offer_v1_t::on_destroy ()</h3>
<p>destroy the primary selection offer Destroy the primary selection offer.</p>
<p>Definition at line <b>5895</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(std::string, int)&gt; &amp; zwp_primary_selection_offer_v1_t::on_receive ()</h3>
<p>request that the data is transferred</p>
<p><b>Parameters</b></p>
<p><i>mime_type</i>
<br/>
<i>fd</i></p>
<p>To transfer the contents of the primary selection clipboard, the client issues this request and indicates the mime type that it wants to receive. The transfer happens through the passed file descriptor (typically created with the pipe system call). The source client writes the data in the mime type representation requested and then closes the file descriptor.</p>

<p>The receiving client reads from the read end of the pipe until EOF and closes its end, at which point the transfer is complete.</p>
<p>Definition at line <b>5889</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_primary_selection_offer_v1_t::offer_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>offer</b> function.</p>
<p>Definition at line <b>3743</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
