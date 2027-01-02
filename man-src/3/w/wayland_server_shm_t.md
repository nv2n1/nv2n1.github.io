---
title: "wayland_server_shm_t(3)"
name: "wayland_server_shm_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_shm_t/"
description: "wayland::server::shm_t – shared memory support"
---

<p>wayland::server::shm_t – shared memory support</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(shm_pool_t, int, int32_t)&gt; &amp; on_create_pool ()
create a shm pool void format (shm_format const &amp;format, bool post=true)
pixel format description void post_invalid_format (std::string const &amp;msg)
Post error: buffer format is not known. void post_invalid_stride (std::string const &amp;msg)
Post error: invalid size or stride during pool or buffer creation. void post_invalid_fd (std::string const &amp;msg)
Post error: mmapping the file descriptor failed. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t format_since_version = 1 Minimum protocol version required for the format function.</p><h2>Detailed Description</h2>
<p>shared memory support</p>
<p>A singleton global object that provides support for shared memory.</p>

<p>Clients can create wl_shm_pool objects using the create_pool request.</p>

<p>On binding the wl_shm object one or more format events are emitted to inform clients about the valid pixel formats that can be used for buffers.</p>
<p>Definition at line <b>425</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void shm_t::format (shm_format const &amp; format, bool post = true)</h3>
<p>pixel format description</p>
<p><b>Parameters</b></p>
<p><i>format</i> buffer pixel format</p>
<p>Informs the client about a valid pixel format that can be used for buffers. Known formats include argb8888 and xrgb8888.</p>
<p>Definition at line <b>1753</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void(<b>shm_pool_t</b>, int, int32_t)&gt; &amp; shm_t::on_create_pool ()</h3>
<p>create a shm pool</p>
<p><b>Parameters</b></p>
<p><i>id</i> pool to create
<br/>
<i>fd</i> file descriptor for the pool
<br/>
<i>size</i> pool size, in bytes</p>
<p>Create a new wl_shm_pool object.</p>

<p>The pool can be used to create shared memory based buffer objects. The server will mmap size bytes of the passed file descriptor, to use as backing memory for the pool.</p>
<p>Definition at line <b>1747</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void shm_t::post_invalid_fd (std::string const &amp; msg)</h3>
<p>Post error: mmapping the file descriptor failed.</p>
<p>Definition at line <b>1768</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void shm_t::post_invalid_format (std::string const &amp; msg)</h3>
<p>Post error: buffer format is not known.</p>
<p>Definition at line <b>1758</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void shm_t::post_invalid_stride (std::string const &amp; msg)</h3>
<p>Post error: invalid size or stride during pool or buffer creation.</p>
<p>Definition at line <b>1763</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::shm_t::format_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>format</b> function.</p>
<p>Definition at line <b>477</b> of file <b>wayland-server-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
