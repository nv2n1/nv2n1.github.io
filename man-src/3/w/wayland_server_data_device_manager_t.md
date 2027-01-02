---
title: "wayland_server_data_device_manager_t(3)"
name: "wayland_server_data_device_manager_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_data_device_manager_t/"
description: "wayland::server::data_device_manager_t – data transfer interface"
---

<p>wayland::server::data_device_manager_t – data transfer interface</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(data_source_t)&gt; &amp; on_create_data_source ()
create a new data source std::function&lt; void(data_device_t, seat_t)&gt; &amp; on_get_data_device ()
create a new data device bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>data transfer interface</p>
<p>The wl_data_device_manager is a singleton global object that provides access to inter-client data transfer mechanisms such as copy-and-paste and drag-and-drop. These mechanisms are tied to a wl_seat and this interface lets a client get a wl_data_device corresponding to a wl_seat.</p>

<p>Depending on the version bound, the objects created from the bound wl_data_device_manager object will have different requirements for functioning properly. See wl_data_source.set_actions, wl_data_offer.accept and wl_data_offer.finish for details.</p>
<p>Definition at line <b>1564</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void(<b>data_source_t</b>)&gt; &amp; data_device_manager_t::on_create_data_source ()</h3>
<p>create a new data source</p>
<p><b>Parameters</b></p>
<p><i>id</i> data source to create</p>
<p>Create a new data source.</p>
<p>Definition at line <b>2169</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>data_device_t</b>, <b>seat_t</b>)&gt; &amp; data_device_manager_t::on_get_data_device ()</h3>
<p>create a new data device</p>
<p><b>Parameters</b></p>
<p><i>id</i> data device to create
<br/>
<i>seat</i> seat associated with the data device</p>
<p>Create a new data device for a given seat.</p>
<p>Definition at line <b>2175</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
