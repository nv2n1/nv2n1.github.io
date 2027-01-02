---
title: "wayland_server_keyboard_t(3)"
name: "wayland_server_keyboard_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_keyboard_t/"
description: "wayland::server::keyboard_t – keyboard input device"
---

<p>wayland::server::keyboard_t – keyboard input device</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_release ()
release the keyboard object void keymap (keyboard_keymap_format const &amp;format, int fd, uint32_t size, bool post=true)
keyboard mapping void enter (uint32_t serial, surface_t const &amp;surface, array_t const &amp;keys, bool post=true)
enter event void leave (uint32_t serial, surface_t const &amp;surface, bool post=true)
leave event void key (uint32_t serial, uint32_t time, uint32_t key, keyboard_key_state const &amp;state, bool post=true)
key event void modifiers (uint32_t serial, uint32_t mods_depressed, uint32_t mods_latched, uint32_t mods_locked, uint32_t group, bool post=true)
modifier and group state void repeat_info (int32_t rate, int32_t delay, bool post=true)
repeat rate and delay bool can_repeat_info () const
Check whether the repeat_info function is available with the currently bound version of the protocol. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t keymap_since_version = 1 Minimum protocol version required for the keymap function. static constexpr std::uint32_t enter_since_version = 1 Minimum protocol version required for the enter function. static constexpr std::uint32_t leave_since_version = 1 Minimum protocol version required for the leave function. static constexpr std::uint32_t key_since_version = 1 Minimum protocol version required for the key function. static constexpr std::uint32_t modifiers_since_version = 1 Minimum protocol version required for the modifiers function. static constexpr std::uint32_t repeat_info_since_version = 4 Minimum protocol version required for the repeat_info function.</p><h2>Detailed Description</h2>
<p>keyboard input device</p>
<p>The wl_keyboard interface represents one or more keyboards associated with a seat.</p>
<p>Definition at line <b>3291</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>bool keyboard_t::can_repeat_info () const</h3>
<p>Check whether the <b>repeat_info</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>2822</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void keyboard_t::enter (uint32_t serial, <b>surface_t</b> const &amp; surface, array_t const &amp; keys, bool post = true)</h3>
<p>enter event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the enter event
<br/>
<i>surface</i> surface gaining keyboard focus
<br/>
<i>keys</i> the currently pressed keys</p>
<p>Notification that this seat's keyboard focus is on a certain surface.</p>

<p>The compositor must send the wl_keyboard.modifiers event after this event.</p>
<p>Definition at line <b>2797</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void keyboard_t::key (uint32_t serial, uint32_t time, uint32_t key, keyboard_key_state const &amp; state, bool post = true)</h3>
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
<p>Definition at line <b>2807</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void keyboard_t::keymap (keyboard_keymap_format const &amp; format, int fd, uint32_t size, bool post = true)</h3>
<p>keyboard mapping</p>
<p><b>Parameters</b></p>
<p><i>format</i> keymap format
<br/>
<i>fd</i> keymap file descriptor
<br/>
<i>size</i> keymap size, in bytes</p>
<p>This event provides a file descriptor to the client which can be memory-mapped in read-only mode to provide a keyboard mapping description.</p>

<p>From version 7 onwards, the fd must be mapped with MAP_PRIVATE by the recipient, as MAP_SHARED may fail.</p>
<p>Definition at line <b>2792</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void keyboard_t::leave (uint32_t serial, <b>surface_t</b> const &amp; surface, bool post = true)</h3>
<p>leave event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial number of the leave event
<br/>
<i>surface</i> surface that lost keyboard focus</p>
<p>Notification that this seat's keyboard focus is no longer on a certain surface.</p>

<p>The leave notification is sent before the enter notification for the new focus.</p>

<p>After this event client must assume that all keys, including modifiers, are lifted and also it must stop key repeating if there's some going on.</p>
<p>Definition at line <b>2802</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void keyboard_t::modifiers (uint32_t serial, uint32_t mods_depressed, uint32_t mods_latched, uint32_t mods_locked, uint32_t group, bool post = true)</h3>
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
<p>Definition at line <b>2812</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; keyboard_t::on_release ()</h3>
<p>release the keyboard object</p>
<p>Definition at line <b>2786</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void keyboard_t::repeat_info (int32_t rate, int32_t delay, bool post = true)</h3>
<p>repeat rate and delay</p>
<p><b>Parameters</b></p>
<p><i>rate</i> the rate of repeating keys in characters per second
<br/>
<i>delay</i> delay in milliseconds since key down until repeating starts</p>
<p>Informs the client about the keyboard's repeat rate and delay.</p>

<p>This event is sent as soon as the wl_keyboard object has been created, and is guaranteed to be received by the client before any key press event.</p>

<p>Negative values for either rate or delay are illegal. A rate of zero will disable any repeating (regardless of the value of delay).</p>

<p>This event can be sent later on as well with a new value if necessary, so clients should continue listening for the event past the creation of wl_keyboard.</p>
<p>Definition at line <b>2817</b> of file <b>wayland-server-protocol.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::keyboard_t::enter_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>enter</b> function.</p>
<p>Definition at line <b>3357</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::keyboard_t::key_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>key</b> function.</p>
<p>Definition at line <b>3400</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::keyboard_t::keymap_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>keymap</b> function.</p>
<p>Definition at line <b>3339</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::keyboard_t::leave_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>leave</b> function.</p>
<p>Definition at line <b>3377</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::keyboard_t::modifiers_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>modifiers</b> function.</p>
<p>Definition at line <b>3417</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>std::uint32_t wayland::server::keyboard_t::repeat_info_since_version = 4 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>repeat_info</b> function.</p>
<p>Definition at line <b>3441</b> of file <b>wayland-server-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
