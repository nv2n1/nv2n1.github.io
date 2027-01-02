---
title: "wayland_server_zwp_input_method_context_v1_t(3)"
name: "wayland_server_zwp_input_method_context_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_input_method_context_v1_t/"
description: "wayland::server::zwp_input_method_context_v1_t – input method context"
---

<p>wayland::server::zwp_input_method_context_v1_t – input method context</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(uint32_t, std::string)&gt; &amp; on_commit_string ()
commit string std::function&lt; void(uint32_t, std::string, std::string)&gt; &amp; on_preedit_string ()
pre-edit string std::function&lt; void(uint32_t, uint32_t, zwp_text_input_v1_preedit_style)&gt; &amp; on_preedit_styling ()
pre-edit styling std::function&lt; void(int32_t)&gt; &amp; on_preedit_cursor ()
pre-edit cursor std::function&lt; void(int32_t, uint32_t)&gt; &amp; on_delete_surrounding_text ()
delete text std::function&lt; void(int32_t, int32_t)&gt; &amp; on_cursor_position ()
set cursor to a new position std::function&lt; void(array_t)&gt; &amp; on_modifiers_map ()
std::function&lt; void(uint32_t, uint32_t, uint32_t, keyboard_key_state, uint32_t)&gt; &amp; on_keysym ()
keysym std::function&lt; void(keyboard_t)&gt; &amp; on_grab_keyboard ()
grab hardware keyboard std::function&lt; void(uint32_t, uint32_t, uint32_t, keyboard_key_state)&gt; &amp; on_key ()
forward key event std::function&lt; void(uint32_t, uint32_t, uint32_t, uint32_t, uint32_t)&gt; &amp; on_modifiers ()
forward modifiers event std::function&lt; void(uint32_t, std::string)&gt; &amp; on_language ()
std::function&lt; void(uint32_t, uint32_t)&gt; &amp; on_text_direction ()
void surrounding_text (std::string const &amp;text, uint32_t cursor, uint32_t anchor, bool post=true)
surrounding text event void content_type (zwp_text_input_v1_content_hint const &amp;hint, zwp_text_input_v1_content_purpose const &amp;purpose, bool post=true)
void invoke_action (uint32_t button, uint32_t index, bool post=true)
void commit_state (uint32_t serial, bool post=true)
void preferred_language (std::string const &amp;language, bool post=true)
bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t surrounding_text_since_version = 1 Minimum protocol version required for the surrounding_text function. static constexpr std::uint32_t reset_since_version = 1 Minimum protocol version required for the reset function. static constexpr std::uint32_t content_type_since_version = 1 Minimum protocol version required for the content_type function. static constexpr std::uint32_t invoke_action_since_version = 1 Minimum protocol version required for the invoke_action function. static constexpr std::uint32_t commit_state_since_version = 1 Minimum protocol version required for the commit_state function. static constexpr std::uint32_t preferred_language_since_version = 1 Minimum protocol version required for the preferred_language function.</p><h2>Detailed Description</h2>
<p>input method context</p>
<p>Corresponds to a text input on the input method side. An input method context is created on text input activation on the input method side. It allows receiving information about the text input from the application via events. Input method contexts do not keep state after deactivation and should be destroyed after deactivation is handled.</p>

<p>Text is generally UTF-8 encoded, indices and lengths are in bytes.</p>

<p>Serials are used to synchronize the state between the text input and an input method. New serials are sent by the text input in the commit_state request and are used by the input method to indicate the known text input state in events like preedit_string, commit_string, and keysym. The text input can then ignore events from the input method which are based on an outdated state (for example after a reset).</p>

<p>Warning! The protocol described in this file is experimental and backward incompatible changes may be made. Backward compatible changes may be added together with the corresponding interface version bump. Backward incompatible changes are done by bumping the version number in the protocol and interface names and resetting the interface version. Once the protocol is to be declared stable, the 'z' prefix and the version number in the protocol and interface names are removed and the interface version number is reset.</p>
<p>Definition at line <b>753</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zwp_input_method_context_v1_t::commit_state (uint32_t serial, bool post = true)</h3>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of text input state</p>
<p>Definition at line <b>4523</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_input_method_context_v1_t::content_type (<b>zwp_text_input_v1_content_hint</b> const &amp; hint, zwp_text_input_v1_content_purpose const &amp; purpose, bool post = true)</h3>
<p><b>Parameters</b></p>
<p><i>hint</i>
<br/>
<i>purpose</i></p>
<p>Definition at line <b>4513</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void zwp_input_method_context_v1_t::invoke_action (uint32_t button, uint32_t index, bool post = true)</h3>
<p><b>Parameters</b></p>
<p><i>button</i>
<br/>
<i>index</i></p>
<p>Definition at line <b>4518</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, std::string)&gt; &amp; zwp_input_method_context_v1_t::on_commit_string ()</h3>
<p>commit string</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the latest known text input state
<br/>
<i>text</i></p>
<p>Send the commit string text for insertion to the application.</p>

<p>The text to commit could be either just a single character after a key press or the result of some composing (pre-edit). It could be also an empty text when some text should be removed (see delete_surrounding_text) or when the input cursor should be moved (see cursor_position).</p>

<p>Any previously set composing text will be removed.</p>
<p>Definition at line <b>4425</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t)&gt; &amp; zwp_input_method_context_v1_t::on_cursor_position ()</h3>
<p>set cursor to a new position</p>
<p><b>Parameters</b></p>
<p><i>index</i>
<br/>
<i>anchor</i></p>
<p>Set the cursor and anchor to a new position. Index is the new cursor position in bytes (when &gt;= 0 this is relative to the end of the inserted text, otherwise it is relative to the beginning of the inserted text). Anchor is the new anchor position in bytes (when &gt;= 0 this is relative to the end of the inserted text, otherwise it is relative to the beginning of the inserted text). When there should be no selected text, anchor should be the same as index.</p>

<p>This request will be handled on the text_input side directly following a commit_string request.</p>
<p>Definition at line <b>4455</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t, uint32_t)&gt; &amp; zwp_input_method_context_v1_t::on_delete_surrounding_text ()</h3>
<p>delete text</p>
<p><b>Parameters</b></p>
<p><i>index</i>
<br/>
<i>length</i></p>
<p>Remove the surrounding text.</p>

<p>This request will be handled on the text_input side directly following a commit_string request.</p>
<p>Definition at line <b>4449</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>keyboard_t</b>)&gt; &amp; zwp_input_method_context_v1_t::on_grab_keyboard ()</h3>
<p>grab hardware keyboard</p>
<p><b>Parameters</b></p>
<p><i>keyboard</i></p>
<p>Allow an input method to receive hardware keyboard input and process key events to generate text events (with pre-edit) over the wire. This allows input methods which compose multiple key events for inputting text like it is done for CJK languages.</p>
<p>Definition at line <b>4473</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t, uint32_t, keyboard_key_state)&gt; &amp; zwp_input_method_context_v1_t::on_key ()</h3>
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
<p>Definition at line <b>4479</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t, uint32_t, keyboard_key_state, uint32_t)&gt; &amp; zwp_input_method_context_v1_t::on_keysym ()</h3>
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
<p>Definition at line <b>4467</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, std::string)&gt; &amp; zwp_input_method_context_v1_t::on_language ()</h3>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the latest known text input state
<br/>
<i>language</i></p>
<p>Definition at line <b>4491</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t, uint32_t, uint32_t, uint32_t)&gt; &amp; zwp_input_method_context_v1_t::on_modifiers ()</h3>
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
<p>Definition at line <b>4485</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(array_t)&gt; &amp; zwp_input_method_context_v1_t::on_modifiers_map ()</h3>
<p><b>Parameters</b></p>
<p><i>map</i></p>
<p>Definition at line <b>4461</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t)&gt; &amp; zwp_input_method_context_v1_t::on_preedit_cursor ()</h3>
<p>pre-edit cursor</p>
<p><b>Parameters</b></p>
<p><i>index</i></p>
<p>Set the cursor position inside the composing text (as byte offset) relative to the start of the composing text.</p>

<p>When index is negative no cursor should be displayed.</p>

<p>This request should be sent before sending a preedit_string request.</p>
<p>Definition at line <b>4443</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, std::string, std::string)&gt; &amp; zwp_input_method_context_v1_t::on_preedit_string ()</h3>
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
<p>Definition at line <b>4431</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t, zwp_text_input_v1_preedit_style)&gt; &amp; zwp_input_method_context_v1_t::on_preedit_styling ()</h3>
<p>pre-edit styling</p>
<p><b>Parameters</b></p>
<p><i>index</i>
<br/>
<i>length</i>
<br/>
<i>style</i></p>
<p>Set the styling information on composing text. The style is applied for length in bytes from index relative to the beginning of the composing text (as byte offset). Multiple styles can be applied to a composing text.</p>

<p>This request should be sent before sending a preedit_string request.</p>
<p>Definition at line <b>4437</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t)&gt; &amp; zwp_input_method_context_v1_t::on_text_direction ()</h3>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the latest known text input state
<br/>
<i>direction</i></p>
<p>Definition at line <b>4497</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>void zwp_input_method_context_v1_t::preferred_language (std::string const &amp; language, bool post = true)</h3>
<p><b>Parameters</b></p>
<p><i>language</i></p>
<p>Definition at line <b>4528</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void zwp_input_method_context_v1_t::surrounding_text (std::string const &amp; text, uint32_t cursor, uint32_t anchor, bool post = true)</h3>
<p>surrounding text event</p>
<p><b>Parameters</b></p>
<p><i>text</i>
<br/>
<i>cursor</i>
<br/>
<i>anchor</i></p>
<p>The plain surrounding text around the input position. Cursor is the position in bytes within the surrounding text relative to the beginning of the text. Anchor is the position in bytes of the selection anchor within the surrounding text relative to the beginning of the text. If there is no selected text then anchor is the same as cursor.</p>
<p>Definition at line <b>4503</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_input_method_context_v1_t::commit_state_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>commit_state</b> function.</p>
<p>Definition at line <b>1022</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_input_method_context_v1_t::content_type_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>content_type</b> function.</p>
<p>Definition at line <b>1001</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_input_method_context_v1_t::invoke_action_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>invoke_action</b> function.</p>
<p>Definition at line <b>1012</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_input_method_context_v1_t::preferred_language_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>preferred_language</b> function.</p>
<p>Definition at line <b>1032</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_input_method_context_v1_t::reset_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>reset</b> function.</p>
<p>Definition at line <b>990</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_input_method_context_v1_t::surrounding_text_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>surrounding_text</b> function.</p>
<p>Definition at line <b>981</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
