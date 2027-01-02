---
title: "wayland_zwp_text_input_v3_t(3)"
name: "wayland_zwp_text_input_v3_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_zwp_text_input_v3_t/"
description: "wayland::zwp_text_input_v3_t – text input"
---

<p>wayland::zwp_text_input_v3_t – text input</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void enable () Request text input to be enabled. void disable () Disable text input on a surface. void set_surrounding_text (std::string const &amp;text, int32_t cursor, int32_t anchor) sets the surrounding text void set_text_change_cause (zwp_text_input_v3_change_cause const &amp;cause) indicates the cause of surrounding text change void set_content_type (zwp_text_input_v3_content_hint const &amp;hint, zwp_text_input_v3_content_purpose const &amp;purpose) set content purpose and hint void set_cursor_rectangle (int32_t x, int32_t y, int32_t width, int32_t height) set cursor position void commit () commit state std::function&lt; void(surface_t)&gt; &amp; on_enter () enter event std::function&lt; void(surface_t)&gt; &amp; on_leave () leave event std::function&lt; void(std::string, int32_t, int32_t)&gt; &amp; on_preedit_string () pre-edit std::function&lt; void(std::string)&gt; &amp; on_commit_string () text commit std::function&lt; void(uint32_t, uint32_t)&gt; &amp; on_delete_surrounding_text () delete surrounding text std::function&lt; void(uint32_t)&gt; &amp; on_done () apply changes uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t enable_since_version = 1 Minimum protocol version required for the enable function. static constexpr std::uint32_t disable_since_version = 1 Minimum protocol version required for the disable function. static constexpr std::uint32_t set_surrounding_text_since_version = 1 Minimum protocol version required for the set_surrounding_text function. static constexpr std::uint32_t set_text_change_cause_since_version = 1 Minimum protocol version required for the set_text_change_cause function. static constexpr std::uint32_t set_content_type_since_version = 1 Minimum protocol version required for the set_content_type function. static constexpr std::uint32_t set_cursor_rectangle_since_version = 1 Minimum protocol version required for the set_cursor_rectangle function. static constexpr std::uint32_t commit_since_version = 1 Minimum protocol version required for the commit function.</p><h2>Detailed Description</h2>
<p>text input</p>
<p>The zwp_text_input_v3 interface represents text input and input methods associated with a seat. It provides enter/leave events to follow the text input focus for a seat.</p>

<p>Requests are used to enable/disable the text-input object and set state information like surrounding and selected text or the content type. The information about the entered text is sent to the text-input object via the preedit_string and commit_string events.</p>

<p>Text is valid UTF-8 encoded, indices and lengths are in bytes. Indices must not point to middle bytes inside a code point: they must either point to the first byte of a code point or to the end of the buffer. Lengths must be measured between two valid indices.</p>

<p>Focus moving throughout surfaces will result in the emission of zwp_text_input_v3.enter and zwp_text_input_v3.leave events. The focused surface must commit zwp_text_input_v3.enable and zwp_text_input_v3.disable requests as the keyboard focus moves across editable and non-editable elements of the UI. Those two requests are not expected to be paired with each other, the compositor must be able to handle consecutive series of the same request.</p>

<p>State is sent by the state requests (set_surrounding_text, set_content_type and set_cursor_rectangle) and a commit request. After an enter event or disable request all state information is invalidated and needs to be resent by the client.</p>
<p>Definition at line <b>6165</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>void zwp_text_input_v3_t::commit ()</h3>
<p>commit state Atomically applies state changes recently sent to the compositor.</p>

<p>The commit request establishes and updates the state of the client, and must be issued after any changes to apply them.</p>

<p>Text input state (enabled status, content purpose, content hint, surrounding text and change cause, cursor rectangle) is conceptually double-buffered within the context of a text input, i.e. between a committed enable request and the following committed enable or disable request.</p>

<p>Protocol requests modify the pending state, as opposed to the current state in use by the input method. A commit request atomically applies all pending state, replacing the current state. After commit, the new pending state is as documented for each related request.</p>

<p>Requests are applied in the order of arrival.</p>

<p>Neither current nor pending state are modified unless noted otherwise.</p>

<p>The compositor must count the number of commit requests coming from each zwp_text_input_v3 object and use the count as the serial in done events.</p>
<p>Definition at line <b>8480</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v3_t::disable ()</h3>
<p>Disable text input on a surface. Explicitly disable text input on the current surface (typically when there is no focus on any text entry inside the surface).</p>

<p>State set with this request is double-buffered. It will get applied on the next zwp_text_input_v3.commit request.</p>
<p>Definition at line <b>8450</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v3_t::enable ()</h3>
<p>Request text input to be enabled. Requests text input on the surface previously obtained from the enter event.</p>

<p>This request must be issued every time the active text input changes to a new one, including within the current surface. Use zwp_text_input_v3.disable when there is no longer any input focus on the current surface.</p>

<p>Clients must not enable more than one text input on the single seat and should disable the current text input before enabling the new one. At most one instance of text input may be in enabled state per instance, Requests to enable the another text input when some text input is active must be ignored by compositor.</p>

<p>This request resets all state associated with previous enable, disable, set_surrounding_text, set_text_change_cause, set_content_type, and set_cursor_rectangle requests, as well as the state associated with preedit_string, commit_string, and delete_surrounding_text events.</p>

<p>The set_surrounding_text, set_content_type and set_cursor_rectangle requests must follow if the text input supports the necessary functionality.</p>

<p>State set with this request is double-buffered. It will get applied on the next zwp_text_input_v3.commit request, and stay valid until the next committed enable or disable request.</p>

<p>The changes must be applied by the compositor after issuing a zwp_text_input_v3.commit request.</p>
<p>Definition at line <b>8444</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>std::function&lt; void(std::string)&gt; &amp; zwp_text_input_v3_t::on_commit_string ()</h3>
<p>text commit</p>
<p><b>Parameters</b></p>
<p><i>text</i></p>
<p>Notify when text should be inserted into the editor widget. The text to commit could be either just a single character after a key press or the result of some composing (pre-edit).</p>

<p>Values set with this event are double-buffered. They must be applied and reset to initial on the next zwp_text_input_v3.done event.</p>

<p>The initial value of text is an empty string.</p>
<p>Definition at line <b>8501</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t, uint32_t)&gt; &amp; zwp_text_input_v3_t::on_delete_surrounding_text ()</h3>
<p>delete surrounding text</p>
<p><b>Parameters</b></p>
<p><i>before_length</i> length of text before current cursor position
<br/>
<i>after_length</i> length of text after current cursor position</p>
<p>Notify when the text around the current cursor position should be deleted.</p>

<p>Before_length and after_length are the number of bytes before and after the current cursor index (excluding the selection) to delete.</p>

<p>If a preedit text is present, in effect before_length is counted from the beginning of it, and after_length from its end (see done event sequence).</p>

<p>Values set with this event are double-buffered. They must be applied and reset to initial on the next zwp_text_input_v3.done event.</p>

<p>The initial values of both before_length and after_length are 0.</p>
<p>Definition at line <b>8506</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(uint32_t)&gt; &amp; zwp_text_input_v3_t::on_done ()</h3>
<p>apply changes</p>
<p><b>Parameters</b></p>
<p><i>serial</i></p>
<p>Instruct the application to apply changes to state requested by the preedit_string, commit_string and delete_surrounding_text events. The state relating to these events is double-buffered, and each one modifies the pending state. This event replaces the current state with the pending state.</p>

<p>The application must proceed by evaluating the changes in the following order:</p>

<dl> 
<dt>1.</dt> 
<dd>Replace existing preedit string with the cursor.</dd> 
<dt>2.</dt> 
<dd>Delete requested surrounding text.</dd> 
<dt>3.</dt> 
<dd>Insert commit string with the cursor at its end.</dd> 
<dt>4.</dt> 
<dd>Calculate surrounding text to send.</dd> 
<dt>5.</dt> 
<dd>Insert new preedit text in cursor position.</dd> 
<dt>6.</dt> 
<dd>Place cursor inside preedit text.</dd>
</dl>
<p>The serial number reflects the last state of the zwp_text_input_v3 object known to the compositor. The value of the serial argument must be equal to the number of commit requests already issued on that object. When the client receives a done event with a serial different than the number of past commit requests, it must proceed as normal, except it should not change the current state of the zwp_text_input_v3 object.</p>
<p>Definition at line <b>8511</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>surface_t</b>)&gt; &amp; zwp_text_input_v3_t::on_enter ()</h3>
<p>enter event</p>
<p><b>Parameters</b></p>
<p><i>surface</i></p>
<p>Notification that this seat's text-input focus is on a certain surface.</p>

<p>If client has created multiple text input objects, compositor must send this event to all of them.</p>

<p>When the seat has the keyboard capability the text-input focus follows the keyboard focus. This event sets the current surface for the text-input object.</p>
<p>Definition at line <b>8486</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>surface_t</b>)&gt; &amp; zwp_text_input_v3_t::on_leave ()</h3>
<p>leave event</p>
<p><b>Parameters</b></p>
<p><i>surface</i></p>
<p>Notification that this seat's text-input focus is no longer on a certain surface. The client should reset any preedit string previously set.</p>

<p>The leave notification clears the current surface. It is sent before the enter notification for the new focus. After leave event, compositor must ignore requests from any text input instances until next enter event.</p>

<p>When the seat has the keyboard capability the text-input focus follows the keyboard focus.</p>
<p>Definition at line <b>8491</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(std::string, int32_t, int32_t)&gt; &amp; zwp_text_input_v3_t::on_preedit_string ()</h3>
<p>pre-edit</p>
<p><b>Parameters</b></p>
<p><i>text</i>
<br/>
<i>cursor_begin</i>
<br/>
<i>cursor_end</i></p>
<p>Notify when a new composing text (pre-edit) should be set at the current cursor position. Any previously set composing text must be removed. Any previously existing selected text must be removed.</p>

<p>The argument text contains the pre-edit string buffer.</p>

<p>The parameters cursor_begin and cursor_end are counted in bytes relative to the beginning of the submitted text buffer. Cursor should be hidden when both are equal to -1.</p>

<p>They could be represented by the client as a line if both values are the same, or as a text highlight otherwise.</p>

<p>Values set with this event are double-buffered. They must be applied and reset to initial on the next zwp_text_input_v3.done event.</p>

<p>The initial value of text is an empty string, and cursor_begin, cursor_end and cursor_hidden are all 0.</p>
<p>Definition at line <b>8496</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void zwp_text_input_v3_t::set_content_type (<b>zwp_text_input_v3_content_hint</b> const &amp; hint, zwp_text_input_v3_content_purpose const &amp; purpose)</h3>
<p>set content purpose and hint</p>
<p><b>Parameters</b></p>
<p><i>hint</i>
<br/>
<i>purpose</i></p>
<p>Sets the content purpose and content hint. While the purpose is the basic purpose of an input field, the hint flags allow to modify some of the behavior.</p>

<p>Values set with this request are double-buffered. They will get applied on the next zwp_text_input_v3.commit request. Subsequent attempts to update them may have no effect. The values remain valid until the next committed enable or disable request.</p>

<p>The initial value for hint is none, and the initial value for purpose is normal.</p>
<p>Definition at line <b>8468</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v3_t::set_cursor_rectangle (int32_t x, int32_t y, int32_t width, int32_t height)</h3>
<p>set cursor position</p>
<p><b>Parameters</b></p>
<p><i>x</i>
<br/>
<i>y</i>
<br/>
<i>width</i>
<br/>
<i>height</i></p>
<p>Marks an area around the cursor as a x, y, width, height rectangle in surface local coordinates.</p>

<p>Allows the compositor to put a window with word suggestions near the cursor, without obstructing the text being input.</p>

<p>If the client is unaware of the position of edited text, it should not issue this request, to signify lack of support to the compositor.</p>

<p>Values set with this request are double-buffered. They will get applied on the next zwp_text_input_v3.commit request, and stay valid until the next committed enable or disable request.</p>

<p>The initial values describing a cursor rectangle are empty. That means the text input does not support describing the cursor area. If the empty values get applied, subsequent attempts to change them may have no effect.</p>
<p>Definition at line <b>8474</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h3>void zwp_text_input_v3_t::set_surrounding_text (std::string const &amp; text, int32_t cursor, int32_t anchor)</h3>
<p>sets the surrounding text</p>
<p><b>Parameters</b></p>
<p><i>text</i>
<br/>
<i>cursor</i>
<br/>
<i>anchor</i></p>
<p>Sets the surrounding plain text around the input, excluding the preedit text.</p>

<p>The client should notify the compositor of any changes in any of the values carried with this request, including changes caused by handling incoming text-input events as well as changes caused by other mechanisms like keyboard typing.</p>

<p>If the client is unaware of the text around the cursor, it should not issue this request, to signify lack of support to the compositor.</p>

<p>Text is UTF-8 encoded, and should include the cursor position, the complete selection and additional characters before and after them. There is a maximum length of wayland messages, so text can not be longer than 4000 bytes.</p>

<p>Cursor is the byte offset of the cursor within text buffer.</p>

<p>Anchor is the byte offset of the selection anchor within text buffer. If there is no selected text, anchor is the same as cursor.</p>

<p>If any preedit text is present, it is replaced with a cursor for the purpose of this event.</p>

<p>Values set with this request are double-buffered. They will get applied on the next zwp_text_input_v3.commit request, and stay valid until the next committed enable or disable request.</p>

<p>The initial state for affected fields is empty, meaning that the text input does not support sending surrounding text. If the empty values get applied, subsequent attempts to change them may have no effect.</p>
<p>Definition at line <b>8456</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v3_t::set_text_change_cause (zwp_text_input_v3_change_cause const &amp; cause)</h3>
<p>indicates the cause of surrounding text change</p>
<p><b>Parameters</b></p>
<p><i>cause</i></p>
<p>Tells the compositor why the text surrounding the cursor changed.</p>

<p>Whenever the client detects an external change in text, cursor, or anchor posision, it must issue this request to the compositor. This request is intended to give the input method a chance to update the preedit text in an appropriate way, e.g. by removing it when the user starts typing with a keyboard.</p>

<p>cause describes the source of the change.</p>

<p>The value set with this request is double-buffered. It must be applied and reset to initial at the next zwp_text_input_v3.commit request.</p>

<p>The initial value of cause is input_method.</p>
<p>Definition at line <b>8462</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::zwp_text_input_v3_t::commit_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>commit</b> function.</p>
<p>Definition at line <b>6401</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_text_input_v3_t::disable_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>disable</b> function.</p>
<p>Definition at line <b>6245</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_text_input_v3_t::enable_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>enable</b> function.</p>
<p>Definition at line <b>6230</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_text_input_v3_t::set_content_type_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_content_type</b> function.</p>
<p>Definition at line <b>6337</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_text_input_v3_t::set_cursor_rectangle_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_cursor_rectangle</b> function.</p>
<p>Definition at line <b>6368</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_text_input_v3_t::set_surrounding_text_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_surrounding_text</b> function.</p>
<p>Definition at line <b>6289</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zwp_text_input_v3_t::set_text_change_cause_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_text_change_cause</b> function.</p>
<p>Definition at line <b>6314</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
