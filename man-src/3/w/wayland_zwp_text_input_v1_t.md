---
title: "wayland_zwp_text_input_v1_t(3)"
name: "wayland_zwp_text_input_v1_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_zwp_text_input_v1_t/"
description: "wayland::zwp_text_input_v1_t – text input"
---

<p>wayland::zwp_text_input_v1_t – text input</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void activate (seat_t const &amp;seat, surface_t const &amp;surface) request activation void deactivate (seat_t const &amp;seat) request deactivation void show_input_panel () show input panels void hide_input_panel () hide input panels void reset () reset void set_surrounding_text (std::string const &amp;text, uint32_t cursor, uint32_t anchor) sets the surrounding text void set_content_type (zwp_text_input_v1_content_hint const &amp;hint, zwp_text_input_v1_content_purpose const &amp;purpose) set content purpose and hint void set_cursor_rectangle (int32_t x, int32_t y, int32_t width, int32_t height) void set_preferred_language (std::string const &amp;language) sets preferred language void commit_state (uint32_t serial) void invoke_action (uint32_t button, uint32_t index) std::function&lt; void(surface_t)&gt; &amp; on_enter () enter event std::function&lt; void()&gt; &amp; on_leave () leave event std::function&lt; void(array_t)&gt; &amp; on_modifiers_map () modifiers map std::function&lt; void(uint32_t)&gt; &amp; on_input_panel_state () state of the input panel std::function&lt; void(uint32_t, std::string, std::string)&gt; &amp; on_preedit_string () pre-edit std::function&lt; void(uint32_t, uint32_t, zwp_text_input_v1_preedit_style)&gt; &amp; on_preedit_styling () pre-edit styling std::function&lt; void(int32_t)&gt; &amp; on_preedit_cursor () pre-edit cursor std::function&lt; void(uint32_t, std::string)&gt; &amp; on_commit_string () commit std::function&lt; void(int32_t, int32_t)&gt; &amp; on_cursor_position () set cursor to new position std::function&lt; void(int32_t, uint32_t)&gt; &amp; on_delete_surrounding_text () delete surrounding text std::function&lt; void(uint32_t, uint32_t, uint32_t, keyboard_key_state, uint32_t)&gt; &amp; on_keysym () keysym std::function&lt; void(uint32_t, std::string)&gt; &amp; on_language () language std::function&lt; void(uint32_t, zwp_text_input_v1_text_direction)&gt; &amp; on_text_direction () text direction uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t activate_since_version = 1 Minimum protocol version required for the activate function. static constexpr std::uint32_t deactivate_since_version = 1 Minimum protocol version required for the deactivate function. static constexpr std::uint32_t show_input_panel_since_version = 1 Minimum protocol version required for the show_input_panel function. static constexpr std::uint32_t hide_input_panel_since_version = 1 Minimum protocol version required for the hide_input_panel function. static constexpr std::uint32_t reset_since_version = 1 Minimum protocol version required for the reset function. static constexpr std::uint32_t set_surrounding_text_since_version = 1 Minimum protocol version required for the set_surrounding_text function. static constexpr std::uint32_t set_content_type_since_version = 1 Minimum protocol version required for the set_content_type function. static constexpr std::uint32_t set_cursor_rectangle_since_version = 1 Minimum protocol version required for the set_cursor_rectangle function. static constexpr std::uint32_t set_preferred_language_since_version = 1 Minimum protocol version required for the set_preferred_language function. static constexpr std::uint32_t commit_state_since_version = 1 Minimum protocol version required for the commit_state function. static constexpr std::uint32_t invoke_action_since_version = 1 Minimum protocol version required for the invoke_action function.</p><h2>Detailed Description</h2>
<p>text input</p>
<p>An object used for text input. Adds support for text input and input methods to applications. A text_input object is created from a wl_text_input_manager and corresponds typically to a text entry in an application.</p>

<p>Requests are used to activate/deactivate the text_input object and set state information like surrounding and selected text or the content type. The information about entered text is sent to the text_input object via the pre-edit and commit events. Using this interface removes the need for applications to directly process hardware key events and compose text out of them.</p>

<p>Text is generally UTF-8 encoded, indices and lengths are in bytes.</p>

<p>Serials are used to synchronize the state between the text input and an input method. New serials are sent by the text input in the commit_state request and are used by the input method to indicate the known text input state in events like preedit_string, commit_string, and keysym. The text input can then ignore events from the input method which are based on an outdated state (for example after a reset).</p>

<p>Warning! The protocol described in this file is experimental and backward incompatible changes may be made. Backward compatible changes may be added together with the corresponding interface version bump. Backward incompatible changes are done by bumping the version number in the protocol and interface names and resetting the interface version. Once the protocol is to be declared stable, the 'z' prefix and the version number in the protocol and interface names are removed and the interface version number is reset.</p>
<p>Definition at line <b>5625</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>Definition at line <b>117</b> of file <b>wayland-client.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zwp_text_input_v1_t::activate (<b>seat_t</b> const &amp; seat, <b>surface_t</b> const &amp; surface)</h3>
<p>request activation</p>
<p><b>Parameters</b></p>
<p><i>seat</i>
<br/>
<i>surface</i></p>
<p>Requests the text_input object to be activated (typically when the text entry gets focus).</p>

<p>The seat argument is a wl_seat which maintains the focus for this activation. The surface argument is a wl_surface assigned to the text_input object and tracked for focus lost. The enter event is emitted on successful activation.</p>
<p>Definition at line <b>8136</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>wl_proxy * wayland::proxy_t::c_ptr () const [inherited]</h3>
<p>Get a pointer to the underlying C struct.</p>
<p><b>Returns</b></p>
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>void zwp_text_input_v1_t::commit_state (uint32_t serial)</h3>
<p><b>Parameters</b></p>
<p><i>serial</i> used to identify the known state</p>
<p>Definition at line <b>8190</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v1_t::deactivate (<b>seat_t</b> const &amp; seat)</h3>
<p>request deactivation</p>
<p><b>Parameters</b></p>
<p><i>seat</i></p>
<p>Requests the text_input object to be deactivated (typically when the text entry lost focus). The seat argument is a wl_seat which was used for activation.</p>
<p>Definition at line <b>8142</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>void zwp_text_input_v1_t::hide_input_panel ()</h3>
<p>hide input panels Requests input panels (virtual keyboard) to hide.</p>
<p>Definition at line <b>8154</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v1_t::invoke_action (uint32_t button, uint32_t index)</h3>
<p><b>Parameters</b></p>
<p><i>button</i>
<br/>
<i>index</i></p>
<p>Definition at line <b>8196</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, std::string)&gt; &amp; zwp_text_input_v1_t::on_commit_string ()</h3>
<p>commit</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the latest known text input state
<br/>
<i>text</i></p>
<p>Notify when text should be inserted into the editor widget. The text to commit could be either just a single character after a key press or the result of some composing (pre-edit). It could also be an empty text when some text should be removed (see delete_surrounding_text) or when the input cursor should be moved (see cursor_position).</p>

<p>Any previously set composing text should be removed.</p>
<p>Definition at line <b>8237</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t)&gt; &amp; zwp_text_input_v1_t::on_cursor_position ()</h3>
<p>set cursor to new position</p>
<p><b>Parameters</b></p>
<p><i>index</i>
<br/>
<i>anchor</i></p>
<p>Notify when the cursor or anchor position should be modified.</p>

<p>This event should be handled as part of a following commit_string event.</p>
<p>Definition at line <b>8242</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t, uint32_t)&gt; &amp; zwp_text_input_v1_t::on_delete_surrounding_text ()</h3>
<p>delete surrounding text</p>
<p><b>Parameters</b></p>
<p><i>index</i>
<br/>
<i>length</i></p>
<p>Notify when the text around the current cursor position should be deleted.</p>

<p>Index is relative to the current cursor (in bytes). Length is the length of deleted text (in bytes).</p>

<p>This event should be handled as part of a following commit_string event.</p>
<p>Definition at line <b>8247</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>surface_t</b>)&gt; &amp; zwp_text_input_v1_t::on_enter ()</h3>
<p>enter event</p>
<p><b>Parameters</b></p>
<p><i>surface</i></p>
<p>Notify the text_input object when it received focus. Typically in response to an activate request.</p>
<p>Definition at line <b>8202</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; zwp_text_input_v1_t::on_input_panel_state ()</h3>
<p>state of the input panel</p>
<p><b>Parameters</b></p>
<p><i>state</i></p>
<p>Notify when the visibility state of the input panel changed.</p>
<p>Definition at line <b>8217</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t, uint32_t, keyboard_key_state, uint32_t)&gt; &amp; zwp_text_input_v1_t::on_keysym ()</h3>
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
<p>Definition at line <b>8252</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, std::string)&gt; &amp; zwp_text_input_v1_t::on_language ()</h3>
<p>language</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the latest known text input state
<br/>
<i>language</i></p>
<p>Sets the language of the input text. The &quot;language&quot; argument is an RFC-3066 format language tag.</p>
<p>Definition at line <b>8257</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_text_input_v1_t::on_leave ()</h3>
<p>leave event Notify the text_input object when it lost focus. Either in response to a deactivate request or when the assigned surface lost focus or was destroyed.</p>
<p>Definition at line <b>8207</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(array_t)&gt; &amp; zwp_text_input_v1_t::on_modifiers_map ()</h3>
<p>modifiers map</p>
<p><b>Parameters</b></p>
<p><i>map</i></p>
<p>Transfer an array of 0-terminated modifier names. The position in the array is the index of the modifier as used in the modifiers bitmask in the keysym event.</p>
<p>Definition at line <b>8212</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t)&gt; &amp; zwp_text_input_v1_t::on_preedit_cursor ()</h3>
<p>pre-edit cursor</p>
<p><b>Parameters</b></p>
<p><i>index</i></p>
<p>Sets the cursor position inside the composing text (as byte offset) relative to the start of the composing text. When index is a negative number no cursor is shown.</p>

<p>This event is handled as part of a following preedit_string event.</p>
<p>Definition at line <b>8232</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, std::string, std::string)&gt; &amp; zwp_text_input_v1_t::on_preedit_string ()</h3>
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
<p>Definition at line <b>8222</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t, zwp_text_input_v1_preedit_style)&gt; &amp; zwp_text_input_v1_t::on_preedit_styling ()</h3>
<p>pre-edit styling</p>
<p><b>Parameters</b></p>
<p><i>index</i>
<br/>
<i>length</i>
<br/>
<i>style</i></p>
<p>Sets styling information on composing text. The style is applied for length bytes from index relative to the beginning of the composing text (as byte offset). Multiple styles can be applied to a composing text by sending multiple preedit_styling events.</p>

<p>This event is handled as part of a following preedit_string event.</p>
<p>Definition at line <b>8227</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, zwp_text_input_v1_text_direction)&gt; &amp; zwp_text_input_v1_t::on_text_direction ()</h3>
<p>text direction</p>
<p><b>Parameters</b></p>
<p><i>serial</i> serial of the latest known text input state
<br/>
<i>direction</i></p>
<p>Sets the text direction of input text.</p>

<p>It is mainly needed for showing an input cursor on the correct side of the editor when there is no input done yet and making sure neutral direction text is laid out properly.</p>
<p>Definition at line <b>8262</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void zwp_text_input_v1_t::reset ()</h3>
<p>reset Should be called by an editor widget when the input state should be reset, for example after the text was changed outside of the normal input method flow.</p>
<p>Definition at line <b>8160</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v1_t::set_content_type (<b>zwp_text_input_v1_content_hint</b> const &amp; hint, zwp_text_input_v1_content_purpose const &amp; purpose)</h3>
<p>set content purpose and hint</p>
<p><b>Parameters</b></p>
<p><i>hint</i>
<br/>
<i>purpose</i></p>
<p>Sets the content purpose and content hint. While the purpose is the basic purpose of an input field, the hint flags allow to modify some of the behavior.</p>

<p>When no content type is explicitly set, a normal content purpose with default hints (auto completion, auto correction, auto capitalization) should be assumed.</p>
<p>Definition at line <b>8172</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v1_t::set_cursor_rectangle (int32_t x, int32_t y, int32_t width, int32_t height)</h3>
<p><b>Parameters</b></p>
<p><i>x</i>
<br/>
<i>y</i>
<br/>
<i>width</i>
<br/>
<i>height</i></p>
<p>Definition at line <b>8178</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v1_t::set_preferred_language (std::string const &amp; language)</h3>
<p>sets preferred language</p>
<p><b>Parameters</b></p>
<p><i>language</i></p>
<p>Sets a specific language. This allows for example a virtual keyboard to show a language specific layout. The &quot;language&quot; argument is an RFC-3066 format language tag.</p>

<p>It could be used for example in a word processor to indicate the language of the currently edited document or in an instant message application which tracks languages of contacts.</p>
<p>Definition at line <b>8184</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h3>void zwp_text_input_v1_t::set_surrounding_text (std::string const &amp; text, uint32_t cursor, uint32_t anchor)</h3>
<p>sets the surrounding text</p>
<p><b>Parameters</b></p>
<p><i>text</i>
<br/>
<i>cursor</i>
<br/>
<i>anchor</i></p>
<p>Sets the plain surrounding text around the input position. Text is UTF-8 encoded. Cursor is the byte offset within the surrounding text. Anchor is the byte offset of the selection anchor within the surrounding text. If there is no selected text anchor, then it is the same as cursor.</p>
<p>Definition at line <b>8166</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v1_t::show_input_panel ()</h3>
<p>show input panels Requests input panels (virtual keyboard) to show.</p>
<p>Definition at line <b>8148</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::zwp_text_input_v1_t::activate_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>activate</b> function.</p>
<p>Definition at line <b>5677</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_text_input_v1_t::commit_state_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>commit_state</b> function.</p>
<p>Definition at line <b>5804</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_text_input_v1_t::deactivate_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>deactivate</b> function.</p>
<p>Definition at line <b>5691</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_text_input_v1_t::hide_input_panel_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>hide_input_panel</b> function.</p>
<p>Definition at line <b>5713</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_text_input_v1_t::invoke_action_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>invoke_action</b> function.</p>
<p>Definition at line <b>5815</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_text_input_v1_t::reset_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>reset</b> function.</p>
<p>Definition at line <b>5726</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_text_input_v1_t::set_content_type_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_content_type</b> function.</p>
<p>Definition at line <b>5763</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_text_input_v1_t::set_cursor_rectangle_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_cursor_rectangle</b> function.</p>
<p>Definition at line <b>5776</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_text_input_v1_t::set_preferred_language_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_preferred_language</b> function.</p>
<p>Definition at line <b>5794</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_text_input_v1_t::set_surrounding_text_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_surrounding_text</b> function.</p>
<p>Definition at line <b>5744</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_text_input_v1_t::show_input_panel_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>show_input_panel</b> function.</p>
<p>Definition at line <b>5702</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
