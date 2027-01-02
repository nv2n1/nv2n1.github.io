---
title: "wayland_zwp_pointer_gestures_v1_t(3)"
name: "wayland_zwp_pointer_gestures_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_zwp_pointer_gestures_v1_t/"
description: "wayland::zwp_pointer_gestures_v1_t – touchpad gestures"
---

<p>wayland::zwp_pointer_gestures_v1_t – touchpad gestures</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>zwp_pointer_gesture_swipe_v1_t get_swipe_gesture (pointer_t const &amp;pointer) get swipe gesture zwp_pointer_gesture_pinch_v1_t get_pinch_gesture (pointer_t const &amp;pointer) get pinch gesture void release () destroy the pointer gesture object bool can_release () const Check whether the release function is available with the currently bound version of the protocol. zwp_pointer_gesture_hold_v1_t get_hold_gesture (pointer_t const &amp;pointer) get hold gesture bool can_get_hold_gesture () const Check whether the get_hold_gesture function is available with the currently bound version of the protocol. uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t get_swipe_gesture_since_version = 1 Minimum protocol version required for the get_swipe_gesture function. static constexpr std::uint32_t get_pinch_gesture_since_version = 1 Minimum protocol version required for the get_pinch_gesture function. static constexpr std::uint32_t release_since_version = 2 Minimum protocol version required for the release function. static constexpr std::uint32_t get_hold_gesture_since_version = 3 Minimum protocol version required for the get_hold_gesture function.</p><h2>Detailed Description</h2>
<p>touchpad gestures</p>
<p>A global interface to provide semantic touchpad gestures for a given pointer.</p>

<p>Three gestures are currently supported: swipe, pinch, and hold. Pinch and swipe gestures follow a three-stage cycle: begin, update, end, hold gestures follow a two-stage cycle: begin and end. All gestures are identified by a unique id.</p>

<p>Warning! The protocol described in this file is experimental and backward incompatible changes may be made. Backward compatible changes may be added together with the corresponding interface version bump. Backward incompatible changes are done by bumping the version number in the protocol and interface names and resetting the interface version. Once the protocol is to be declared stable, the 'z' prefix and the version number in the protocol and interface names are removed and the interface version number is reset.</p>
<p>Definition at line <b>2810</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>bool zwp_pointer_gestures_v1_t::can_get_hold_gesture () const</h3>
<p>Check whether the <b>get_hold_gesture</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>6026</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>bool zwp_pointer_gestures_v1_t::can_release () const</h3>
<p>Check whether the <b>release</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>6014</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
<p>Get the interface name (class) of a proxy object.</p>
<p><b>Returns</b></p>
<p>The interface name of the object associated with the proxy</p> <h3><b>zwp_pointer_gesture_hold_v1_t</b> zwp_pointer_gestures_v1_t::get_hold_gesture (<b>pointer_t</b> const &amp; pointer)</h3>
<p>get hold gesture</p>
<p><b>Parameters</b></p>
<p><i>pointer</i></p>
<p>Create a hold gesture object. See the wl_pointer_gesture_hold interface for details.</p>
<p>Definition at line <b>6020</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>uint32_t wayland::proxy_t::get_id () const [inherited]</h3>
<p>Get the id of a proxy object.</p>
<p><b>Returns</b></p>
<p>The id the object associated with the proxy</p> <h3><b>zwp_pointer_gesture_pinch_v1_t</b> zwp_pointer_gestures_v1_t::get_pinch_gesture (<b>pointer_t</b> const &amp; pointer)</h3>
<p>get pinch gesture</p>
<p><b>Parameters</b></p>
<p><i>pointer</i></p>
<p>Create a pinch gesture object. See the wl_pointer_gesture_pinch interface for details.</p>
<p>Definition at line <b>6002</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3><b>zwp_pointer_gesture_swipe_v1_t</b> zwp_pointer_gestures_v1_t::get_swipe_gesture (<b>pointer_t</b> const &amp; pointer)</h3>
<p>get swipe gesture</p>
<p><b>Parameters</b></p>
<p><i>pointer</i></p>
<p>Create a swipe gesture object. See the wl_pointer_gesture_swipe interface for details.</p>
<p>Definition at line <b>5995</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>uint32_t wayland::proxy_t::get_version () const [inherited]</h3>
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
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void zwp_pointer_gestures_v1_t::release ()</h3>
<p>destroy the pointer gesture object Destroy the pointer gesture object. Swipe, pinch and hold objects created via this gesture object remain valid.</p>
<p>Definition at line <b>6009</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::zwp_pointer_gestures_v1_t::get_hold_gesture_since_version = 3 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>get_hold_gesture</b> function.</p>
<p>Definition at line <b>2886</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_pointer_gestures_v1_t::get_pinch_gesture_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>get_pinch_gesture</b> function.</p>
<p>Definition at line <b>2856</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_pointer_gestures_v1_t::get_swipe_gesture_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>get_swipe_gesture</b> function.</p>
<p>Definition at line <b>2843</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_pointer_gestures_v1_t::release_since_version = 2 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>release</b> function.</p>
<p>Definition at line <b>2868</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
