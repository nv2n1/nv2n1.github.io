---
title: "wayland_server_viewport_t(3)"
name: "wayland_server_viewport_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_viewport_t/"
description: "wayland::server::viewport_t – crop and scale interface to a wl_surface"
---

<p>wayland::server::viewport_t – crop and scale interface to a wl_surface</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-extra.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
remove scaling and cropping from the surface std::function&lt; void(double, double, double, double)&gt; &amp; on_set_source ()
set the source rectangle for cropping std::function&lt; void(int32_t, int32_t)&gt; &amp; on_set_destination ()
set the surface size for scaling void post_bad_value (std::string const &amp;msg)
Post error: negative or zero values in width or height. void post_bad_size (std::string const &amp;msg)
Post error: destination size is not integer. void post_out_of_buffer (std::string const &amp;msg)
Post error: source rectangle extends outside of the content area. void post_no_surface (std::string const &amp;msg)
Post error: the wl_surface was destroyed. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>crop and scale interface to a wl_surface</p>
<p>An additional interface to a wl_surface object, which allows the client to specify the cropping and scaling of the surface contents.</p>

<p>This interface works with two concepts: the source rectangle (src_x, src_y, src_width, src_height), and the destination size (dst_width, dst_height). The contents of the source rectangle are scaled to the destination size, and content outside the source rectangle is ignored. This state is double-buffered, and is applied on the next wl_surface.commit.</p>

<p>The two parts of crop and scale state are independent: the source rectangle, and the destination size. Initially both are unset, that is, no scaling is applied. The whole of the current wl_buffer is used as the source, and the surface size is as defined in wl_surface.attach.</p>

<p>If the destination size is set, it causes the surface size to become dst_width, dst_height. The source (rectangle) is scaled to exactly this size. This overrides whatever the attached wl_buffer size is, unless the wl_buffer is NULL. If the wl_buffer is NULL, the surface has no content and therefore no size. Otherwise, the size is always at least 1x1 in surface local coordinates.</p>

<p>If the source rectangle is set, it defines what area of the wl_buffer is taken as the source. If the source rectangle is set and the destination size is not set, then src_width and src_height must be integers, and the surface size becomes the source rectangle size. This results in cropping without scaling. If src_width or src_height are not integers and destination size is not set, the bad_size protocol error is raised when the surface state is applied.</p>

<p>The coordinate transformations from buffer pixel coordinates up to the surface-local coordinates happen in the following order:</p>
<dl> 
<dt>1.</dt> 
<dd>buffer_transform (wl_surface.set_buffer_transform)</dd> 
<dt>2.</dt> 
<dd>buffer_scale (wl_surface.set_buffer_scale)</dd> 
<dt>3.</dt> 
<dd>crop and scale (wp_viewport.set*) This means, that the source rectangle coordinates of crop and scale are given in the coordinates after the buffer transform and scale, i.e. in the coordinates that would be the surface-local coordinates if the crop and scale was not applied.</dd>
</dl>
<p>If src_x or src_y are negative, the bad_value protocol error is raised. Otherwise, if the source rectangle is partially or completely outside of the non-NULL wl_buffer, then the out_of_buffer protocol error is raised when the surface state is applied. A NULL wl_buffer does not raise the out_of_buffer error.</p>

<p>The x, y arguments of wl_surface.attach are applied as normal to the surface. They indicate how many pixels to remove from the surface size from the left and the top. In other words, they are still in the surface-local coordinate system, just like dst_width and dst_height are.</p>

<p>If the wl_surface associated with the wp_viewport is destroyed, all wp_viewport requests except 'destroy' raise the protocol error no_surface.</p>

<p>If the wp_viewport object is destroyed, the crop and scale state is removed from the wl_surface. The change will be applied on the next wl_surface.commit.</p>
<p>Definition at line <b>493</b> of file <b>wayland-server-protocol-extra.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; viewport_t::on_destroy ()</h3>
<p>remove scaling and cropping from the surface The associated wl_surface's crop and scale state is removed. The change is applied on the next wl_surface.commit.</p>
<p>Definition at line <b>848</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t)&gt; &amp; viewport_t::on_set_destination ()</h3>
<p>set the surface size for scaling</p>
<p><b>Parameters</b></p>
<p><i>width</i> surface width
<br/>
<i>height</i> surface height</p>
<p>Set the destination size of the associated wl_surface. See wp_viewport for the description, and relation to the wl_buffer size.</p>

<p>If width is -1 and height is -1, the destination size is unset instead. Any other pair of values for width and height that contains zero or negative values raises the bad_value protocol error.</p>

<p>The crop and scale state is double-buffered state, and will be applied on the next wl_surface.commit.</p>
<p>Definition at line <b>860</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(double, double, double, double)&gt; &amp; viewport_t::on_set_source ()</h3>
<p>set the source rectangle for cropping</p>
<p><b>Parameters</b></p>
<p><i>x</i> source rectangle x
<br/>
<i>y</i> source rectangle y
<br/>
<i>width</i> source rectangle width
<br/>
<i>height</i> source rectangle height</p>
<p>Set the source rectangle of the associated wl_surface. See wp_viewport for the description, and relation to the wl_buffer size.</p>

<p>If all of x, y, width and height are -1.0, the source rectangle is unset instead. Any other set of values where width or height are zero or negative, or x or y are negative, raise the bad_value protocol error.</p>

<p>The crop and scale state is double-buffered state, and will be applied on the next wl_surface.commit.</p>
<p>Definition at line <b>854</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void viewport_t::post_bad_size (std::string const &amp; msg)</h3>
<p>Post error: destination size is not integer.</p>
<p>Definition at line <b>871</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void viewport_t::post_bad_value (std::string const &amp; msg)</h3>
<p>Post error: negative or zero values in width or height.</p>
<p>Definition at line <b>866</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>void viewport_t::post_no_surface (std::string const &amp; msg)</h3>
<p>Post error: the wl_surface was destroyed.</p>
<p>Definition at line <b>881</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void viewport_t::post_out_of_buffer (std::string const &amp; msg)</h3>
<p>Post error: source rectangle extends outside of the content area.</p>
<p>Definition at line <b>876</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
