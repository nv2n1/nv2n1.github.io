---
title: "wayland_server_zwp_text_input_v1_t(3)"
name: "wayland_server_zwp_text_input_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_text_input_v1_t/"
description: "wayland::server::zwp_text_input_v1_t – text input"
---

<p>wayland::server::zwp_text_input_v1_t – text input</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void(seat_t, surface_t)&gt; &amp; on_activate ()
request activation std::function&lt; void(seat_t)&gt; &amp; on_deactivate ()
request deactivation std::function&lt; void()&gt; &amp; on_show_input_panel ()
show input panels std::function&lt; void()&gt; &amp; on_hide_input_panel ()
hide input panels std::function&lt; void()&gt; &amp; on_reset ()
reset std::function&lt; void(std::string, uint32_t, uint32_t)&gt; &amp; on_set_surrounding_text ()
sets the surrounding text std::function&lt; void(zwp_text_input_v1_content_hint, zwp_text_input_v1_content_purpose)&gt; &amp; on_set_content_type ()
set content purpose and hint std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; on_set_cursor_rectangle ()
std::function&lt; void(std::string)&gt; &amp; on_set_preferred_language ()
sets preferred language std::function&lt; void(uint32_t)&gt; &amp; on_commit_state ()
std::function&lt; void(uint32_t, uint32_t)&gt; &amp; on_invoke_action ()
void enter (surface_t const &amp;surface, bool post=true)
enter event void leave (bool post=true)
leave event void modifiers_map (array_t const &amp;map, bool post=true)
modifiers map void input_panel_state (uint32_t state, bool post=true)
state of the input panel void preedit_string (uint32_t serial, std::string const &amp;text, std::string const &amp;commit, bool post=true)
pre-edit void preedit_styling (uint32_t index, uint32_t length, zwp_text_input_v1_preedit_style const &amp;style, bool post=true)
pre-edit styling void preedit_cursor (int32_t index, bool post=true)
pre-edit cursor void commit_string (uint32_t serial, std::string const &amp;text, bool post=true)
commit void cursor_position (int32_t index, int32_t anchor, bool post=true)
set cursor to new position void delete_surrounding_text (int32_t index, uint32_t length, bool post=true)
delete surrounding text void keysym (uint32_t serial, uint32_t time, uint32_t sym, keyboard_key_state const &amp;state, uint32_t modifiers, bool post=true)
keysym void language (uint32_t serial, std::string const &amp;language, bool post=true)
language void text_direction (uint32_t serial, zwp_text_input_v1_text_direction const &amp;direction, bool post=true)
text direction bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t enter_since_version = 1 Minimum protocol version required for the enter function. static constexpr std::uint32_t leave_since_version = 1 Minimum protocol version required for the leave function. static constexpr std::uint32_t modifiers_map_since_version = 1 Minimum protocol version required for the modifiers_map function. static constexpr std::uint32_t input_panel_state_since_version = 1 Minimum protocol version required for the input_panel_state function. static constexpr std::uint32_t preedit_string_since_version = 1 Minimum protocol version required for the preedit_string function. static constexpr std::uint32_t preedit_styling_since_version = 1 Minimum protocol version required for the preedit_styling function. static constexpr std::uint32_t preedit_cursor_since_version = 1 Minimum protocol version required for the preedit_cursor function. static constexpr std::uint32_t commit_string_since_version = 1 Minimum protocol version required for the commit_string function. static constexpr std::uint32_t cursor_position_since_version = 1 Minimum protocol version required for the cursor_position function. static constexpr std::uint32_t delete_surrounding_text_since_version = 1 Minimum protocol version required for the delete_surrounding_text function. static constexpr std::uint32_t keysym_since_version = 1 Minimum protocol version required for the keysym function. static constexpr std::uint32_t language_since_version = 1 Minimum protocol version required for the language function. static constexpr std::uint32_t text_direction_since_version = 1 Minimum protocol version required for the text_direction function.</p><h2>Detailed Description</h2>
<p>text input</p>
<p>An object used for text input. Adds support for text input and input methods to applications. A text_input object is created from a wl_text_input_manager and corresponds typically to a text entry in an application.</p>

<p>Requests are used to activate/deactivate the text_input object and set state information like surrounding and selected text or the content type. The information about entered text is sent to the text_input object via the pre-edit and commit events. Using this interface removes the need for applications to directly process hardware key events and compose text out of them.</p>

<p>Text is generally UTF-8 encoded, indices and lengths are in bytes.</p>

<p>Serials are used to synchronize the state between the text input and an input method. New serials are sent by the text input in the commit_state request and are used by the input method to indicate the known text input state in events like preedit_string, commit_string, and keysym. The text input can then ignore events from the input method which are based on an outdated state (for example after a reset).</p>

<p>Warning! The protocol described in this file is experimental and backward incompatible changes may be made. Backward compatible changes may be added together with the corresponding interface version bump. Backward incompatible changes are done by bumping the version number in the protocol and interface names and resetting the interface version. Once the protocol is to be declared stable, the 'z' prefix and the version number in the protocol and interface names are removed and the interface version number is reset.</p>
<p>Definition at line <b>6433</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zwp_text_input_v1_t::commit_string (uint32_t serial, std::string const &amp; text, bool post = true)</h3>
<p>commit</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the latest known text input state
<br/>
<i>text</i></p>
<p>Notify when text should be inserted into the editor widget. The text to commit could be either just a single character after a key press or the result of some composing (pre-edit). It could also be an empty text when some text should be removed (see delete_surrounding_text) or when the input cursor should be moved (see cursor_position).</p>

<p>Any previously set composing text should be removed.</p>
<p>Definition at line <b>7088</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v1_t::cursor_position (int32_t index, int32_t anchor, bool post = true)</h3>
<p>set cursor to new position</p>
<p><b>Parameters</b></p>
<p><i>index</i>
<br/>
<i>anchor</i></p>
<p>Notify when the cursor or anchor position should be modified.</p>

<p>This event should be handled as part of a following commit_string event.</p>
<p>Definition at line <b>7093</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v1_t::delete_surrounding_text (int32_t index, uint32_t length, bool post = true)</h3>
<p>delete surrounding text</p>
<p><b>Parameters</b></p>
<p><i>index</i>
<br/>
<i>length</i></p>
<p>Notify when the text around the current cursor position should be deleted.</p>

<p>Index is relative to the current cursor (in bytes). Length is the length of deleted text (in bytes).</p>

<p>This event should be handled as part of a following commit_string event.</p>
<p>Definition at line <b>7098</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v1_t::enter (<b>surface_t</b> const &amp; surface, bool post = true)</h3>
<p>enter event</p>
<p><b>Parameters</b></p>
<p><i>surface</i></p>
<p>Notify the text_input object when it received focus. Typically in response to an activate request.</p>
<p>Definition at line <b>7053</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void zwp_text_input_v1_t::input_panel_state (uint32_t state, bool post = true)</h3>
<p>state of the input panel</p>
<p><b>Parameters</b></p>
<p><i>state</i></p>
<p>Notify when the visibility state of the input panel changed.</p>
<p>Definition at line <b>7068</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v1_t::keysym (uint32_t serial, uint32_t time, uint32_t sym, keyboard_key_state const &amp; state, uint32_t modifiers, bool post = true)</h3>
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
<p>Notify when a key event was sent. Key events should not be used for normal text input operations, which should be done with commit_string, delete_surrounding_text, etc. The key event follows the wl_keyboard key event convention. Sym is an XKB keysym, state a wl_keyboard key_state. Modifiers are a mask for effective modifiers (where the modifier indices are set by the modifiers_map event)</p>
<p>Definition at line <b>7103</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v1_t::language (uint32_t serial, std::string const &amp; language, bool post = true)</h3>
<p>language</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the latest known text input state
<br/>
<i>language</i></p>
<p>Sets the language of the input text. The &quot;language&quot; argument is an RFC-3066 format language tag.</p>
<p>Definition at line <b>7108</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v1_t::leave (bool post = true)</h3>
<p>leave event Notify the text_input object when it lost focus. Either in response to a deactivate request or when the assigned surface lost focus or was destroyed.</p>
<p>Definition at line <b>7058</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v1_t::modifiers_map (array_t const &amp; map, bool post = true)</h3>
<p>modifiers map</p>
<p><b>Parameters</b></p>
<p><i>map</i></p>
<p>Transfer an array of 0-terminated modifier names. The position in the array is the index of the modifier as used in the modifiers bitmask in the keysym event.</p>
<p>Definition at line <b>7063</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>seat_t</b>, <b>surface_t</b>)&gt; &amp; zwp_text_input_v1_t::on_activate ()</h3>
<p>request activation</p>
<p><b>Parameters</b></p>
<p><i>seat</i>
<br/>
<i>surface</i></p>
<p>Requests the text_input object to be activated (typically when the text entry gets focus).</p>

<p>The seat argument is a wl_seat which maintains the focus for this activation. The surface argument is a wl_surface assigned to the text_input object and tracked for focus lost. The enter event is emitted on successful activation.</p>
<p>Definition at line <b>6987</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; zwp_text_input_v1_t::on_commit_state ()</h3>
<p><b>Parameters</b></p>
<p><i>serial</i> used to identify the known state</p>
<p>Definition at line <b>7041</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>seat_t</b>)&gt; &amp; zwp_text_input_v1_t::on_deactivate ()</h3>
<p>request deactivation</p>
<p><b>Parameters</b></p>
<p><i>seat</i></p>
<p>Requests the text_input object to be deactivated (typically when the text entry lost focus). The seat argument is a wl_seat which was used for activation.</p>
<p>Definition at line <b>6993</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_text_input_v1_t::on_hide_input_panel ()</h3>
<p>hide input panels Requests input panels (virtual keyboard) to hide.</p>
<p>Definition at line <b>7005</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t)&gt; &amp; zwp_text_input_v1_t::on_invoke_action ()</h3>
<p><b>Parameters</b></p>
<p><i>button</i>
<br/>
<i>index</i></p>
<p>Definition at line <b>7047</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_text_input_v1_t::on_reset ()</h3>
<p>reset Should be called by an editor widget when the input state should be reset, for example after the text was changed outside of the normal input method flow.</p>
<p>Definition at line <b>7011</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_text_input_v1_content_hint</b>, zwp_text_input_v1_content_purpose)&gt; &amp; zwp_text_input_v1_t::on_set_content_type ()</h3>
<p>set content purpose and hint</p>
<p><b>Parameters</b></p>
<p><i>hint</i>
<br/>
<i>purpose</i></p>
<p>Sets the content purpose and content hint. While the purpose is the basic purpose of an input field, the hint flags allow to modify some of the behavior.</p>

<p>When no content type is explicitly set, a normal content purpose with default hints (auto completion, auto correction, auto capitalization) should be assumed.</p>
<p>Definition at line <b>7023</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; zwp_text_input_v1_t::on_set_cursor_rectangle ()</h3>
<p><b>Parameters</b></p>
<p><i>x</i>
<br/>
<i>y</i>
<br/>
<i>width</i>
<br/>
<i>height</i></p>
<p>Definition at line <b>7029</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(std::string)&gt; &amp; zwp_text_input_v1_t::on_set_preferred_language ()</h3>
<p>sets preferred language</p>
<p><b>Parameters</b></p>
<p><i>language</i></p>
<p>Sets a specific language. This allows for example a virtual keyboard to show a language specific layout. The &quot;language&quot; argument is an RFC-3066 format language tag.</p>

<p>It could be used for example in a word processor to indicate the language of the currently edited document or in an instant message application which tracks languages of contacts.</p>
<p>Definition at line <b>7035</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(std::string, uint32_t, uint32_t)&gt; &amp; zwp_text_input_v1_t::on_set_surrounding_text ()</h3>
<p>sets the surrounding text</p>
<p><b>Parameters</b></p>
<p><i>text</i>
<br/>
<i>cursor</i>
<br/>
<i>anchor</i></p>
<p>Sets the plain surrounding text around the input position. Text is UTF-8 encoded. Cursor is the byte offset within the surrounding text. Anchor is the byte offset of the selection anchor within the surrounding text. If there is no selected text anchor, then it is the same as cursor.</p>
<p>Definition at line <b>7017</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_text_input_v1_t::on_show_input_panel ()</h3>
<p>show input panels Requests input panels (virtual keyboard) to show.</p>
<p>Definition at line <b>6999</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>void zwp_text_input_v1_t::preedit_cursor (int32_t index, bool post = true)</h3>
<p>pre-edit cursor</p>
<p><b>Parameters</b></p>
<p><i>index</i></p>
<p>Sets the cursor position inside the composing text (as byte offset) relative to the start of the composing text. When index is a negative number no cursor is shown.</p>

<p>This event is handled as part of a following preedit_string event.</p>
<p>Definition at line <b>7083</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v1_t::preedit_string (uint32_t serial, std::string const &amp; text, std::string const &amp; commit, bool post = true)</h3>
<p>pre-edit</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the latest known text input state
<br/>
<i>text</i>
<br/>
<i>commit</i></p>
<p>Notify when a new composing text (pre-edit) should be set around the current cursor position. Any previously set composing text should be removed.</p>

<p>The commit text can be used to replace the preedit text on reset (for example on unfocus).</p>

<p>The text input should also handle all preedit_style and preedit_cursor events occurring directly before preedit_string.</p>
<p>Definition at line <b>7073</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v1_t::preedit_styling (uint32_t index, uint32_t length, zwp_text_input_v1_preedit_style const &amp; style, bool post = true)</h3>
<p>pre-edit styling</p>
<p><b>Parameters</b></p>
<p><i>index</i>
<br/>
<i>length</i>
<br/>
<i>style</i></p>
<p>Sets styling information on composing text. The style is applied for length bytes from index relative to the beginning of the composing text (as byte offset). Multiple styles can be applied to a composing text by sending multiple preedit_styling events.</p>

<p>This event is handled as part of a following preedit_string event.</p>
<p>Definition at line <b>7078</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void zwp_text_input_v1_t::text_direction (uint32_t serial, zwp_text_input_v1_text_direction const &amp; direction, bool post = true)</h3>
<p>text direction</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the latest known text input state
<br/>
<i>direction</i></p>
<p>Sets the text direction of input text.</p>

<p>It is mainly needed for showing an input cursor on the correct side of the editor when there is no input done yet and making sure neutral direction text is laid out properly.</p>
<p>Definition at line <b>7113</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_text_input_v1_t::commit_string_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>commit_string</b> function.</p>
<p>Definition at line <b>6709</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_text_input_v1_t::cursor_position_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>cursor_position</b> function.</p>
<p>Definition at line <b>6725</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_text_input_v1_t::delete_surrounding_text_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>delete_surrounding_text</b> function.</p>
<p>Definition at line <b>6745</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_text_input_v1_t::enter_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>enter</b> function.</p>
<p>Definition at line <b>6593</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_text_input_v1_t::input_panel_state_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>input_panel_state</b> function.</p>
<p>Definition at line <b>6632</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_text_input_v1_t::keysym_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>keysym</b> function.</p>
<p>Definition at line <b>6766</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_text_input_v1_t::language_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>language</b> function.</p>
<p>Definition at line <b>6780</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_text_input_v1_t::leave_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>leave</b> function.</p>
<p>Definition at line <b>6606</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_text_input_v1_t::modifiers_map_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>modifiers_map</b> function.</p>
<p>Definition at line <b>6620</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_text_input_v1_t::preedit_cursor_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>preedit_cursor</b> function.</p>
<p>Definition at line <b>6690</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_text_input_v1_t::preedit_string_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>preedit_string</b> function.</p>
<p>Definition at line <b>6654</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_text_input_v1_t::preedit_styling_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>preedit_styling</b> function.</p>
<p>Definition at line <b>6674</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_text_input_v1_t::text_direction_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>text_direction</b> function.</p>
<p>Definition at line <b>6797</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
