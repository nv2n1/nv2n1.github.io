---
title: "wayland_server_subcompositor_t(3)"
name: "wayland_server_subcompositor_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_subcompositor_t/"
description: "wayland::server::subcompositor_t – sub-surface compositing"
---

<p>wayland::server::subcompositor_t – sub-surface compositing</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
unbind from the subcompositor interface std::function&lt; void(subsurface_t, surface_t, surface_t)&gt; &amp; on_get_subsurface ()
give a surface the role sub-surface void post_bad_surface (std::string const &amp;msg)
Post error: the to-be sub-surface is invalid. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>sub-surface compositing</p>
<p>The global interface exposing sub-surface compositing capabilities. A wl_surface, that has sub-surfaces associated, is called the parent surface. Sub-surfaces can be arbitrarily nested and create a tree of sub-surfaces.</p>

<p>The root surface in a tree of sub-surfaces is the main surface. The main surface cannot be a sub-surface, because sub-surfaces must always have a parent.</p>

<p>A main surface with its sub-surfaces forms a (compound) window. For window management purposes, this set of wl_surface objects is to be considered as a single window, and it should also behave as such.</p>

<p>The aim of sub-surfaces is to offload some of the compositing work within a window from clients to the compositor. A prime example is a video player with decorations and video in separate wl_surface objects. This should allow the compositor to pass YUV video buffer processing to dedicated overlay hardware when possible.</p>
<p>Definition at line <b>4128</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; subcompositor_t::on_destroy ()</h3>
<p>unbind from the subcompositor interface Informs the server that the client will not be using this protocol object anymore. This does not affect any other objects, wl_subsurface objects included.</p>
<p>Definition at line <b>3097</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>subsurface_t</b>, <b>surface_t</b>, <b>surface_t</b>)&gt; &amp; subcompositor_t::on_get_subsurface ()</h3>
<p>give a surface the role sub-surface</p>
<p><b>Parameters</b></p>
<p><i>id</i> the new sub-surface object ID
<br/>
<i>surface</i> the surface to be turned into a sub-surface
<br/>
<i>parent</i> the parent surface</p>
<p>Create a sub-surface interface for the given surface, and associate it with the given parent surface. This turns a plain wl_surface into a sub-surface.</p>

<p>The to-be sub-surface must not already have another role, and it must not have an existing wl_subsurface object. Otherwise a protocol error is raised.</p>

<p>Adding sub-surfaces to a parent is a double-buffered operation on the parent (see wl_surface.commit). The effect of adding a sub-surface becomes visible on the next time the state of the parent surface is applied.</p>

<p>This request modifies the behaviour of wl_surface.commit request on the sub-surface, see the documentation on wl_subsurface interface.</p>
<p>Definition at line <b>3103</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void subcompositor_t::post_bad_surface (std::string const &amp; msg)</h3>
<p>Post error: the to-be sub-surface is invalid.</p>
<p>Definition at line <b>3109</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
