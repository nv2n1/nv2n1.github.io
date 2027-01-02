---
title: "wayland_server_seat_t(3)"
name: "wayland_server_seat_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_seat_t/"
description: "wayland::server::seat_t – group of input devices"
---

<p>wayland::server::seat_t – group of input devices</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(pointer_t)&gt; &amp; on_get_pointer ()
return pointer object std::function&lt; void(keyboard_t)&gt; &amp; on_get_keyboard ()
return keyboard object std::function&lt; void(touch_t)&gt; &amp; on_get_touch ()
return touch object std::function&lt; void()&gt; &amp; on_release ()
release the seat object void capabilities (seat_capability const &amp;capabilities, bool post=true)
seat capabilities changed void name (std::string const &amp;name, bool post=true)
unique identifier for this seat bool can_name () const
Check whether the name function is available with the currently bound version of the protocol. void post_missing_capability (std::string const &amp;msg)
Post error: get_pointer, get_keyboard or get_touch called on seat without the matching capability. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t capabilities_since_version = 1 Minimum protocol version required for the capabilities function. static constexpr std::uint32_t name_since_version = 2 Minimum protocol version required for the name function.</p><h2>Detailed Description</h2>
<p>group of input devices</p>
<p>A seat is a group of keyboards, pointer and touch devices. This object is published as a global during start up, or when such a device is hot plugged. A seat typically has a pointer and maintains a keyboard focus and a pointer focus.</p>
<p>Definition at line <b>2609</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>bool seat_t::can_name () const</h3>
<p>Check whether the <b>name</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2601</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void seat_t::capabilities (<b>seat_capability</b> const &amp; capabilities, bool post = true)</h3>
<p>seat capabilities changed</p>
<p><b>Parameters</b></p>
<p><i>capabilities</i> capabilities of the seat</p>
<p>This is emitted whenever a seat gains or loses the pointer, keyboard or touch capabilities. The argument is a capability enum containing the complete set of capabilities this seat has.</p>

<p>When the pointer capability is added, a client may create a wl_pointer object using the wl_seat.get_pointer request. This object will receive pointer events until the capability is removed in the future.</p>

<p>When the pointer capability is removed, a client should destroy the wl_pointer objects associated with the seat where the capability was removed, using the wl_pointer.release request. No further pointer events will be received on these objects.</p>

<p>In some compositors, if a seat regains the pointer capability and a client has a previously obtained wl_pointer object of version 4 or less, that object may start sending pointer events again. This behavior is considered a misinterpretation of the intended behavior and must not be relied upon by the client. wl_pointer objects of version 5 or later must not send events if created before the most recent event notifying the client of an added pointer capability.</p>

<p>The above behavior also applies to wl_keyboard and wl_touch with the keyboard and touch capabilities, respectively.</p>
<p>Definition at line <b>2591</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void seat_t::name (std::string const &amp; name, bool post = true)</h3>
<p>unique identifier for this seat</p>
<p><b>Parameters</b></p>
<p><i>name</i> seat identifier</p>
<p>In a multi-seat configuration the seat name can be used by clients to help identify which physical devices the seat represents.</p>

<p>The seat name is a UTF-8 string with no convention defined for its contents. Each name is unique among all wl_seat globals. The name is only guaranteed to be unique for the current compositor instance.</p>

<p>The same seat names are used for all clients. Thus, the name can be shared across processes to refer to a specific wl_seat global.</p>

<p>The name event is sent after binding to the seat global. This event is only sent once per seat object, and the name does not change over the lifetime of the wl_seat global.</p>

<p>Compositors may re-use the same seat name if the wl_seat global is destroyed and re-created later.</p>
<p>Definition at line <b>2596</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>keyboard_t</b>)&gt; &amp; seat_t::on_get_keyboard ()</h3>
<p>return keyboard object</p>
<p><b>Parameters</b></p>
<p><i>id</i> seat keyboard</p>
<p>The ID provided will be initialized to the wl_keyboard interface for this seat.</p>

<p>This request only takes effect if the seat has the keyboard capability, or has had the keyboard capability in the past. It is a protocol violation to issue this request on a seat that has never had the keyboard capability. The missing_capability error will be sent in this case.</p>
<p>Definition at line <b>2573</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>pointer_t</b>)&gt; &amp; seat_t::on_get_pointer ()</h3>
<p>return pointer object</p>
<p><b>Parameters</b></p>
<p><i>id</i> seat pointer</p>
<p>The ID provided will be initialized to the wl_pointer interface for this seat.</p>

<p>This request only takes effect if the seat has the pointer capability, or has had the pointer capability in the past. It is a protocol violation to issue this request on a seat that has never had the pointer capability. The missing_capability error will be sent in this case.</p>
<p>Definition at line <b>2567</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void(<b>touch_t</b>)&gt; &amp; seat_t::on_get_touch ()</h3>
<p>return touch object</p>
<p><b>Parameters</b></p>
<p><i>id</i> seat touch interface</p>
<p>The ID provided will be initialized to the wl_touch interface for this seat.</p>

<p>This request only takes effect if the seat has the touch capability, or has had the touch capability in the past. It is a protocol violation to issue this request on a seat that has never had the touch capability. The missing_capability error will be sent in this case.</p>
<p>Definition at line <b>2579</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; seat_t::on_release ()</h3>
<p>release the seat object Using this request a client can tell the server that it is not going to use the seat object anymore.</p>
<p>Definition at line <b>2585</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void seat_t::post_missing_capability (std::string const &amp; msg)</h3>
<p>Post error: get_pointer, get_keyboard or get_touch called on seat without the matching capability.</p>
<p>Definition at line <b>2606</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::seat_t::capabilities_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>capabilities</b> function.</p>
<p>Definition at line <b>2724</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::seat_t::name_since_version = 2 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>name</b> function.</p>
<p>Definition at line <b>2751</b> of file <b>wayland-server-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
