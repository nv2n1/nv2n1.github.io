---
title: "wayland_server_zxdg_positioner_v6_t(3)"
name: "wayland_server_zxdg_positioner_v6_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zxdg_positioner_v6_t/"
description: "wayland::server::zxdg_positioner_v6_t – child surface positioner"
---

<p>wayland::server::zxdg_positioner_v6_t – child surface positioner</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the xdg_positioner object std::function&lt; void(int32_t, int32_t)&gt; &amp; on_set_size ()
set the size of the to-be positioned rectangle std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; on_set_anchor_rect ()
set the anchor rectangle within the parent surface std::function&lt; void(zxdg_positioner_v6_anchor)&gt; &amp; on_set_anchor ()
set anchor rectangle anchor edges std::function&lt; void(zxdg_positioner_v6_gravity)&gt; &amp; on_set_gravity ()
set child surface gravity std::function&lt; void(zxdg_positioner_v6_constraint_adjustment)&gt; &amp; on_set_constraint_adjustment ()
set the adjustment to be done when constrained std::function&lt; void(int32_t, int32_t)&gt; &amp; on_set_offset ()
set surface position offset void post_invalid_input (std::string const &amp;msg)
Post error: invalid input provided. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h2>Detailed Description</h2>
<p>child surface positioner</p>
<p>The xdg_positioner provides a collection of rules for the placement of a child surface relative to a parent surface. Rules can be defined to ensure the child surface remains within the visible area's borders, and to specify how the child surface changes its position, such as sliding along an axis, or flipping around a rectangle. These positioner-created rules are constrained by the requirement that a child surface must intersect with or be at least partially adjacent to its parent surface.</p>

<p>See the various requests for details about possible rules.</p>

<p>At the time of the request, the compositor makes a copy of the rules specified by the xdg_positioner. Thus, after the request is complete the xdg_positioner object can be destroyed or reused; further changes to the object will have no effect on previous usages.</p>

<p>For an xdg_positioner object to be considered complete, it must have a non-zero size set by set_size, and a non-zero anchor rectangle set by set_anchor_rect. Passing an incomplete xdg_positioner object when positioning a surface raises an error.</p>
<p>Definition at line <b>8929</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; zxdg_positioner_v6_t::on_destroy ()</h3>
<p>destroy the xdg_positioner object Notify the compositor that the xdg_positioner will no longer be used.</p>
<p>Definition at line <b>8285</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(zxdg_positioner_v6_anchor)&gt; &amp; zxdg_positioner_v6_t::on_set_anchor ()</h3>
<p>set anchor rectangle anchor edges</p>
<p><b>Parameters</b></p>
<p><i>anchor</i> bit mask of anchor edges</p>
<p>Defines a set of edges for the anchor rectangle. These are used to derive an anchor point that the child surface will be positioned relative to. If two orthogonal edges are specified (e.g. 'top' and 'left'), then the anchor point will be the intersection of the edges (e.g. the top left position of the rectangle); otherwise, the derived anchor point will be centered on the specified edge, or in the center of the anchor rectangle if no edge is specified.</p>

<p>If two parallel anchor edges are specified (e.g. 'left' and 'right'), the invalid_input error is raised.</p>
<p>Definition at line <b>8303</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; zxdg_positioner_v6_t::on_set_anchor_rect ()</h3>
<p>set the anchor rectangle within the parent surface</p>
<p><b>Parameters</b></p>
<p><i>x</i> x position of anchor rectangle
<br/>
<i>y</i> y position of anchor rectangle
<br/>
<i>width</i> width of anchor rectangle
<br/>
<i>height</i> height of anchor rectangle</p>
<p>Specify the anchor rectangle within the parent surface that the child surface will be placed relative to. The rectangle is relative to the window geometry as defined by xdg_surface.set_window_geometry of the parent surface. The rectangle must be at least 1x1 large.</p>

<p>When the xdg_positioner object is used to position a child surface, the anchor rectangle may not extend outside the window geometry of the positioned child's parent surface.</p>

<p>If a zero or negative size is set the invalid_input error is raised.</p>
<p>Definition at line <b>8297</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zxdg_positioner_v6_constraint_adjustment</b>)&gt; &amp; zxdg_positioner_v6_t::on_set_constraint_adjustment ()</h3>
<p>set the adjustment to be done when constrained</p>
<p><b>Parameters</b></p>
<p><i>constraint_adjustment</i> bit mask of constraint adjustments</p>
<p>Specify how the window should be positioned if the originally intended position caused the surface to be constrained, meaning at least partially outside positioning boundaries set by the compositor. The adjustment is set by constructing a bitmask describing the adjustment to be made when the surface is constrained on that axis.</p>

<p>If no bit for one axis is set, the compositor will assume that the child surface should not change its position on that axis when constrained.</p>

<p>If more than one bit for one axis is set, the order of how adjustments are applied is specified in the corresponding adjustment descriptions.</p>

<p>The default adjustment is none.</p>
<p>Definition at line <b>8315</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(zxdg_positioner_v6_gravity)&gt; &amp; zxdg_positioner_v6_t::on_set_gravity ()</h3>
<p>set child surface gravity</p>
<p><b>Parameters</b></p>
<p><i>gravity</i> bit mask of gravity directions</p>
<p>Defines in what direction a surface should be positioned, relative to the anchor point of the parent surface. If two orthogonal gravities are specified (e.g. 'bottom' and 'right'), then the child surface will be placed in the specified direction; otherwise, the child surface will be centered over the anchor point on any axis that had no gravity specified.</p>

<p>If two parallel gravities are specified (e.g. 'left' and 'right'), the invalid_input error is raised.</p>
<p>Definition at line <b>8309</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t)&gt; &amp; zxdg_positioner_v6_t::on_set_offset ()</h3>
<p>set surface position offset</p>
<p><b>Parameters</b></p>
<p><i>x</i> surface position x offset
<br/>
<i>y</i> surface position y offset</p>
<p>Specify the surface position offset relative to the position of the anchor on the anchor rectangle and the anchor on the surface. For example if the anchor of the anchor rectangle is at (x, y), the surface has the gravity bottom|right, and the offset is (ox, oy), the calculated surface position will be (x + ox, y + oy). The offset position of the surface is the one used for constraint testing. See set_constraint_adjustment.</p>

<p>An example use case is placing a popup menu on top of a user interface element, while aligning the user interface element of the parent surface with some user interface element placed somewhere in the popup surface.</p>
<p>Definition at line <b>8321</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t)&gt; &amp; zxdg_positioner_v6_t::on_set_size ()</h3>
<p>set the size of the to-be positioned rectangle</p>
<p><b>Parameters</b></p>
<p><i>width</i> width of positioned rectangle
<br/>
<i>height</i> height of positioned rectangle</p>
<p>Set the size of the surface that is to be positioned with the positioner object. The size is in surface-local coordinates and corresponds to the window geometry. See xdg_surface.set_window_geometry.</p>

<p>If a zero or negative size is set the invalid_input error is raised.</p>
<p>Definition at line <b>8291</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zxdg_positioner_v6_t::post_invalid_input (std::string const &amp; msg)</h3>
<p>Post error: invalid input provided.</p>
<p>Definition at line <b>8327</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
