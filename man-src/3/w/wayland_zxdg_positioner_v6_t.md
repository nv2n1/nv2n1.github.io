---
title: "wayland_zxdg_positioner_v6_t(3)"
name: "wayland_zxdg_positioner_v6_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_zxdg_positioner_v6_t/"
description: "wayland::zxdg_positioner_v6_t – child surface positioner"
---

<p>wayland::zxdg_positioner_v6_t – child surface positioner</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void set_size (int32_t width, int32_t height) set the size of the to-be positioned rectangle void set_anchor_rect (int32_t x, int32_t y, int32_t width, int32_t height) set the anchor rectangle within the parent surface void set_anchor (zxdg_positioner_v6_anchor const &amp;anchor) set anchor rectangle anchor edges void set_gravity (zxdg_positioner_v6_gravity const &amp;gravity) set child surface gravity void set_constraint_adjustment (zxdg_positioner_v6_constraint_adjustment const &amp;constraint_adjustment) set the adjustment to be done when constrained void set_offset (int32_t x, int32_t y) set surface position offset uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t set_size_since_version = 1 Minimum protocol version required for the set_size function. static constexpr std::uint32_t set_anchor_rect_since_version = 1 Minimum protocol version required for the set_anchor_rect function. static constexpr std::uint32_t set_anchor_since_version = 1 Minimum protocol version required for the set_anchor function. static constexpr std::uint32_t set_gravity_since_version = 1 Minimum protocol version required for the set_gravity function. static constexpr std::uint32_t set_constraint_adjustment_since_version = 1 Minimum protocol version required for the set_constraint_adjustment function. static constexpr std::uint32_t set_offset_since_version = 1 Minimum protocol version required for the set_offset function.</p><h2>Detailed Description</h2>
<p>child surface positioner</p>
<p>The xdg_positioner provides a collection of rules for the placement of a child surface relative to a parent surface. Rules can be defined to ensure the child surface remains within the visible area's borders, and to specify how the child surface changes its position, such as sliding along an axis, or flipping around a rectangle. These positioner-created rules are constrained by the requirement that a child surface must intersect with or be at least partially adjacent to its parent surface.</p>

<p>See the various requests for details about possible rules.</p>

<p>At the time of the request, the compositor makes a copy of the rules specified by the xdg_positioner. Thus, after the request is complete the xdg_positioner object can be destroyed or reused; further changes to the object will have no effect on previous usages.</p>

<p>For an xdg_positioner object to be considered complete, it must have a non-zero size set by set_size, and a non-zero anchor rectangle set by set_anchor_rect. Passing an incomplete xdg_positioner object when positioning a surface raises an error.</p>
<p>Definition at line <b>7821</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
<p>Underlying wl_proxy type and properties of a <b>proxy_t</b> that affect construction, destruction, and event handling</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>standard </i></b></dt> 
<dd>C pointer is a standard type compatible with wl_proxy*. Events are dispatched and it is destructed when the <b>proxy_t</b> is destructed. User data is set.</dd> 
<dt><b><i>display </i></b></dt> 
<dd>C pointer is a wl_display*. No events are dispatched, wl_display_disconnect is called when the <b>proxy_t</b> is destructed. User data is set.</dd> 
<dt><b><i>foreign </i></b></dt> 
<dd>C pointer is a standard type compatible with wl_proxy*, but another library owns it and it should not be touched in a way that could affect the operation of the other library. No events are dispatched, wl_proxy_destroy is not called when the <b>proxy_t</b> is destructed, user data is not touched. Consequently, there is no reference counting for the <b>proxy_t</b>. Lifetime of such wrappers should preferably be short to minimize the chance that the owning library decides to destroy the wl_proxy.</dd> 
<dt><b><i>proxy_wrapper </i></b></dt> 
<dd>C pointer is a wl_proxy* that was constructed with wl_proxy_create_wrapper. No events are dispatched, wl_proxy_wrapper_destroy is called when the <b>proxy_t</b> is destroyed. Reference counting is active. A reference to the <b>proxy_t</b> creating this proxy wrapper is held to extend its lifetime until after the proxy wrapper is destroyed.</dd>
</dl>
<p>Definition at line <b>117</b> of file <b>wayland-client.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>wl_proxy * wayland::proxy_t::c_ptr () const [inherited]</h3>
<p>Get a pointer to the underlying C struct.</p>
<p><b>Returns</b></p>
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
<p>Get the interface name (class) of a proxy object.</p>
<p><b>Returns</b></p>
<p>The interface name of the object associated with the proxy</p> <h3>uint32_t wayland::proxy_t::get_id () const [inherited]</h3>
<p>Get the id of a proxy object.</p>
<p><b>Returns</b></p>
<p>The id the object associated with the proxy</p> <h3>uint32_t wayland::proxy_t::get_version () const [inherited]</h3>
<p>Get the protocol object version of a proxy object. Gets the protocol object version of a proxy object, or 0 if the proxy was created with unversioned API.</p>

<p>A returned value of 0 means that no version information is available, so the caller must make safe assumptions about the object's real version.</p>

<p><b>display_t</b> will always return version 0.</p>

<p><b>Returns</b></p>
<p>The protocol object version of the proxy or 0</p> <h3><b>wrapper_type</b> wayland::proxy_t::get_wrapper_type () const [inline], [inherited]</h3>
<p>Get the type of a proxy object.</p>
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void zxdg_positioner_v6_t::set_anchor (zxdg_positioner_v6_anchor const &amp; anchor)</h3>
<p>set anchor rectangle anchor edges</p>
<p><b>Parameters</b></p>
<p><i>anchor</i> bit mask of anchor edges</p>
<p>Defines a set of edges for the anchor rectangle. These are used to derive an anchor point that the child surface will be positioned relative to. If two orthogonal edges are specified (e.g. 'top' and 'left'), then the anchor point will be the intersection of the edges (e.g. the top left position of the rectangle); otherwise, the derived anchor point will be centered on the specified edge, or in the center of the anchor rectangle if no edge is specified.</p>

<p>If two parallel anchor edges are specified (e.g. 'left' and 'right'), the invalid_input error is raised.</p>
<p>Definition at line <b>9780</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zxdg_positioner_v6_t::set_anchor_rect (int32_t x, int32_t y, int32_t width, int32_t height)</h3>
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
<p>Definition at line <b>9774</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zxdg_positioner_v6_t::set_constraint_adjustment (<b>zxdg_positioner_v6_constraint_adjustment</b> const &amp; constraint_adjustment)</h3>
<p>set the adjustment to be done when constrained</p>
<p><b>Parameters</b></p>
<p><i>constraint_adjustment</i> bit mask of constraint adjustments</p>
<p>Specify how the window should be positioned if the originally intended position caused the surface to be constrained, meaning at least partially outside positioning boundaries set by the compositor. The adjustment is set by constructing a bitmask describing the adjustment to be made when the surface is constrained on that axis.</p>

<p>If no bit for one axis is set, the compositor will assume that the child surface should not change its position on that axis when constrained.</p>

<p>If more than one bit for one axis is set, the order of how adjustments are applied is specified in the corresponding adjustment descriptions.</p>

<p>The default adjustment is none.</p>
<p>Definition at line <b>9792</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zxdg_positioner_v6_t::set_gravity (zxdg_positioner_v6_gravity const &amp; gravity)</h3>
<p>set child surface gravity</p>
<p><b>Parameters</b></p>
<p><i>gravity</i> bit mask of gravity directions</p>
<p>Defines in what direction a surface should be positioned, relative to the anchor point of the parent surface. If two orthogonal gravities are specified (e.g. 'bottom' and 'right'), then the child surface will be placed in the specified direction; otherwise, the child surface will be centered over the anchor point on any axis that had no gravity specified.</p>

<p>If two parallel gravities are specified (e.g. 'left' and 'right'), the invalid_input error is raised.</p>
<p>Definition at line <b>9786</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zxdg_positioner_v6_t::set_offset (int32_t x, int32_t y)</h3>
<p>set surface position offset</p>
<p><b>Parameters</b></p>
<p><i>x</i> surface position x offset
<br/>
<i>y</i> surface position y offset</p>
<p>Specify the surface position offset relative to the position of the anchor on the anchor rectangle and the anchor on the surface. For example if the anchor of the anchor rectangle is at (x, y), the surface has the gravity bottom|right, and the offset is (ox, oy), the calculated surface position will be (x + ox, y + oy). The offset position of the surface is the one used for constraint testing. See set_constraint_adjustment.</p>

<p>An example use case is placing a popup menu on top of a user interface element, while aligning the user interface element of the parent surface with some user interface element placed somewhere in the popup surface.</p>
<p>Definition at line <b>9798</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h3>void zxdg_positioner_v6_t::set_size (int32_t width, int32_t height)</h3>
<p>set the size of the to-be positioned rectangle</p>
<p><b>Parameters</b></p>
<p><i>width</i> width of positioned rectangle
<br/>
<i>height</i> height of positioned rectangle</p>
<p>Set the size of the surface that is to be positioned with the positioner object. The size is in surface-local coordinates and corresponds to the window geometry. See xdg_surface.set_window_geometry.</p>

<p>If a zero or negative size is set the invalid_input error is raised.</p>
<p>Definition at line <b>9768</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::zxdg_positioner_v6_t::set_anchor_rect_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_anchor_rect</b> function.</p>
<p>Definition at line <b>7882</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_positioner_v6_t::set_anchor_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_anchor</b> function.</p>
<p>Definition at line <b>7903</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_positioner_v6_t::set_constraint_adjustment_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_constraint_adjustment</b> function.</p>
<p>Definition at line <b>7947</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_positioner_v6_t::set_gravity_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_gravity</b> function.</p>
<p>Definition at line <b>7923</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_positioner_v6_t::set_offset_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_offset</b> function.</p>
<p>Definition at line <b>7970</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_positioner_v6_t::set_size_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_size</b> function.</p>
<p>Definition at line <b>7858</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
