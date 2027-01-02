---
title: "wayland_keyboard_t(3)"
name: "wayland_keyboard_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_keyboard_t/"
description: "wayland::keyboard_t – keyboard input device"
---

<p>wayland::keyboard_t – keyboard input device</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void release () release the keyboard object bool can_release () const Check whether the release function is available with the currently bound version of the protocol. std::function&lt; void(keyboard_keymap_format, int, uint32_t)&gt; &amp; on_keymap () keyboard mapping std::function&lt; void(uint32_t, surface_t, array_t)&gt; &amp; on_enter () enter event std::function&lt; void(uint32_t, surface_t)&gt; &amp; on_leave () leave event std::function&lt; void(uint32_t, uint32_t, uint32_t, keyboard_key_state)&gt; &amp; on_key () key event std::function&lt; void(uint32_t, uint32_t, uint32_t, uint32_t, uint32_t)&gt; &amp; on_modifiers () modifier and group state std::function&lt; void(int32_t, int32_t)&gt; &amp; on_repeat_info () repeat rate and delay uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t release_since_version = 3 Minimum protocol version required for the release function.</p><h2>Detailed Description</h2>
<p>keyboard input device</p>
<p>The wl_keyboard interface represents one or more keyboards associated with a seat.</p>
<p><b>Examples</b> <br/> <b>egl.cpp</b>, and <b>proxy_wrapper.cpp</b>.</p>
<p>Definition at line <b>3117</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>bool keyboard_t::can_release () const</h3>
<p>Check whether the <b>release</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>3124</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>std::function&lt; void(uint32_t, <b>surface_t</b>, array_t)&gt; &amp; keyboard_t::on_enter ()</h3>
<p>enter event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the enter event
<br/>
<i>surface</i> surface gaining keyboard focus
<br/>
<i>keys</i> the currently pressed keys</p>
<p>Notification that this seat's keyboard focus is on a certain surface.</p>

<p>The compositor must send the wl_keyboard.modifiers event after this event.</p>
<p>Definition at line <b>3135</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t, uint32_t, keyboard_key_state)&gt; &amp; keyboard_t::on_key ()</h3>
<p>key event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the key event
<br/>
<i>time</i> timestamp with millisecond granularity
<br/>
<i>key</i> key that produced the event
<br/>
<i>state</i> physical state of the key</p>
<p>A key was pressed or released. The time argument is a timestamp with millisecond granularity, with an undefined base.</p>

<p>The key is a platform-specific key code that can be interpreted by feeding it to the keyboard mapping (see the keymap event).</p>

<p>If this event produces a change in modifiers, then the resulting wl_keyboard.modifiers event must be sent after this event.</p>
<p>Definition at line <b>3145</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(keyboard_keymap_format, int, uint32_t)&gt; &amp; keyboard_t::on_keymap ()</h3>
<p>keyboard mapping</p>
<p><b>Parameters</b></p>
<p><i>format</i> keymap format
<br/>
<i>fd</i> keymap file descriptor
<br/>
<i>size</i> keymap size, in bytes</p>
<p>This event provides a file descriptor to the client which can be memory-mapped in read-only mode to provide a keyboard mapping description.</p>

<p>From version 7 onwards, the fd must be mapped with MAP_PRIVATE by the recipient, as MAP_SHARED may fail.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p>
<p>Definition at line <b>3130</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, <b>surface_t</b>)&gt; &amp; keyboard_t::on_leave ()</h3>
<p>leave event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the leave event
<br/>
<i>surface</i> surface that lost keyboard focus</p>
<p>Notification that this seat's keyboard focus is no longer on a certain surface.</p>

<p>The leave notification is sent before the enter notification for the new focus.</p>

<p>After this event client must assume that all keys, including modifiers, are lifted and also it must stop key repeating if there's some going on.</p>
<p>Definition at line <b>3140</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t, uint32_t, uint32_t, uint32_t)&gt; &amp; keyboard_t::on_modifiers ()</h3>
<p>modifier and group state</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the modifiers event
<br/>
<i>mods_depressed</i> depressed modifiers
<br/>
<i>mods_latched</i> latched modifiers
<br/>
<i>mods_locked</i> locked modifiers
<br/>
<i>group</i> keyboard layout</p>
<p>Notifies clients that the modifier and/or group state has changed, and it should update its local state.</p>
<p>Definition at line <b>3150</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t)&gt; &amp; keyboard_t::on_repeat_info ()</h3>
<p>repeat rate and delay</p>
<p><b>Parameters</b></p>
<p><i>rate</i> the rate of repeating keys in characters per second
<br/>
<i>delay</i> delay in milliseconds since key down until repeating starts</p>
<p>Informs the client about the keyboard's repeat rate and delay.</p>

<p>This event is sent as soon as the wl_keyboard object has been created, and is guaranteed to be received by the client before any key press event.</p>

<p>Negative values for either rate or delay are illegal. A rate of zero will disable any repeating (regardless of the value of delay).</p>

<p>This event can be sent later on as well with a new value if necessary, so clients should continue listening for the event past the creation of wl_keyboard.</p>
<p>Definition at line <b>3155</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void keyboard_t::release ()</h3>
<p>release the keyboard object</p>
<p>Definition at line <b>3119</b> of file <b>wayland-client-protocol.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::keyboard_t::release_since_version = 3 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>release</b> function.</p>
<p>Definition at line <b>3152</b> of file <b>wayland-client-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
