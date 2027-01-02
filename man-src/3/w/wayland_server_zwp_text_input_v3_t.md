---
title: "wayland_server_zwp_text_input_v3_t(3)"
name: "wayland_server_zwp_text_input_v3_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_text_input_v3_t/"
description: "wayland::server::zwp_text_input_v3_t – text input"
---

<p>wayland::server::zwp_text_input_v3_t – text input</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
Destroy the wp_text_input. std::function&lt; void()&gt; &amp; on_enable ()
Request text input to be enabled. std::function&lt; void()&gt; &amp; on_disable ()
Disable text input on a surface. std::function&lt; void(std::string, int32_t, int32_t)&gt; &amp; on_set_surrounding_text ()
sets the surrounding text std::function&lt; void(zwp_text_input_v3_change_cause)&gt; &amp; on_set_text_change_cause ()
indicates the cause of surrounding text change std::function&lt; void(zwp_text_input_v3_content_hint, zwp_text_input_v3_content_purpose)&gt; &amp; on_set_content_type ()
set content purpose and hint std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; on_set_cursor_rectangle ()
set cursor position std::function&lt; void()&gt; &amp; on_commit ()
commit state void enter (surface_t const &amp;surface, bool post=true)
enter event void leave (surface_t const &amp;surface, bool post=true)
leave event void preedit_string (std::string const &amp;text, int32_t cursor_begin, int32_t cursor_end, bool post=true)
pre-edit void commit_string (std::string const &amp;text, bool post=true)
text commit void delete_surrounding_text (uint32_t before_length, uint32_t after_length, bool post=true)
delete surrounding text void done (uint32_t serial, bool post=true)
apply changes bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t enter_since_version = 1 Minimum protocol version required for the enter function. static constexpr std::uint32_t leave_since_version = 1 Minimum protocol version required for the leave function. static constexpr std::uint32_t preedit_string_since_version = 1 Minimum protocol version required for the preedit_string function. static constexpr std::uint32_t commit_string_since_version = 1 Minimum protocol version required for the commit_string function. static constexpr std::uint32_t delete_surrounding_text_since_version = 1 Minimum protocol version required for the delete_surrounding_text function. static constexpr std::uint32_t done_since_version = 1 Minimum protocol version required for the done function.</p><h2>Detailed Description</h2>
<p>text input</p>
<p>The zwp_text_input_v3 interface represents text input and input methods associated with a seat. It provides enter/leave events to follow the text input focus for a seat.</p>

<p>Requests are used to enable/disable the text-input object and set state information like surrounding and selected text or the content type. The information about the entered text is sent to the text-input object via the preedit_string and commit_string events.</p>

<p>Text is valid UTF-8 encoded, indices and lengths are in bytes. Indices must not point to middle bytes inside a code point: they must either point to the first byte of a code point or to the end of the buffer. Lengths must be measured between two valid indices.</p>

<p>Focus moving throughout surfaces will result in the emission of zwp_text_input_v3.enter and zwp_text_input_v3.leave events. The focused surface must commit zwp_text_input_v3.enable and zwp_text_input_v3.disable requests as the keyboard focus moves across editable and non-editable elements of the UI. Those two requests are not expected to be paired with each other, the compositor must be able to handle consecutive series of the same request.</p>

<p>State is sent by the state requests (set_surrounding_text, set_content_type and set_cursor_rectangle) and a commit request. After an enter event or disable request all state information is invalidated and needs to be resent by the client.</p>
<p>Definition at line <b>6987</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void zwp_text_input_v3_t::commit_string (std::string const &amp; text, bool post = true)</h3>
<p>text commit</p>
<p><b>Parameters</b></p>
<p><i>text</i></p>
<p>Notify when text should be inserted into the editor widget. The text to commit could be either just a single character after a key press or the result of some composing (pre-edit).</p>

<p>Values set with this event are double-buffered. They must be applied and reset to initial on the next zwp_text_input_v3.done event.</p>

<p>The initial value of text is an empty string.</p>
<p>Definition at line <b>7296</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v3_t::delete_surrounding_text (uint32_t before_length, uint32_t after_length, bool post = true)</h3>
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
<p>Definition at line <b>7301</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v3_t::done (uint32_t serial, bool post = true)</h3>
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
<p>Definition at line <b>7306</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void zwp_text_input_v3_t::enter (<b>surface_t</b> const &amp; surface, bool post = true)</h3>
<p>enter event</p>
<p><b>Parameters</b></p>
<p><i>surface</i></p>
<p>Notification that this seat's text-input focus is on a certain surface.</p>

<p>If client has created multiple text input objects, compositor must send this event to all of them.</p>

<p>When the seat has the keyboard capability the text-input focus follows the keyboard focus. This event sets the current surface for the text-input object.</p>
<p>Definition at line <b>7281</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>void zwp_text_input_v3_t::leave (<b>surface_t</b> const &amp; surface, bool post = true)</h3>
<p>leave event</p>
<p><b>Parameters</b></p>
<p><i>surface</i></p>
<p>Notification that this seat's text-input focus is no longer on a certain surface. The client should reset any preedit string previously set.</p>

<p>The leave notification clears the current surface. It is sent before the enter notification for the new focus. After leave event, compositor must ignore requests from any text input instances until next enter event.</p>

<p>When the seat has the keyboard capability the text-input focus follows the keyboard focus.</p>
<p>Definition at line <b>7286</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_text_input_v3_t::on_commit ()</h3>
<p>commit state Atomically applies state changes recently sent to the compositor.</p>

<p>The commit request establishes and updates the state of the client, and must be issued after any changes to apply them.</p>

<p>Text input state (enabled status, content purpose, content hint, surrounding text and change cause, cursor rectangle) is conceptually double-buffered within the context of a text input, i.e. between a committed enable request and the following committed enable or disable request.</p>

<p>Protocol requests modify the pending state, as opposed to the current state in use by the input method. A commit request atomically applies all pending state, replacing the current state. After commit, the new pending state is as documented for each related request.</p>

<p>Requests are applied in the order of arrival.</p>

<p>Neither current nor pending state are modified unless noted otherwise.</p>

<p>The compositor must count the number of commit requests coming from each zwp_text_input_v3 object and use the count as the serial in done events.</p>
<p>Definition at line <b>7275</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_text_input_v3_t::on_destroy ()</h3>
<p>Destroy the wp_text_input. Destroy the wp_text_input object. Also disables all surfaces enabled through this wp_text_input object.</p>
<p>Definition at line <b>7233</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_text_input_v3_t::on_disable ()</h3>
<p>Disable text input on a surface. Explicitly disable text input on the current surface (typically when there is no focus on any text entry inside the surface).</p>

<p>State set with this request is double-buffered. It will get applied on the next zwp_text_input_v3.commit request.</p>
<p>Definition at line <b>7245</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zwp_text_input_v3_t::on_enable ()</h3>
<p>Request text input to be enabled. Requests text input on the surface previously obtained from the enter event.</p>

<p>This request must be issued every time the active text input changes to a new one, including within the current surface. Use zwp_text_input_v3.disable when there is no longer any input focus on the current surface.</p>

<p>Clients must not enable more than one text input on the single seat and should disable the current text input before enabling the new one. At most one instance of text input may be in enabled state per instance, Requests to enable the another text input when some text input is active must be ignored by compositor.</p>

<p>This request resets all state associated with previous enable, disable, set_surrounding_text, set_text_change_cause, set_content_type, and set_cursor_rectangle requests, as well as the state associated with preedit_string, commit_string, and delete_surrounding_text events.</p>

<p>The set_surrounding_text, set_content_type and set_cursor_rectangle requests must follow if the text input supports the necessary functionality.</p>

<p>State set with this request is double-buffered. It will get applied on the next zwp_text_input_v3.commit request, and stay valid until the next committed enable or disable request.</p>

<p>The changes must be applied by the compositor after issuing a zwp_text_input_v3.commit request.</p>
<p>Definition at line <b>7239</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(<b>zwp_text_input_v3_content_hint</b>, zwp_text_input_v3_content_purpose)&gt; &amp; zwp_text_input_v3_t::on_set_content_type ()</h3>
<p>set content purpose and hint</p>
<p><b>Parameters</b></p>
<p><i>hint</i>
<br/>
<i>purpose</i></p>
<p>Sets the content purpose and content hint. While the purpose is the basic purpose of an input field, the hint flags allow to modify some of the behavior.</p>

<p>Values set with this request are double-buffered. They will get applied on the next zwp_text_input_v3.commit request. Subsequent attempts to update them may have no effect. The values remain valid until the next committed enable or disable request.</p>

<p>The initial value for hint is none, and the initial value for purpose is normal.</p>
<p>Definition at line <b>7263</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t, int32_t, int32_t)&gt; &amp; zwp_text_input_v3_t::on_set_cursor_rectangle ()</h3>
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
<p>Definition at line <b>7269</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(std::string, int32_t, int32_t)&gt; &amp; zwp_text_input_v3_t::on_set_surrounding_text ()</h3>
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
<p>Definition at line <b>7251</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(zwp_text_input_v3_change_cause)&gt; &amp; zwp_text_input_v3_t::on_set_text_change_cause ()</h3>
<p>indicates the cause of surrounding text change</p>
<p><b>Parameters</b></p>
<p><i>cause</i></p>
<p>Tells the compositor why the text surrounding the cursor changed.</p>

<p>Whenever the client detects an external change in text, cursor, or anchor posision, it must issue this request to the compositor. This request is intended to give the input method a chance to update the preedit text in an appropriate way, e.g. by removing it when the user starts typing with a keyboard.</p>

<p>cause describes the source of the change.</p>

<p>The value set with this request is double-buffered. It must be applied and reset to initial at the next zwp_text_input_v3.commit request.</p>

<p>The initial value of cause is input_method.</p>
<p>Definition at line <b>7257</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>void zwp_text_input_v3_t::preedit_string (std::string const &amp; text, int32_t cursor_begin, int32_t cursor_end, bool post = true)</h3>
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
<p>Definition at line <b>7291</b> of file <b>wayland-server-protocol-unstable.cpp</b>.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::zwp_text_input_v3_t::commit_string_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>commit_string</b> function.</p>
<p>Definition at line <b>7299</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_text_input_v3_t::delete_surrounding_text_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>delete_surrounding_text</b> function.</p>
<p>Definition at line <b>7325</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_text_input_v3_t::done_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>done</b> function.</p>
<p>Definition at line <b>7358</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_text_input_v3_t::enter_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>enter</b> function.</p>
<p>Definition at line <b>7227</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_text_input_v3_t::leave_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>leave</b> function.</p>
<p>Definition at line <b>7249</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::server::zwp_text_input_v3_t::preedit_string_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>preedit_string</b> function.</p>
<p>Definition at line <b>7280</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
