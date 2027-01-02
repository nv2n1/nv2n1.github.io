---
title: "wayland_proxy_t(3)"
name: "wayland_proxy_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_proxy_t/"
description: "wayland::proxy_t – Represents a protocol object on the client side."
---

<p>wayland::proxy_t – Represents a protocol object on the client side.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client.hpp&gt;</code></pre><p>Inherited by wayland::buffer_t, wayland::callback_t, wayland::compositor_t, wayland::data_device_manager_t, wayland::data_device_t, wayland::data_offer_t, wayland::data_source_t, wayland::display_t, wayland::keyboard_t, wayland::output_t, wayland::pointer_t, wayland::presentation_feedback_t, wayland::presentation_t, wayland::region_t, wayland::registry_t, wayland::seat_t, wayland::shell_surface_t, wayland::shell_t, wayland::shm_pool_t, wayland::shm_t, wayland::subcompositor_t, wayland::subsurface_t, wayland::surface_t, wayland::touch_t, wayland::viewport_t, wayland::viewporter_t, wayland::xdg_activation_token_v1_t, wayland::xdg_activation_v1_t, wayland::xdg_popup_t, wayland::xdg_positioner_t, wayland::xdg_surface_t, wayland::xdg_toplevel_t, wayland::xdg_wm_base_t, wayland::zwp_confined_pointer_v1_t, , wayland::zwp_fullscreen_shell_v1_t, wayland::zwp_idle_inhibit_manager_v1_t, wayland::zwp_idle_inhibitor_v1_t, wayland::zwp_input_method_context_v1_t, wayland::zwp_input_method_v1_t, , wayland::zwp_input_panel_v1_t, wayland::zwp_input_timestamps_manager_v1_t, wayland::zwp_input_timestamps_v1_t, wayland::zwp_keyboard_shortcuts_inhibit_manager_v1_t, wayland::zwp_keyboard_shortcuts_inhibitor_v1_t, wayland::zwp_linux_buffer_params_v1_t, wayland::zwp_linux_buffer_release_v1_t, wayland::zwp_linux_dmabuf_feedback_v1_t, wayland::zwp_linux_dmabuf_v1_t, wayland::zwp_linux_explicit_synchronization_v1_t, wayland::zwp_linux_surface_synchronization_v1_t, wayland::zwp_locked_pointer_v1_t, wayland::zwp_pointer_constraints_v1_t, wayland::zwp_pointer_gesture_hold_v1_t, wayland::zwp_pointer_gesture_pinch_v1_t, wayland::zwp_pointer_gesture_swipe_v1_t, wayland::zwp_pointer_gestures_v1_t, wayland::zwp_primary_selection_device_manager_v1_t, , wayland::zwp_primary_selection_offer_v1_t, wayland::zwp_primary_selection_source_v1_t, wayland::zwp_relative_pointer_manager_v1_t, wayland::zwp_relative_pointer_v1_t, wayland::zwp_tablet_manager_v1_t, wayland::zwp_tablet_manager_v2_t, wayland::zwp_tablet_pad_group_v2_t, wayland::zwp_tablet_pad_ring_v2_t, wayland::zwp_tablet_pad_strip_v2_t, wayland::zwp_tablet_pad_v2_t, wayland::zwp_tablet_seat_v1_t, wayland::zwp_tablet_seat_v2_t, wayland::zwp_tablet_tool_v1_t, wayland::zwp_tablet_tool_v2_t, wayland::zwp_tablet_v1_t, wayland::zwp_tablet_v2_t, wayland::zwp_text_input_manager_v1_t, wayland::zwp_text_input_manager_v3_t, wayland::zwp_text_input_v1_t, wayland::zwp_text_input_v3_t, wayland::zwp_xwayland_keyboard_grab_manager_v1_t, wayland::zwp_xwayland_keyboard_grab_v1_t, wayland::zxdg_decoration_manager_v1_t, wayland::zxdg_exported_v1_t, wayland::zxdg_exported_v2_t, wayland::zxdg_exporter_v1_t, wayland::zxdg_exporter_v2_t, wayland::zxdg_imported_v1_t, wayland::zxdg_imported_v2_t, wayland::zxdg_importer_v1_t, wayland::zxdg_importer_v2_t, wayland::zxdg_output_manager_v1_t, wayland::zxdg_output_v1_t, wayland::zxdg_popup_v6_t, wayland::zxdg_positioner_v6_t, and wayland::zxdg_shell_v6_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>proxy_t (wl_proxy *p, wrapper_type t=wrapper_type::standard, event_queue_t const &amp;queue=event_queue_t()) Cronstruct a proxy_t from a wl_proxy pointer. proxy_t (const proxy_t &amp;p) Copy Constructior. proxy_t &amp; operator= (const proxy_t &amp;p) Assignment operator. proxy_t (proxy_t &amp;&amp;p) noexcept Move Constructior. proxy_t &amp; operator= (proxy_t &amp;&amp;p) noexcept Move Asignment operator. ~proxy_t () Destructor. uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h2>Detailed Description</h2>
<p>Represents a protocol object on the client side.</p>
<p>A <b>proxy_t</b> acts as a client side proxy to an object existing in the compositor. The proxy is responsible for converting requests made by the clients with proxy_t::marshal() or proxy_t::marshal_constructor() into Wayland's wire format. Events coming from the compositor are also handled by the proxy, which will in turn call the handler set with the on_XXX() functions of each interface class.</p>

<p>With the exception of the function <b>proxy_t::set_queue()</b>, functions accessing a <b>proxy_t</b> are not normally used by client code. Clients should normally use the higher level interface classed generated by the scanner to interact with compositor objects.</p>
<p>Definition at line <b>110</b> of file <b>wayland-client.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong]</h3>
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
<p>Definition at line <b>117</b> of file <b>wayland-client.hpp</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>wayland::proxy_t::proxy_t (wl_proxy * p, <b>wrapper_type</b> t = <b>wrapper_type::standard</b><b>, </b><b>event_queue_t</b><b> const &amp; queue = </b><b>event_queue_t</b>()<b>)</b></h3>
<p>Cronstruct a <b>proxy_t</b> from a wl_proxy pointer.</p>
<p><b>Parameters</b></p>
<p><i>p</i> Pointer to a wl_proxy
<br/>
<i>t</i> type and requested behavior of the pointer
<br/>
<i>queue</i> initial event queue reference to retain (set_queue is not called)</p> <h3>wayland::proxy_t::proxy_t (const proxy_t &amp; p)</h3>
<p>Copy Constructior.</p>
<p><b>Parameters</b></p>
<p><i>p</i> A <b>proxy_t</b> object</p>
<p>Creates a copy of the <b>proxy_t</b> object that points to the sme proxy.</p> <h3>wayland::proxy_t::proxy_t (proxy_t &amp;&amp; p) [noexcept]</h3>
<p>Move Constructior.</p>
<p><b>Parameters</b></p>
<p><i>p</i> A <b>proxy_t</b> object</p>
<p>Transfers the contents of the <b>proxy_t</b> object on the right to the <b>proxy_t</b> object being constructed.</p> <h3>wayland::proxy_t::~proxy_t ()</h3>
<p>Destructor. If this is the last copy of a paticular proxy, the proxy itself will be detroyed and an destroy request will be marshaled. If the proxy belongs to a wl_display object, the connection will be closed. Special rules apply to proxy wrappers and foreign proxies. See <b>wrapper_type</b> for more infos.</p> <h2>Member Function Documentation</h2> <h3>wl_proxy * wayland::proxy_t::c_ptr () const</h3>
<p>Get a pointer to the underlying C struct.</p>
<p><b>Returns</b></p>
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>std::string wayland::proxy_t::get_class () const</h3>
<p>Get the interface name (class) of a proxy object.</p>
<p><b>Returns</b></p>
<p>The interface name of the object associated with the proxy</p> <h3>uint32_t wayland::proxy_t::get_id () const</h3>
<p>Get the id of a proxy object.</p>
<p><b>Returns</b></p>
<p>The id the object associated with the proxy</p> <h3>uint32_t wayland::proxy_t::get_version () const</h3>
<p>Get the protocol object version of a proxy object. Gets the protocol object version of a proxy object, or 0 if the proxy was created with unversioned API.</p>

<p>A returned value of 0 means that no version information is available, so the caller must make safe assumptions about the object's real version.</p>

<p><b>display_t</b> will always return version 0.</p>

<p><b>Returns</b></p>
<p>The protocol object version of the proxy or 0</p> <h3><b>wrapper_type</b> wayland::proxy_t::get_wrapper_type () const [inline]</h3>
<p>Get the type of a proxy object.</p>
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>wayland::proxy_t::operator bool () const</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>proxy_t &amp; wayland::proxy_t::operator= (const proxy_t &amp; p)</h3>
<p>Assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>p</i> A <b>proxy_t</b> object</p>
<p>After an assignment, both <b>proxy_t</b> objects will point to the same proxy.</p> <h3>proxy_t &amp; wayland::proxy_t::operator= (proxy_t &amp;&amp; p) [noexcept]</h3>
<p>Move Asignment operator.</p>
<p><b>Parameters</b></p>
<p><i>p</i> A <b>proxy_t</b> object</p>
<p>Swaps the contents of both <b>proxy_t</b> objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release ()</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue)</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
