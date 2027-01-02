---
title: "wayland_seat_t(3)"
name: "wayland_seat_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_seat_t/"
description: "wayland::seat_t – group of input devices"
---

<p>wayland::seat_t – group of input devices</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>pointer_t get_pointer () return pointer object keyboard_t get_keyboard () return keyboard object touch_t get_touch () return touch object void release () release the seat object bool can_release () const Check whether the release function is available with the currently bound version of the protocol. std::function&lt; void(seat_capability)&gt; &amp; on_capabilities () seat capabilities changed std::function&lt; void(std::string)&gt; &amp; on_name () unique identifier for this seat uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t get_pointer_since_version = 1 Minimum protocol version required for the get_pointer function. static constexpr std::uint32_t get_keyboard_since_version = 1 Minimum protocol version required for the get_keyboard function. static constexpr std::uint32_t get_touch_since_version = 1 Minimum protocol version required for the get_touch function. static constexpr std::uint32_t release_since_version = 5 Minimum protocol version required for the release function.</p><h2>Detailed Description</h2>
<p>group of input devices</p>
<p>A seat is a group of keyboards, pointer and touch devices. This object is published as a global during start up, or when such a device is hot plugged. A seat typically has a pointer and maintains a keyboard focus and a pointer focus.</p>
<p><b>Examples</b> <br/> <b>egl.cpp</b>, and <b>proxy_wrapper.cpp</b>.</p>
<p>Definition at line <b>2491</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>bool seat_t::can_release () const</h3>
<p>Check whether the <b>release</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2875</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
<p>Get the interface name (class) of a proxy object.</p>
<p><b>Returns</b></p>
<p>The interface name of the object associated with the proxy</p> <h3>uint32_t wayland::proxy_t::get_id () const [inherited]</h3>
<p>Get the id of a proxy object.</p>
<p><b>Returns</b></p>
<p>The id the object associated with the proxy</p> <h3><b>keyboard_t</b> seat_t::get_keyboard ()</h3>
<p>return keyboard object</p>
<p><b>Returns</b></p>
<p>seat keyboard</p>
<p>The ID provided will be initialized to the wl_keyboard interface for this seat.</p>

<p>This request only takes effect if the seat has the keyboard capability, or has had the keyboard capability in the past. It is a protocol violation to issue this request on a seat that has never had the keyboard capability. The missing_capability error will be sent in this case.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p>
<p>Definition at line <b>2856</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3><b>pointer_t</b> seat_t::get_pointer ()</h3>
<p>return pointer object</p>
<p><b>Returns</b></p>
<p>seat pointer</p>
<p>The ID provided will be initialized to the wl_pointer interface for this seat.</p>

<p>This request only takes effect if the seat has the pointer capability, or has had the pointer capability in the past. It is a protocol violation to issue this request on a seat that has never had the pointer capability. The missing_capability error will be sent in this case.</p>
<p>Definition at line <b>2849</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3><b>touch_t</b> seat_t::get_touch ()</h3>
<p>return touch object</p>
<p><b>Returns</b></p>
<p>seat touch interface</p>
<p>The ID provided will be initialized to the wl_touch interface for this seat.</p>

<p>This request only takes effect if the seat has the touch capability, or has had the touch capability in the past. It is a protocol violation to issue this request on a seat that has never had the touch capability. The missing_capability error will be sent in this case.</p>
<p>Definition at line <b>2863</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>uint32_t wayland::proxy_t::get_version () const [inherited]</h3>
<p>Get the protocol object version of a proxy object. Gets the protocol object version of a proxy object, or 0 if the proxy was created with unversioned API.</p>

<p>A returned value of 0 means that no version information is available, so the caller must make safe assumptions about the object's real version.</p>

<p><b>display_t</b> will always return version 0.</p>

<p><b>Returns</b></p>
<p>The protocol object version of the proxy or 0</p> <h3><b>wrapper_type</b> wayland::proxy_t::get_wrapper_type () const [inline], [inherited]</h3>
<p>Get the type of a proxy object.</p>
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>std::function&lt; void(<b>seat_capability</b>)&gt; &amp; seat_t::on_capabilities ()</h3>
<p>seat capabilities changed</p>
<p><b>Parameters</b></p>
<p><i>capabilities</i> capabilities of the seat</p>
<p>This is emitted whenever a seat gains or loses the pointer, keyboard or touch capabilities. The argument is a capability enum containing the complete set of capabilities this seat has.</p>

<p>When the pointer capability is added, a client may create a wl_pointer object using the wl_seat.get_pointer request. This object will receive pointer events until the capability is removed in the future.</p>

<p>When the pointer capability is removed, a client should destroy the wl_pointer objects associated with the seat where the capability was removed, using the wl_pointer.release request. No further pointer events will be received on these objects.</p>

<p>In some compositors, if a seat regains the pointer capability and a client has a previously obtained wl_pointer object of version 4 or less, that object may start sending pointer events again. This behavior is considered a misinterpretation of the intended behavior and must not be relied upon by the client. wl_pointer objects of version 5 or later must not send events if created before the most recent event notifying the client of an added pointer capability.</p>

<p>The above behavior also applies to wl_keyboard and wl_touch with the keyboard and touch capabilities, respectively.</p>
<p>Definition at line <b>2881</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(std::string)&gt; &amp; seat_t::on_name ()</h3>
<p>unique identifier for this seat</p>
<p><b>Parameters</b></p>
<p><i>name</i> seat identifier</p>
<p>In a multi-seat configuration the seat name can be used by clients to help identify which physical devices the seat represents.</p>

<p>The seat name is a UTF-8 string with no convention defined for its contents. Each name is unique among all wl_seat globals. The name is only guaranteed to be unique for the current compositor instance.</p>

<p>The same seat names are used for all clients. Thus, the name can be shared across processes to refer to a specific wl_seat global.</p>

<p>The name event is sent after binding to the seat global. This event is only sent once per seat object, and the name does not change over the lifetime of the wl_seat global.</p>

<p>Compositors may re-use the same seat name if the wl_seat global is destroyed and re-created later.</p>
<p>Definition at line <b>2886</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void seat_t::release ()</h3>
<p>release the seat object Using this request a client can tell the server that it is not going to use the seat object anymore.</p>
<p>Definition at line <b>2870</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::seat_t::get_keyboard_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>get_keyboard</b> function.</p>
<p>Definition at line <b>2551</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::seat_t::get_pointer_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>get_pointer</b> function.</p>
<p>Definition at line <b>2532</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::seat_t::get_touch_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>get_touch</b> function.</p>
<p>Definition at line <b>2570</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::seat_t::release_since_version = 5 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>release</b> function.</p>
<p>Definition at line <b>2582</b> of file <b>wayland-client-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
