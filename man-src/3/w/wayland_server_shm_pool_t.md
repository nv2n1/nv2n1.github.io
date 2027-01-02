---
title: "wayland_server_shm_pool_t(3)"
name: "wayland_server_shm_pool_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_shm_pool_t/"
description: "wayland::server::shm_pool_t – a shared memory pool"
---

<p>wayland::server::shm_pool_t – a shared memory pool</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(buffer_t, int32_t, int32_t, int32_t, int32_t, shm_format)&gt; &amp; on_create_buffer ()
create a buffer from the pool std::function&lt; void()&gt; &amp; on_destroy ()
destroy the pool std::function&lt; void(int32_t)&gt; &amp; on_resize ()
change the size of the pool mapping bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>a shared memory pool</p>
<p>The wl_shm_pool object encapsulates a piece of memory shared between the compositor and client. Through the wl_shm_pool object, the client can allocate shared memory wl_buffer objects. All objects created through the same pool share the same underlying mapped memory. Reusing the mapped memory avoids the setup/teardown overhead and is useful when interactively resizing a surface or for many small buffers.</p>
<p>Definition at line <b>328</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void(<b>buffer_t</b>, int32_t, int32_t, int32_t, int32_t, shm_format)&gt; &amp; shm_pool_t::on_create_buffer ()</h3>
<p>create a buffer from the pool</p>
<p><b>Parameters</b></p>
<p><i>id</i> buffer to create
<br/>
<i>offset</i> buffer byte offset within the pool
<br/>
<i>width</i> buffer width, in pixels
<br/>
<i>height</i> buffer height, in pixels
<br/>
<i>stride</i> number of bytes from the beginning of one row to the beginning of the next row
<br/>
<i>format</i> buffer pixel format</p>
<p>Create a wl_buffer object from the pool.</p>

<p>The buffer is created offset bytes into the pool and has width and height as specified. The stride argument specifies the number of bytes from the beginning of one row to the beginning of the next. The format is the pixel format of the buffer and must be one of those advertised through the wl_shm.format event.</p>

<p>A buffer will keep a reference to the pool it was created from so it is valid to destroy the pool immediately after creating a buffer from it.</p>
<p>Definition at line <b>1692</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; shm_pool_t::on_destroy ()</h3>
<p>destroy the pool Destroy the shared memory pool.</p>

<p>The mmapped memory will be released when all buffers that have been created from this pool are gone.</p>
<p>Definition at line <b>1698</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(int32_t)&gt; &amp; shm_pool_t::on_resize ()</h3>
<p>change the size of the pool mapping</p>
<p><b>Parameters</b></p>
<p><i>size</i> new size of the pool, in bytes</p>
<p>This request will cause the server to remap the backing memory for the pool from the file descriptor passed when the pool was created, but using the new size. This request can only be used to make the pool bigger.</p>

<pre>This request only changes the amount of bytes that are mmapped
by the server and does not touch the file corresponding to the
file descriptor passed at creation time. It is the client's
responsibility to ensure that the file is at least as big as
the new pool size.
</pre>
<p>Definition at line <b>1704</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
