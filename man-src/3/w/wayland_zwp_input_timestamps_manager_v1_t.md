---
title: "wayland_zwp_input_timestamps_manager_v1_t(3)"
name: "wayland_zwp_input_timestamps_manager_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_zwp_input_timestamps_manager_v1_t/"
description: "wayland::zwp_input_timestamps_manager_v1_t – context object for high-resolution input timestamps"
---

<p>wayland::zwp_input_timestamps_manager_v1_t – context object for high-resolution input timestamps</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>zwp_input_timestamps_v1_t get_keyboard_timestamps (keyboard_t const &amp;keyboard) subscribe to high-resolution keyboard timestamp events zwp_input_timestamps_v1_t get_pointer_timestamps (pointer_t const &amp;pointer) subscribe to high-resolution pointer timestamp events zwp_input_timestamps_v1_t get_touch_timestamps (touch_t const &amp;touch) subscribe to high-resolution touch timestamp events uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t get_keyboard_timestamps_since_version = 1 Minimum protocol version required for the get_keyboard_timestamps function. static constexpr std::uint32_t get_pointer_timestamps_since_version = 1 Minimum protocol version required for the get_pointer_timestamps function. static constexpr std::uint32_t get_touch_timestamps_since_version = 1 Minimum protocol version required for the get_touch_timestamps function.</p><h2>Detailed Description</h2>
<p>context object for high-resolution input timestamps</p>
<p>A global interface used for requesting high-resolution timestamps for input events.</p>
<p>Definition at line <b>1165</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>The id the object associated with the proxy</p> <h3><b>zwp_input_timestamps_v1_t</b> zwp_input_timestamps_manager_v1_t::get_keyboard_timestamps (<b>keyboard_t</b> const &amp; keyboard)</h3>
<p>subscribe to high-resolution keyboard timestamp events</p>
<p><b>Parameters</b></p>
<p><i>keyboard</i> the wl_keyboard object for which to get timestamp events</p>
<p>Creates a new input timestamps object that represents a subscription to high-resolution timestamp events for all wl_keyboard events that carry a timestamp.</p>

<p>If the associated wl_keyboard object is invalidated, either through client action (e.g. release) or server-side changes, the input timestamps object becomes inert and the client should destroy it by calling zwp_input_timestamps_v1.destroy.</p>
<p>Definition at line <b>4932</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3><b>zwp_input_timestamps_v1_t</b> zwp_input_timestamps_manager_v1_t::get_pointer_timestamps (<b>pointer_t</b> const &amp; pointer)</h3>
<p>subscribe to high-resolution pointer timestamp events</p>
<p><b>Parameters</b></p>
<p><i>pointer</i> the wl_pointer object for which to get timestamp events</p>
<p>Creates a new input timestamps object that represents a subscription to high-resolution timestamp events for all wl_pointer events that carry a timestamp.</p>

<p>If the associated wl_pointer object is invalidated, either through client action (e.g. release) or server-side changes, the input timestamps object becomes inert and the client should destroy it by calling zwp_input_timestamps_v1.destroy.</p>
<p>Definition at line <b>4939</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3><b>zwp_input_timestamps_v1_t</b> zwp_input_timestamps_manager_v1_t::get_touch_timestamps (<b>touch_t</b> const &amp; touch)</h3>
<p>subscribe to high-resolution touch timestamp events</p>
<p><b>Parameters</b></p>
<p><i>touch</i> the wl_touch object for which to get timestamp events</p>
<p>Creates a new input timestamps object that represents a subscription to high-resolution timestamp events for all wl_touch events that carry a timestamp.</p>

<p>If the associated wl_touch object becomes invalid, either through client action (e.g. release) or server-side changes, the input timestamps object becomes inert and the client should destroy it by calling zwp_input_timestamps_v1.destroy.</p>
<p>Definition at line <b>4946</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>uint32_t wayland::proxy_t::get_version () const [inherited]</h3>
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
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::zwp_input_timestamps_manager_v1_t::get_keyboard_timestamps_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>get_keyboard_timestamps</b> function.</p>
<p>Definition at line <b>1204</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_input_timestamps_manager_v1_t::get_pointer_timestamps_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>get_pointer_timestamps</b> function.</p>
<p>Definition at line <b>1223</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_input_timestamps_manager_v1_t::get_touch_timestamps_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>get_touch_timestamps</b> function.</p>
<p>Definition at line <b>1242</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
