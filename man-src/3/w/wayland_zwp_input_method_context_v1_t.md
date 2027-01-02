---
title: "wayland_zwp_input_method_context_v1_t(3)"
name: "wayland_zwp_input_method_context_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_zwp_input_method_context_v1_t/"
description: "wayland::zwp_input_method_context_v1_t – input method context"
---

<p>wayland::zwp_input_method_context_v1_t – input method context</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void commit_string (uint32_t serial, std::string const &amp;text) commit string void preedit_string (uint32_t serial, std::string const &amp;text, std::string const &amp;commit) pre-edit string void preedit_styling (uint32_t index, uint32_t length, zwp_text_input_v1_preedit_style const &amp;style) pre-edit styling void preedit_cursor (int32_t index) pre-edit cursor void delete_surrounding_text (int32_t index, uint32_t length) delete text void cursor_position (int32_t index, int32_t anchor) set cursor to a new position void modifiers_map (array_t const &amp;map) void keysym (uint32_t serial, uint32_t time, uint32_t sym, keyboard_key_state const &amp;state, uint32_t modifiers) keysym keyboard_t grab_keyboard () grab hardware keyboard void key (uint32_t serial, uint32_t time, uint32_t key, keyboard_key_state const &amp;state) forward key event void modifiers (uint32_t serial, uint32_t mods_depressed, uint32_t mods_latched, uint32_t mods_locked, uint32_t group) forward modifiers event void language (uint32_t serial, std::string const &amp;language) void text_direction (uint32_t serial, uint32_t direction) std::function&lt; void(std::string, uint32_t, uint32_t)&gt; &amp; on_surrounding_text () surrounding text event std::function&lt; void(zwp_text_input_v1_content_hint, zwp_text_input_v1_content_purpose)&gt; &amp; on_content_type () std::function&lt; void(uint32_t, uint32_t)&gt; &amp; on_invoke_action () std::function&lt; void(uint32_t)&gt; &amp; on_commit_state () std::function&lt; void(std::string)&gt; &amp; on_preferred_language () uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t commit_string_since_version = 1 Minimum protocol version required for the commit_string function. static constexpr std::uint32_t preedit_string_since_version = 1 Minimum protocol version required for the preedit_string function. static constexpr std::uint32_t preedit_styling_since_version = 1 Minimum protocol version required for the preedit_styling function. static constexpr std::uint32_t preedit_cursor_since_version = 1 Minimum protocol version required for the preedit_cursor function. static constexpr std::uint32_t delete_surrounding_text_since_version = 1 Minimum protocol version required for the delete_surrounding_text function. static constexpr std::uint32_t cursor_position_since_version = 1 Minimum protocol version required for the cursor_position function. static constexpr std::uint32_t modifiers_map_since_version = 1 Minimum protocol version required for the modifiers_map function. static constexpr std::uint32_t keysym_since_version = 1 Minimum protocol version required for the keysym function. static constexpr std::uint32_t grab_keyboard_since_version = 1 Minimum protocol version required for the grab_keyboard function. static constexpr std::uint32_t key_since_version = 1 Minimum protocol version required for the key function. static constexpr std::uint32_t modifiers_since_version = 1 Minimum protocol version required for the modifiers function. static constexpr std::uint32_t language_since_version = 1 Minimum protocol version required for the language function. static constexpr std::uint32_t text_direction_since_version = 1 Minimum protocol version required for the text_direction function.</p><h2>Detailed Description</h2>
<p>input method context</p>
<p>Corresponds to a text input on the input method side. An input method context is created on text input activation on the input method side. It allows receiving information about the text input from the application via events. Input method contexts do not keep state after deactivation and should be destroyed after deactivation is handled.</p>

<p>Text is generally UTF-8 encoded, indices and lengths are in bytes.</p>

<p>Serials are used to synchronize the state between the text input and an input method. New serials are sent by the text input in the commit_state request and are used by the input method to indicate the known text input state in events like preedit_string, commit_string, and keysym. The text input can then ignore events from the input method which are based on an outdated state (for example after a reset).</p>

<p>Warning! The protocol described in this file is experimental and backward incompatible changes may be made. Backward compatible changes may be added together with the corresponding interface version bump. Backward incompatible changes are done by bumping the version number in the protocol and interface names and resetting the interface version. Once the protocol is to be declared stable, the 'z' prefix and the version number in the protocol and interface names are removed and the interface version number is reset.</p>
<p>Definition at line <b>705</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>void zwp_input_method_context_v1_t::commit_string (uint32_t serial, std::string const &amp; text)</h3>
<p>commit string</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the latest known text input state
<br/>
<i>text</i></p>
<p>Send the commit string text for insertion to the application.</p>

<p>The text to commit could be either just a single character after a key press or the result of some composing (pre-edit). It could be also an empty text when some text should be removed (see delete_surrounding_text) or when the input cursor should be moved (see cursor_position).</p>

<p>Any previously set composing text will be removed.</p>
<p>Definition at line <b>4543</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_input_method_context_v1_t::cursor_position (int32_t index, int32_t anchor)</h3>
<p>set cursor to a new position</p>
<p><b>Parameters</b></p>
<p><i>index</i>
<br/>
<i>anchor</i></p>
<p>Set the cursor and anchor to a new position. Index is the new cursor position in bytes (when &gt;= 0 this is relative to the end of the inserted text, otherwise it is relative to the beginning of the inserted text). Anchor is the new anchor position in bytes (when &gt;= 0 this is relative to the end of the inserted text, otherwise it is relative to the beginning of the inserted text). When there should be no selected text, anchor should be the same as index.</p>

<p>This request will be handled on the text_input side directly following a commit_string request.</p>
<p>Definition at line <b>4573</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_input_method_context_v1_t::delete_surrounding_text (int32_t index, uint32_t length)</h3>
<p>delete text</p>
<p><b>Parameters</b></p>
<p><i>index</i>
<br/>
<i>length</i></p>
<p>Remove the surrounding text.</p>

<p>This request will be handled on the text_input side directly following a commit_string request.</p>
<p>Definition at line <b>4567</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3><b>keyboard_t</b> zwp_input_method_context_v1_t::grab_keyboard ()</h3>
<p>grab hardware keyboard Allow an input method to receive hardware keyboard input and process key events to generate text events (with pre-edit) over the wire. This allows input methods which compose multiple key events for inputting text like it is done for CJK languages.</p>
<p>Definition at line <b>4591</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_input_method_context_v1_t::key (uint32_t serial, uint32_t time, uint32_t key, keyboard_key_state const &amp; state)</h3>
<p>forward key event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial from wl_keyboard::key
<br/>
<i>time</i> time from wl_keyboard::key
<br/>
<i>key</i> key from wl_keyboard::key
<br/>
<i>state</i> state from wl_keyboard::key</p>
<p>Forward a wl_keyboard::key event to the client that was not processed by the input method itself. Should be used when filtering key events with grab_keyboard. The arguments should be the ones from the wl_keyboard::key event.</p>

<p>For generating custom key events use the keysym request instead.</p>
<p>Definition at line <b>4598</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_input_method_context_v1_t::keysym (uint32_t serial, uint32_t time, uint32_t sym, keyboard_key_state const &amp; state, uint32_t modifiers)</h3>
<p>keysym</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the latest known text input state
<br/>
<i>time</i>
<br/>
<i>sym</i>
<br/>
<i>state</i>
<br/>
<i>modifiers</i></p>
<p>Notify when a key event was sent. Key events should not be used for normal text input operations, which should be done with commit_string, delete_surrounding_text, etc. The key event follows the wl_keyboard key event convention. Sym is an XKB keysym, state is a wl_keyboard key_state.</p>
<p>Definition at line <b>4585</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_input_method_context_v1_t::language (uint32_t serial, std::string const &amp; language)</h3>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the latest known text input state
<br/>
<i>language</i></p>
<p>Definition at line <b>4610</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_input_method_context_v1_t::modifiers (uint32_t serial, uint32_t mods_depressed, uint32_t mods_latched, uint32_t mods_locked, uint32_t group)</h3>
<p>forward modifiers event</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial from wl_keyboard::modifiers
<br/>
<i>mods_depressed</i> mods_depressed from wl_keyboard::modifiers
<br/>
<i>mods_latched</i> mods_latched from wl_keyboard::modifiers
<br/>
<i>mods_locked</i> mods_locked from wl_keyboard::modifiers
<br/>
<i>group</i> group from wl_keyboard::modifiers</p>
<p>Forward a wl_keyboard::modifiers event to the client that was not processed by the input method itself. Should be used when filtering key events with grab_keyboard. The arguments should be the ones from the wl_keyboard::modifiers event.</p>
<p>Definition at line <b>4604</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_input_method_context_v1_t::modifiers_map (array_t const &amp; map)</h3>
<p><b>Parameters</b></p>
<p><i>map</i></p>
<p>Definition at line <b>4579</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; zwp_input_method_context_v1_t::on_commit_state ()</h3>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of text input state</p>
<p>Definition at line <b>4642</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_text_input_v1_content_hint</b>, zwp_text_input_v1_content_purpose)&gt; &amp; zwp_input_method_context_v1_t::on_content_type ()</h3>
<p><b>Parameters</b></p>
<p><i>hint</i>
<br/>
<i>purpose</i></p>
<p>Definition at line <b>4632</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t)&gt; &amp; zwp_input_method_context_v1_t::on_invoke_action ()</h3>
<p><b>Parameters</b></p>
<p><i>button</i>
<br/>
<i>index</i></p>
<p>Definition at line <b>4637</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(std::string)&gt; &amp; zwp_input_method_context_v1_t::on_preferred_language ()</h3>
<p><b>Parameters</b></p>
<p><i>language</i></p>
<p>Definition at line <b>4647</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(std::string, uint32_t, uint32_t)&gt; &amp; zwp_input_method_context_v1_t::on_surrounding_text ()</h3>
<p>surrounding text event</p>
<p><b>Parameters</b></p>
<p><i>text</i>
<br/>
<i>cursor</i>
<br/>
<i>anchor</i></p>
<p>The plain surrounding text around the input position. Cursor is the position in bytes within the surrounding text relative to the beginning of the text. Anchor is the position in bytes of the selection anchor within the surrounding text relative to the beginning of the text. If there is no selected text then anchor is the same as cursor.</p>
<p>Definition at line <b>4622</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>void zwp_input_method_context_v1_t::preedit_cursor (int32_t index)</h3>
<p>pre-edit cursor</p>
<p><b>Parameters</b></p>
<p><i>index</i></p>
<p>Set the cursor position inside the composing text (as byte offset) relative to the start of the composing text.</p>

<p>When index is negative no cursor should be displayed.</p>

<p>This request should be sent before sending a preedit_string request.</p>
<p>Definition at line <b>4561</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_input_method_context_v1_t::preedit_string (uint32_t serial, std::string const &amp; text, std::string const &amp; commit)</h3>
<p>pre-edit string</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the latest known text input state
<br/>
<i>text</i>
<br/>
<i>commit</i></p>
<p>Send the pre-edit string text to the application text input.</p>

<p>The commit text can be used to replace the pre-edit text on reset (for example on unfocus).</p>

<p>Previously sent preedit_style and preedit_cursor requests are also processed by the text_input.</p>
<p>Definition at line <b>4549</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_input_method_context_v1_t::preedit_styling (uint32_t index, uint32_t length, zwp_text_input_v1_preedit_style const &amp; style)</h3>
<p>pre-edit styling</p>
<p><b>Parameters</b></p>
<p><i>index</i>
<br/>
<i>length</i>
<br/>
<i>style</i></p>
<p>Set the styling information on composing text. The style is applied for length in bytes from index relative to the beginning of the composing text (as byte offset). Multiple styles can be applied to a composing text.</p>

<p>This request should be sent before sending a preedit_string request.</p>
<p>Definition at line <b>4555</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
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
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h3>void zwp_input_method_context_v1_t::text_direction (uint32_t serial, uint32_t direction)</h3>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the latest known text input state
<br/>
<i>direction</i></p>
<p>Definition at line <b>4616</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::zwp_input_method_context_v1_t::commit_string_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>commit_string</b> function.</p>
<p>Definition at line <b>752</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_input_method_context_v1_t::cursor_position_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>cursor_position</b> function.</p>
<p>Definition at line <b>846</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_input_method_context_v1_t::delete_surrounding_text_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>delete_surrounding_text</b> function.</p>
<p>Definition at line <b>824</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_input_method_context_v1_t::grab_keyboard_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>grab_keyboard</b> function.</p>
<p>Definition at line <b>889</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_input_method_context_v1_t::key_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>key</b> function.</p>
<p>Definition at line <b>909</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_input_method_context_v1_t::keysym_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>keysym</b> function.</p>
<p>Definition at line <b>875</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_input_method_context_v1_t::language_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>language</b> function.</p>
<p>Definition at line <b>939</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_input_method_context_v1_t::modifiers_map_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>modifiers_map</b> function.</p>
<p>Definition at line <b>856</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_input_method_context_v1_t::modifiers_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>modifiers</b> function.</p>
<p>Definition at line <b>928</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_input_method_context_v1_t::preedit_cursor_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>preedit_cursor</b> function.</p>
<p>Definition at line <b>808</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_input_method_context_v1_t::preedit_string_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>preedit_string</b> function.</p>
<p>Definition at line <b>772</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_input_method_context_v1_t::preedit_styling_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>preedit_styling</b> function.</p>
<p>Definition at line <b>791</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_input_method_context_v1_t::text_direction_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>text_direction</b> function.</p>
<p>Definition at line <b>950</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
