---
title: "wayland_server_xdg_popup_t(3)"
name: "wayland_server_xdg_popup_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_xdg_popup_t/"
description: "wayland::server::xdg_popup_t – short-lived, popup surfaces for menus"
---

<p>wayland::server::xdg_popup_t – short-lived, popup surfaces for menus</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-extra.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
remove xdg_popup interface std::function&lt; void(seat_t, uint32_t)&gt; &amp; on_grab ()
make the popup take an explicit grab std::function&lt; void(xdg_positioner_t, uint32_t)&gt; &amp; on_reposition ()
recalculate the popup's location void configure (int32_t x, int32_t y, int32_t width, int32_t height, bool post=true)
configure the popup surface void popup_done (bool post=true)
popup interaction is done void repositioned (uint32_t token, bool post=true)
signal the completion of a repositioned request bool can_repositioned () const
Check whether the repositioned function is available with the currently bound version of the protocol. void post_invalid_grab (std::string const &amp;msg)
Post error: tried to grab after being mapped. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t configure_since_version = 1 Minimum protocol version required for the configure function. static constexpr std::uint32_t popup_done_since_version = 1 Minimum protocol version required for the popup_done function. static constexpr std::uint32_t repositioned_since_version = 3 Minimum protocol version required for the repositioned function.</p><h2>Detailed Description</h2>
<p>short-lived, popup surfaces for menus</p>
<p>A popup surface is a short-lived, temporary surface. It can be used to implement for example menus, popovers, tooltips and other similar user interface concepts.</p>

<p>A popup can be made to take an explicit grab. See xdg_popup.grab for details.</p>

<p>When the popup is dismissed, a popup_done event will be sent out, and at the same time the surface will be unmapped. See the xdg_popup.popup_done event for details.</p>

<p>Explicitly destroying the xdg_popup object will also dismiss the popup and unmap the surface. Clients that want to dismiss the popup when another surface of their own is clicked should dismiss the popup using the destroy request.</p>

<p>A newly created xdg_popup will be stacked on top of all previously created xdg_popup surfaces associated with the same xdg_toplevel.</p>

<p>The parent of an xdg_popup must be mapped (see the xdg_surface description) before the xdg_popup itself.</p>

<p>The client must call wl_surface.commit on the corresponding wl_surface for the xdg_popup state to take effect.</p>
<p>Definition at line <b>1881</b> of file <b>wayland-server-protocol-extra.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>bool xdg_popup_t::can_repositioned () const</h3>
<p>Check whether the <b>repositioned</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>1476</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void xdg_popup_t::configure (int32_t x, int32_t y, int32_t width, int32_t height, bool post = true)</h3>
<p>configure the popup surface</p>
<p><b>Parameters</b></p>
<p><i>x</i> x position relative to parent surface window geometry
<br/>
<i>y</i> y position relative to parent surface window geometry
<br/>
<i>width</i> window geometry width
<br/>
<i>height</i> window geometry height</p>
<p>This event asks the popup surface to configure itself given the configuration. The configured state should not be applied immediately. See xdg_surface.configure for details.</p>

<p>The x and y arguments represent the position the popup was placed at given the xdg_positioner rule, relative to the upper left corner of the window geometry of the parent surface.</p>

<p>For version 2 or older, the configure event for an xdg_popup is only ever sent once for the initial configuration. Starting with version 3, it may be sent again if the popup is setup with an xdg_positioner with set_reactive requested, or in response to xdg_popup.reposition requests.</p>
<p>Definition at line <b>1461</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; xdg_popup_t::on_destroy ()</h3>
<p>remove xdg_popup interface This destroys the popup. Explicitly destroying the xdg_popup object will also dismiss the popup, and unmap the surface.</p>

<p>If this xdg_popup is not the &quot;topmost&quot; popup, a protocol error will be sent.</p>
<p>Definition at line <b>1443</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(<b>seat_t</b>, uint32_t)&gt; &amp; xdg_popup_t::on_grab ()</h3>
<p>make the popup take an explicit grab</p>
<p><b>Parameters</b></p>
<p><i>seat</i> the wl_seat of the user event
<br/>
<i>serial</i> the serial of the user event</p>
<p>This request makes the created popup take an explicit grab. An explicit grab will be dismissed when the user dismisses the popup, or when the client destroys the xdg_popup. This can be done by the user clicking outside the surface, using the keyboard, or even locking the screen through closing the lid or a timeout.</p>

<p>If the compositor denies the grab, the popup will be immediately dismissed.</p>

<p>This request must be used in response to some sort of user action like a button press, key press, or touch down event. The serial number of the event should be passed as 'serial'.</p>

<p>The parent of a grabbing popup must either be an xdg_toplevel surface or another xdg_popup with an explicit grab. If the parent is another xdg_popup it means that the popups are nested, with this popup now being the topmost popup.</p>

<p>Nested popups must be destroyed in the reverse order they were created in, e.g. the only popup you are allowed to destroy at all times is the topmost one.</p>

<p>When compositors choose to dismiss a popup, they may dismiss every nested grabbing popup as well. When a compositor dismisses popups, it will follow the same dismissing order as required from the client.</p>

<p>The parent of a grabbing popup must either be another xdg_popup with an active explicit grab, or an xdg_popup or xdg_toplevel, if there are no explicit grabs already taken.</p>

<p>If the topmost grabbing popup is destroyed, the grab will be returned to the parent of the popup, if that parent previously had an explicit grab.</p>

<p>If the parent is a grabbing popup which has already been dismissed, this popup will be immediately dismissed. If the parent is a popup that did not take an explicit grab, an error will be raised.</p>

<p>During a popup grab, the client owning the grab will receive pointer and touch events for all their surfaces as normal (similar to an &quot;owner-events&quot; grab in X11 parlance), while the top most grabbing popup will always have keyboard focus.</p>
<p>Definition at line <b>1449</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(<b>xdg_positioner_t</b>, uint32_t)&gt; &amp; xdg_popup_t::on_reposition ()</h3>
<p>recalculate the popup's location</p>
<p><b>Parameters</b></p>
<p><i>positioner</i>
<br/>
<i>token</i> reposition request token</p>
<p>Reposition an already-mapped popup. The popup will be placed given the details in the passed xdg_positioner object, and a xdg_popup.repositioned followed by xdg_popup.configure and xdg_surface.configure will be emitted in response. Any parameters set by the previous positioner will be discarded.</p>

<p>The passed token will be sent in the corresponding xdg_popup.repositioned event. The new popup position will not take effect until the corresponding configure event is acknowledged by the client. See xdg_popup.repositioned for details. The token itself is opaque, and has no other special meaning.</p>

<p>If multiple reposition requests are sent, the compositor may skip all but the last one.</p>

<p>If the popup is repositioned in response to a configure event for its parent, the client should send an xdg_positioner.set_parent_configure and possibly an xdg_positioner.set_parent_size request to allow the compositor to properly constrain the popup.</p>

<p>If the popup is repositioned together with a parent that is being resized, but not in response to a configure event, the client should send an xdg_positioner.set_parent_size request.</p>
<p>Definition at line <b>1455</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void xdg_popup_t::popup_done (bool post = true)</h3>
<p>popup interaction is done The popup_done event is sent out when a popup is dismissed by the compositor. The client should destroy the xdg_popup object at this point.</p>
<p>Definition at line <b>1466</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void xdg_popup_t::post_invalid_grab (std::string const &amp; msg)</h3>
<p>Post error: tried to grab after being mapped.</p>
<p>Definition at line <b>1481</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void xdg_popup_t::repositioned (uint32_t token, bool post = true)</h3>
<p>signal the completion of a repositioned request</p>
<p><b>Parameters</b></p>
<p><i>token</i> reposition request token</p>
<p>The repositioned event is sent as part of a popup configuration sequence, together with xdg_popup.configure and lastly xdg_surface.configure to notify the completion of a reposition request.</p>

<p>The repositioned event is to notify about the completion of a xdg_popup.reposition request. The token argument is the token passed in the xdg_popup.reposition request.</p>

<p>Immediately after this event is emitted, xdg_popup.configure and xdg_surface.configure will be sent with the updated size and position, as well as a new configure serial.</p>

<p>The client should optionally update the content of the popup, but must acknowledge the new popup configuration for the new position to take effect. See xdg_surface.ack_configure for details.</p>
<p>Definition at line <b>1471</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::xdg_popup_t::configure_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>configure</b> function.</p>
<p>Definition at line <b>2024</b> of file <b>wayland-server-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::server::xdg_popup_t::popup_done_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>popup_done</b> function.</p>
<p>Definition at line <b>2037</b> of file <b>wayland-server-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::server::xdg_popup_t::repositioned_since_version = 3 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>repositioned</b> function.</p>
<p>Definition at line <b>2063</b> of file <b>wayland-server-protocol-extra.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
