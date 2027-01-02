---
title: "wayland_server_region_t(3)"
name: "wayland_server_region_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_region_t/"
description: "wayland::server::region_t – region interface"
---

<p>wayland::server::region_t – region interface</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy region std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; on_add ()
add rectangle to region std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; on_subtract ()
subtract rectangle from region bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>region interface</p>
<p>A region object describes an area.</p>

<p>Region objects are used to describe the opaque and input regions of a surface.</p>
<p>Definition at line <b>4043</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; region_t::on_add ()</h3>
<p>add rectangle to region</p>
<p><b>Parameters</b></p>
<p><i>x</i> region-local x coordinate
<br/>
<i>y</i> region-local y coordinate
<br/>
<i>width</i> rectangle width
<br/>
<i>height</i> rectangle height</p>
<p>Add the specified rectangle to the region.</p>
<p>Definition at line <b>3048</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; region_t::on_destroy ()</h3>
<p>destroy region Destroy the region. This will invalidate the object ID.</p>
<p>Definition at line <b>3042</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; region_t::on_subtract ()</h3>
<p>subtract rectangle from region</p>
<p><b>Parameters</b></p>
<p><i>x</i> region-local x coordinate
<br/>
<i>y</i> region-local y coordinate
<br/>
<i>width</i> rectangle width
<br/>
<i>height</i> rectangle height</p>
<p>Subtract the specified rectangle from the region.</p>
<p>Definition at line <b>3054</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
