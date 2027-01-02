---
title: "wayland_server_zwp_keyboard_shortcuts_inhibitor_v1_t(3)"
name: "wayland_server_zwp_keyboard_shortcuts_inhibitor_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_keyboard_shortcuts_inhibitor_v1_t/"
description: "wayland::server::zwp_keyboard_shortcuts_inhibitor_v1_t – context object for keyboard shortcuts inhibitor"
---

<p>wayland::server::zwp_keyboard_shortcuts_inhibitor_v1_t – context object for keyboard shortcuts inhibitor</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the keyboard shortcuts inhibitor object void active (bool post=true)
shortcuts are inhibited void inactive (bool post=true)
shortcuts are restored bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t active_since_version = 1 Minimum protocol version required for the active function. static constexpr std::uint32_t inactive_since_version = 1 Minimum protocol version required for the inactive function.</p><h2>Detailed Description</h2>
<p>context object for keyboard shortcuts inhibitor</p>
<p>A keyboard shortcuts inhibitor instructs the compositor to ignore its own keyboard shortcuts when the associated surface has keyboard focus. As a result, when the surface has keyboard focus on the given seat, it will receive all key events originating from the specified seat, even those which would normally be caught by the compositor for its own shortcuts.</p>

<p>The Wayland compositor is however under no obligation to disable all of its shortcuts, and may keep some special key combo for its own use, including but not limited to one allowing the user to forcibly restore normal keyboard events routing in the case of an unwilling client. The compositor may also use the same key combo to reactivate an existing shortcut inhibitor that was previously deactivated on user request.</p>

<p>When the compositor restores its own keyboard shortcuts, an &quot;inactive&quot; event is emitted to notify the client that the keyboard shortcuts inhibitor is not effectively active for the surface and seat any more, and the client should not expect to receive all keyboard events.</p>

<p>When the keyboard shortcuts inhibitor is inactive, the client has no way to forcibly reactivate the keyboard shortcuts inhibitor.</p>

<p>The user can chose to re-enable a previously deactivated keyboard shortcuts inhibitor using any mechanism the compositor may offer, in which case the compositor will send an &quot;active&quot; event to notify the client.</p>

<p>If the surface is destroyed, unmapped, or loses the seat's keyboard focus, the keyboard shortcuts inhibitor becomes irrelevant and the compositor will restore its own keyboard shortcuts but no &quot;inactive&quot; event is emitted in this case.</p>
<p>Definition at line <b>1489</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zwp_keyboard_shortcuts_inhibitor_v1_t::active (bool post = true)</h3>
<p>shortcuts are inhibited This event indicates that the shortcut inhibitor is active.</p>

<p>The compositor sends this event every time compositor shortcuts are inhibited on behalf of the surface. When active, the client may receive input events normally reserved by the compositor (see zwp_keyboard_shortcuts_inhibitor_v1).</p>

<p>This occurs typically when the initial request &quot;inhibit_shortcuts&quot; first becomes active or when the user instructs the compositor to re-enable and existing shortcuts inhibitor using any mechanism offered by the compositor.</p>
<p>Definition at line <b>4885</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void zwp_keyboard_shortcuts_inhibitor_v1_t::inactive (bool post = true)</h3>
<p>shortcuts are restored This event indicates that the shortcuts inhibitor is inactive, normal shortcuts processing is restored by the compositor.</p>
<p>Definition at line <b>4890</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_keyboard_shortcuts_inhibitor_v1_t::on_destroy ()</h3>
<p>destroy the keyboard shortcuts inhibitor object Remove the keyboard shortcuts inhibitor from the associated wl_surface.</p>
<p>Definition at line <b>4879</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_keyboard_shortcuts_inhibitor_v1_t::active_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>active</b> function.</p>
<p>Definition at line <b>1541</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_keyboard_shortcuts_inhibitor_v1_t::inactive_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>inactive</b> function.</p>
<p>Definition at line <b>1553</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
