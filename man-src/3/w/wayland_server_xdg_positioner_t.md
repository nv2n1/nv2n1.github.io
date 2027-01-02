---
title: "wayland_server_xdg_positioner_t(3)"
name: "wayland_server_xdg_positioner_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_xdg_positioner_t/"
description: "wayland::server::xdg_positioner_t – child surface positioner"
---

<p>wayland::server::xdg_positioner_t – child surface positioner</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-extra.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the xdg_positioner object std::function&lt; void(int32_t, int32_t)&gt; &amp; on_set_size ()
set the size of the to-be positioned rectangle std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; on_set_anchor_rect ()
set the anchor rectangle within the parent surface std::function&lt; void(xdg_positioner_anchor)&gt; &amp; on_set_anchor ()
set anchor rectangle anchor std::function&lt; void(xdg_positioner_gravity)&gt; &amp; on_set_gravity ()
set child surface gravity std::function&lt; void(xdg_positioner_constraint_adjustment)&gt; &amp; on_set_constraint_adjustment ()
set the adjustment to be done when constrained std::function&lt; void(int32_t, int32_t)&gt; &amp; on_set_offset ()
set surface position offset std::function&lt; void()&gt; &amp; on_set_reactive ()
continuously reconstrain the surface std::function&lt; void(int32_t, int32_t)&gt; &amp; on_set_parent_size ()
std::function&lt; void(uint32_t)&gt; &amp; on_set_parent_configure ()
set parent configure this is a response to void post_invalid_input (std::string const &amp;msg)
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
<p>Definition at line <b>787</b> of file <b>wayland-server-protocol-extra.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; xdg_positioner_t::on_destroy ()</h3>
<p>destroy the xdg_positioner object Notify the compositor that the xdg_positioner will no longer be used.</p>
<p>Definition at line <b>1024</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(xdg_positioner_anchor)&gt; &amp; xdg_positioner_t::on_set_anchor ()</h3>
<p>set anchor rectangle anchor</p>
<p><b>Parameters</b></p>
<p><i>anchor</i> anchor</p>
<p>Defines the anchor point for the anchor rectangle. The specified anchor is used derive an anchor point that the child surface will be positioned relative to. If a corner anchor is set (e.g. 'top_left' or 'bottom_right'), the anchor point will be at the specified corner; otherwise, the derived anchor point will be centered on the specified edge, or in the center of the anchor rectangle if no edge is specified.</p>
<p>Definition at line <b>1042</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; xdg_positioner_t::on_set_anchor_rect ()</h3>
<p>set the anchor rectangle within the parent surface</p>
<p><b>Parameters</b></p>
<p><i>x</i> x position of anchor rectangle
<br/>
<i>y</i> y position of anchor rectangle
<br/>
<i>width</i> width of anchor rectangle
<br/>
<i>height</i> height of anchor rectangle</p>
<p>Specify the anchor rectangle within the parent surface that the child surface will be placed relative to. The rectangle is relative to the window geometry as defined by xdg_surface.set_window_geometry of the parent surface.</p>

<p>When the xdg_positioner object is used to position a child surface, the anchor rectangle may not extend outside the window geometry of the positioned child's parent surface.</p>

<p>If a negative size is set the invalid_input error is raised.</p>
<p>Definition at line <b>1036</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(<b>xdg_positioner_constraint_adjustment</b>)&gt; &amp; xdg_positioner_t::on_set_constraint_adjustment ()</h3>
<p>set the adjustment to be done when constrained</p>
<p><b>Parameters</b></p>
<p><i>constraint_adjustment</i> bit mask of constraint adjustments</p>
<p>Specify how the window should be positioned if the originally intended position caused the surface to be constrained, meaning at least partially outside positioning boundaries set by the compositor. The adjustment is set by constructing a bitmask describing the adjustment to be made when the surface is constrained on that axis.</p>

<p>If no bit for one axis is set, the compositor will assume that the child surface should not change its position on that axis when constrained.</p>

<p>If more than one bit for one axis is set, the order of how adjustments are applied is specified in the corresponding adjustment descriptions.</p>

<p>The default adjustment is none.</p>
<p>Definition at line <b>1054</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(xdg_positioner_gravity)&gt; &amp; xdg_positioner_t::on_set_gravity ()</h3>
<p>set child surface gravity</p>
<p><b>Parameters</b></p>
<p><i>gravity</i> gravity direction</p>
<p>Defines in what direction a surface should be positioned, relative to the anchor point of the parent surface. If a corner gravity is specified (e.g. 'bottom_right' or 'top_left'), then the child surface will be placed towards the specified gravity; otherwise, the child surface will be centered over the anchor point on any axis that had no gravity specified.</p>
<p>Definition at line <b>1048</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t)&gt; &amp; xdg_positioner_t::on_set_offset ()</h3>
<p>set surface position offset</p>
<p><b>Parameters</b></p>
<p><i>x</i> surface position x offset
<br/>
<i>y</i> surface position y offset</p>
<p>Specify the surface position offset relative to the position of the anchor on the anchor rectangle and the anchor on the surface. For example if the anchor of the anchor rectangle is at (x, y), the surface has the gravity bottom|right, and the offset is (ox, oy), the calculated surface position will be (x + ox, y + oy). The offset position of the surface is the one used for constraint testing. See set_constraint_adjustment.</p>

<p>An example use case is placing a popup menu on top of a user interface element, while aligning the user interface element of the parent surface with some user interface element placed somewhere in the popup surface.</p>
<p>Definition at line <b>1060</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; xdg_positioner_t::on_set_parent_configure ()</h3>
<p>set parent configure this is a response to</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of parent configure event</p>
<p>Set the serial of an xdg_surface.configure event this positioner will be used in response to. The compositor may use this information together with set_parent_size to determine what future state the popup should be constrained using.</p>
<p>Definition at line <b>1078</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t)&gt; &amp; xdg_positioner_t::on_set_parent_size ()</h3>
<p><b>Parameters</b></p>
<p><i>parent_width</i> future window geometry width of parent
<br/>
<i>parent_height</i> future window geometry height of parent</p>
<p>Set the parent window geometry the compositor should use when positioning the popup. The compositor may use this information to determine the future state the popup should be constrained using. If this doesn't match the dimension of the parent the popup is eventually positioned against, the behavior is undefined.</p>

<p>The arguments are given in the surface-local coordinate space.</p>
<p>Definition at line <b>1072</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; xdg_positioner_t::on_set_reactive ()</h3>
<p>continuously reconstrain the surface When set reactive, the surface is reconstrained if the conditions used for constraining changed, e.g. the parent window moved.</p>

<p>If the conditions changed and the popup was reconstrained, an xdg_popup.configure event is sent with updated geometry, followed by an xdg_surface.configure event.</p>
<p>Definition at line <b>1066</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t)&gt; &amp; xdg_positioner_t::on_set_size ()</h3>
<p>set the size of the to-be positioned rectangle</p>
<p><b>Parameters</b></p>
<p><i>width</i> width of positioned rectangle
<br/>
<i>height</i> height of positioned rectangle</p>
<p>Set the size of the surface that is to be positioned with the positioner object. The size is in surface-local coordinates and corresponds to the window geometry. See xdg_surface.set_window_geometry.</p>

<p>If a zero or negative size is set the invalid_input error is raised.</p>
<p>Definition at line <b>1030</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void xdg_positioner_t::post_invalid_input (std::string const &amp; msg)</h3>
<p>Post error: invalid input provided.</p>
<p>Definition at line <b>1084</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
