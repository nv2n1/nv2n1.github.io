---
title: "wayland_xdg_toplevel_t(3)"
name: "wayland_xdg_toplevel_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_xdg_toplevel_t/"
description: "wayland::xdg_toplevel_t – toplevel surface"
---

<p>wayland::xdg_toplevel_t – toplevel surface</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-extra.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void set_parent (xdg_toplevel_t const &amp;parent) set the parent of this surface void set_title (std::string const &amp;title) set surface title void set_app_id (std::string const &amp;app_id) set application ID void show_window_menu (seat_t const &amp;seat, uint32_t serial, int32_t x, int32_t y) show the window menu void move (seat_t const &amp;seat, uint32_t serial) start an interactive move void resize (seat_t const &amp;seat, uint32_t serial, xdg_toplevel_resize_edge const &amp;edges) start an interactive resize void set_max_size (int32_t width, int32_t height) set the maximum size void set_min_size (int32_t width, int32_t height) set the minimum size void set_maximized () maximize the window void unset_maximized () unmaximize the window void set_fullscreen (output_t const &amp;output) set the window as fullscreen on an output void unset_fullscreen () unset the window as fullscreen void set_minimized () set the window as minimized std::function&lt; void(int32_t, int32_t, array_t)&gt; &amp; on_configure () suggest a surface change std::function&lt; void()&gt; &amp; on_close () surface wants to be closed std::function&lt; void(int32_t, int32_t)&gt; &amp; on_configure_bounds () recommended window geometry bounds uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t set_parent_since_version = 1 Minimum protocol version required for the set_parent function. static constexpr std::uint32_t set_title_since_version = 1 Minimum protocol version required for the set_title function. static constexpr std::uint32_t set_app_id_since_version = 1 Minimum protocol version required for the set_app_id function. static constexpr std::uint32_t show_window_menu_since_version = 1 Minimum protocol version required for the show_window_menu function. static constexpr std::uint32_t move_since_version = 1 Minimum protocol version required for the move function. static constexpr std::uint32_t resize_since_version = 1 Minimum protocol version required for the resize function. static constexpr std::uint32_t set_max_size_since_version = 1 Minimum protocol version required for the set_max_size function. static constexpr std::uint32_t set_min_size_since_version = 1 Minimum protocol version required for the set_min_size function. static constexpr std::uint32_t set_maximized_since_version = 1 Minimum protocol version required for the set_maximized function. static constexpr std::uint32_t unset_maximized_since_version = 1 Minimum protocol version required for the unset_maximized function. static constexpr std::uint32_t set_fullscreen_since_version = 1 Minimum protocol version required for the set_fullscreen function. static constexpr std::uint32_t unset_fullscreen_since_version = 1 Minimum protocol version required for the unset_fullscreen function. static constexpr std::uint32_t set_minimized_since_version = 1 Minimum protocol version required for the set_minimized function.</p><h2>Detailed Description</h2>
<p>toplevel surface</p>
<p>This interface defines an xdg_surface role which allows a surface to, among other things, set window-like properties such as maximize, fullscreen, and minimize, set application-specific metadata like title and id, and well as trigger user interactive operations such as interactive resize and move.</p>

<p>Unmapping an xdg_toplevel means that the surface cannot be shown by the compositor until it is explicitly mapped again. All active operations (e.g., move, resize) are canceled and all attributes (e.g. title, state, stacking, ...) are discarded for an xdg_toplevel surface when it is unmapped. The xdg_toplevel returns to the state it had right after xdg_surface.get_toplevel. The client can re-map the toplevel by perfoming a commit without any buffer attached, waiting for a configure event and handling it as usual (see xdg_surface description).</p>

<p>Attaching a null buffer to a toplevel unmaps the surface.</p>
<p><b>Examples</b> <br/> <b>egl.cpp</b>.</p>
<p>Definition at line <b>1190</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>The underlying wl_proxy wrapped by this <b>proxy_t</b> if it exists, otherwise an exception is thrown</p> <h3>std::string wayland::proxy_t::get_class () const [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>void xdg_toplevel_t::move (<b>seat_t</b> const &amp; seat, uint32_t serial)</h3>
<p>start an interactive move</p>
<p><b>Parameters</b></p>
<p><i>seat</i> the wl_seat of the user event
<br/>
<i>serial</i> the serial of the user event</p>
<p>Start an interactive, user-driven move of the surface.</p>

<p>This request must be used in response to some sort of user action like a button press, key press, or touch down event. The passed serial is used to determine the type of interactive move (touch, pointer, etc).</p>

<p>The server may ignore move requests depending on the state of the surface (e.g. fullscreen or maximized), or if the passed serial is no longer valid.</p>

<p>If triggered, the surface will lose the focus of the device (wl_pointer, wl_touch, etc) used for the move. It is up to the compositor to visually indicate that the move is taking place, such as updating a pointer cursor, during the move. There is no guarantee that the device focus will return when the move is completed.</p>
<p>Definition at line <b>1360</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; xdg_toplevel_t::on_close ()</h3>
<p>surface wants to be closed The close event is sent by the compositor when the user wants the surface to be closed. This should be equivalent to the user clicking the close button in client-side decorations, if your application has any.</p>

<p>This is only a request that the user intends to close the window. The client may choose to ignore this request, or show a dialog to ask the user to save their data, etc.</p>
<p>Definition at line <b>1419</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t, array_t)&gt; &amp; xdg_toplevel_t::on_configure ()</h3>
<p>suggest a surface change</p>
<p><b>Parameters</b></p>
<p><i>width</i>
<br/>
<i>height</i>
<br/>
<i>states</i></p>
<p>This configure event asks the client to resize its toplevel surface or to change its state. The configured state should not be applied immediately. See xdg_surface.configure for details.</p>

<p>The width and height arguments specify a hint to the window about how its surface should be resized in window geometry coordinates. See set_window_geometry.</p>

<p>If the width or height arguments are zero, it means the client should decide its own window dimension. This may happen when the compositor needs to configure the state of the surface but doesn't have any information about any previous or expected dimension.</p>

<p>The states listed in the event specify how the width/height arguments should be interpreted, and possibly how it should be drawn.</p>

<p>Clients must send an ack_configure in response to this event. See xdg_surface.configure and xdg_surface.ack_configure for details.</p>
<p>Definition at line <b>1414</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t)&gt; &amp; xdg_toplevel_t::on_configure_bounds ()</h3>
<p>recommended window geometry bounds</p>
<p><b>Parameters</b></p>
<p><i>width</i>
<br/>
<i>height</i></p>
<p>The configure_bounds event may be sent prior to a xdg_toplevel.configure event to communicate the bounds a window geometry size is recommended to constrain to.</p>

<p>The passed width and height are in surface coordinate space. If width and height are 0, it means bounds is unknown and equivalent to as if no configure_bounds event was ever sent for this surface.</p>

<p>The bounds can for example correspond to the size of a monitor excluding any panels or other shell components, so that a surface isn't created in a way that it cannot fit.</p>

<p>The bounds may change at any point, and in such a case, a new xdg_toplevel.configure_bounds will be sent, followed by xdg_toplevel.configure and xdg_surface.configure.</p>
<p>Definition at line <b>1424</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void xdg_toplevel_t::resize (<b>seat_t</b> const &amp; seat, uint32_t serial, <b>xdg_toplevel_resize_edge</b> const &amp; edges)</h3>
<p>start an interactive resize</p>
<p><b>Parameters</b></p>
<p><i>seat</i> the wl_seat of the user event
<br/>
<i>serial</i> the serial of the user event
<br/>
<i>edges</i> which edge or corner is being dragged</p>
<p>Start a user-driven, interactive resize of the surface.</p>

<p>This request must be used in response to some sort of user action like a button press, key press, or touch down event. The passed serial is used to determine the type of interactive resize (touch, pointer, etc).</p>

<p>The server may ignore resize requests depending on the state of the surface (e.g. fullscreen or maximized).</p>

<p>If triggered, the client will receive configure events with the &quot;resize&quot; state enum value and the expected sizes. See the &quot;resize&quot; enum value for more details about what is required. The client must also acknowledge configure events using &quot;ack_configure&quot;. After the resize is completed, the client will receive another &quot;configure&quot; event without the resize state.</p>

<p>If triggered, the surface also will lose the focus of the device (wl_pointer, wl_touch, etc) used for the resize. It is up to the compositor to visually indicate that the resize is taking place, such as updating a pointer cursor, during the resize. There is no guarantee that the device focus will return when the resize is completed.</p>

<p>The edges parameter specifies how the surface should be resized, and is one of the values of the resize_edge enum. Values not matching a variant of the enum will cause a protocol error. The compositor may use this information to update the surface position for example when dragging the top left corner. The compositor may also use this information to adapt its behavior, e.g. choose an appropriate cursor image.</p>
<p>Definition at line <b>1366</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>void xdg_toplevel_t::set_app_id (std::string const &amp; app_id)</h3>
<p>set application ID</p>
<p><b>Parameters</b></p>
<p><i>app_id</i></p>
<p>Set an application identifier for the surface.</p>

<p>The app ID identifies the general class of applications to which the surface belongs. The compositor can use this to group multiple surfaces together, or to determine how to launch a new application.</p>

<p>For D-Bus activatable applications, the app ID is used as the D-Bus service name.</p>

<p>The compositor shell will try to group application surfaces together by their app ID. As a best practice, it is suggested to select app ID's that match the basename of the application's .desktop file. For example, &quot;org.freedesktop.FooViewer&quot; where the .desktop file is &quot;org.freedesktop.FooViewer.desktop&quot;.</p>

<p>Like other properties, a set_app_id request can be sent after the xdg_toplevel has been mapped to update the property.</p>

<p>See the desktop-entry specification [0] for more details on application identifiers and how they relate to well-known D-Bus names and .desktop files.</p>

<p>[0] http://standards.freedesktop.org/desktop-entry-spec/</p>
<p>Definition at line <b>1348</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>void xdg_toplevel_t::set_fullscreen (<b>output_t</b> const &amp; output)</h3>
<p>set the window as fullscreen on an output</p>
<p><b>Parameters</b></p>
<p><i>output</i></p>
<p>Make the surface fullscreen.</p>

<p>After requesting that the surface should be fullscreened, the compositor will respond by emitting a configure event. Whether the client is actually put into a fullscreen state is subject to compositor policies. The client must also acknowledge the configure when committing the new content (see ack_configure).</p>

<p>The output passed by the request indicates the client's preference as to which display it should be set fullscreen on. If this value is NULL, it's up to the compositor to choose which display will be used to map this surface.</p>

<p>If the surface doesn't cover the whole output, the compositor will position the surface in the center of the output and compensate with with border fill covering the rest of the output. The content of the border fill is undefined, but should be assumed to be in some way that attempts to blend into the surrounding area (e.g. solid black).</p>

<p>If the fullscreened surface is not opaque, the compositor must make sure that other screen content not part of the same surface tree (made up of subsurfaces, popups or similarly coupled surfaces) are not visible below the fullscreened surface.</p>
<p>Definition at line <b>1396</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>void xdg_toplevel_t::set_max_size (int32_t width, int32_t height)</h3>
<p>set the maximum size</p>
<p><b>Parameters</b></p>
<p><i>width</i>
<br/>
<i>height</i></p>
<p>Set a maximum size for the window.</p>

<p>The client can specify a maximum size so that the compositor does not try to configure the window beyond this size.</p>

<p>The width and height arguments are in window geometry coordinates. See xdg_surface.set_window_geometry.</p>

<p>Values set in this way are double-buffered. They will get applied on the next commit.</p>

<p>The compositor can use this information to allow or disallow different states like maximize or fullscreen and draw accurate animations.</p>

<p>Similarly, a tiling window manager may use this information to place and resize client windows in a more effective way.</p>

<p>The client should not rely on the compositor to obey the maximum size. The compositor may decide to ignore the values set by the client and request a larger size.</p>

<p>If never set, or a value of zero in the request, means that the client has no expected maximum size in the given dimension. As a result, a client wishing to reset the maximum size to an unspecified state can use zero for width and height in the request.</p>

<p>Requesting a maximum size to be smaller than the minimum size of a surface is illegal and will result in a protocol error.</p>

<p>The width and height must be greater than or equal to zero. Using strictly negative values for width and height will result in a protocol error.</p>
<p>Definition at line <b>1372</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>void xdg_toplevel_t::set_maximized ()</h3>
<p>maximize the window Maximize the surface.</p>

<p>After requesting that the surface should be maximized, the compositor will respond by emitting a configure event. Whether this configure actually sets the window maximized is subject to compositor policies. The client must then update its content, drawing in the configured state. The client must also acknowledge the configure when committing the new content (see ack_configure).</p>

<p>It is up to the compositor to decide how and where to maximize the surface, for example which output and what region of the screen should be used.</p>

<p>If the surface was already maximized, the compositor will still emit a configure event with the &quot;maximized&quot; state.</p>

<p>If the surface is in a fullscreen state, this request has no direct effect. It may alter the state the surface is returned to when unmaximized unless overridden by the compositor.</p>
<p>Definition at line <b>1384</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>void xdg_toplevel_t::set_min_size (int32_t width, int32_t height)</h3>
<p>set the minimum size</p>
<p><b>Parameters</b></p>
<p><i>width</i>
<br/>
<i>height</i></p>
<p>Set a minimum size for the window.</p>

<p>The client can specify a minimum size so that the compositor does not try to configure the window below this size.</p>

<p>The width and height arguments are in window geometry coordinates. See xdg_surface.set_window_geometry.</p>

<p>Values set in this way are double-buffered. They will get applied on the next commit.</p>

<p>The compositor can use this information to allow or disallow different states like maximize or fullscreen and draw accurate animations.</p>

<p>Similarly, a tiling window manager may use this information to place and resize client windows in a more effective way.</p>

<p>The client should not rely on the compositor to obey the minimum size. The compositor may decide to ignore the values set by the client and request a smaller size.</p>

<p>If never set, or a value of zero in the request, means that the client has no expected minimum size in the given dimension. As a result, a client wishing to reset the minimum size to an unspecified state can use zero for width and height in the request.</p>

<p>Requesting a minimum size to be larger than the maximum size of a surface is illegal and will result in a protocol error.</p>

<p>The width and height must be greater than or equal to zero. Using strictly negative values for width and height will result in a protocol error.</p>
<p>Definition at line <b>1378</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>void xdg_toplevel_t::set_minimized ()</h3>
<p>set the window as minimized Request that the compositor minimize your surface. There is no way to know if the surface is currently minimized, nor is there any way to unset minimization on this surface.</p>

<p>If you are looking to throttle redrawing when minimized, please instead use the wl_surface.frame event for this, as this will also work with live previews on windows in Alt-Tab, Expose or similar compositor features.</p>
<p>Definition at line <b>1408</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>void xdg_toplevel_t::set_parent (xdg_toplevel_t const &amp; parent)</h3>
<p>set the parent of this surface</p>
<p><b>Parameters</b></p>
<p><i>parent</i></p>
<p>Set the &quot;parent&quot; of this surface. This surface should be stacked above the parent surface and all other ancestor surfaces.</p>

<p>Parent windows should be set on dialogs, toolboxes, or other &quot;auxiliary&quot; surfaces, so that the parent is raised when the dialog is raised.</p>

<p>Setting a null parent for a child window removes any parent-child relationship for the child. Setting a null parent for a window which currently has no parent is a no-op.</p>

<p>If the parent is unmapped then its children are managed as though the parent of the now-unmapped parent has become the parent of this surface. If no parent exists for the now-unmapped parent then the children are managed as though they have no parent surface.</p>
<p>Definition at line <b>1336</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h3>void xdg_toplevel_t::set_title (std::string const &amp; title)</h3>
<p>set surface title</p>
<p><b>Parameters</b></p>
<p><i>title</i></p>
<p>Set a short title for the surface.</p>

<p>This string may be used to identify the surface in a task bar, window list, or other user interface elements provided by the compositor.</p>

<p>The string must be encoded in UTF-8.</p>
<p>Definition at line <b>1342</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>void xdg_toplevel_t::show_window_menu (<b>seat_t</b> const &amp; seat, uint32_t serial, int32_t x, int32_t y)</h3>
<p>show the window menu</p>
<p><b>Parameters</b></p>
<p><i>seat</i> the wl_seat of the user event
<br/>
<i>serial</i> the serial of the user event
<br/>
<i>x</i> the x position to pop up the window menu at
<br/>
<i>y</i> the y position to pop up the window menu at</p>
<p>Clients implementing client-side decorations might want to show a context menu when right-clicking on the decorations, giving the user a menu that they can use to maximize or minimize the window.</p>

<p>This request asks the compositor to pop up such a window menu at the given position, relative to the local surface coordinates of the parent surface. There are no guarantees as to what menu items the window menu contains.</p>

<p>This request must be used in response to some sort of user action like a button press, key press, or touch down event.</p>
<p>Definition at line <b>1354</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>void xdg_toplevel_t::unset_fullscreen ()</h3>
<p>unset the window as fullscreen Make the surface no longer fullscreen.</p>

<p>After requesting that the surface should be unfullscreened, the compositor will respond by emitting a configure event. Whether this actually removes the fullscreen state of the client is subject to compositor policies.</p>

<p>Making a surface unfullscreen sets states for the surface based on the following: the state(s) it may have had before becoming fullscreen any state(s) decided by the compositor any state(s) requested by the client while the surface was fullscreen</p>

<p>The compositor may include the previous window geometry dimensions in the configure event, if applicable.</p>

<p>The client must also acknowledge the configure when committing the new content (see ack_configure).</p>
<p>Definition at line <b>1402</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h3>void xdg_toplevel_t::unset_maximized ()</h3>
<p>unmaximize the window Unmaximize the surface.</p>

<p>After requesting that the surface should be unmaximized, the compositor will respond by emitting a configure event. Whether this actually un-maximizes the window is subject to compositor policies. If available and applicable, the compositor will include the window geometry dimensions the window had prior to being maximized in the configure event. The client must then update its content, drawing it in the configured state. The client must also acknowledge the configure when committing the new content (see ack_configure).</p>

<p>It is up to the compositor to position the surface after it was unmaximized; usually the position the surface had before maximizing, if applicable.</p>

<p>If the surface was already not maximized, the compositor will still emit a configure event without the &quot;maximized&quot; state.</p>

<p>If the surface is in a fullscreen state, this request has no direct effect. It may alter the state the surface is returned to when unmaximized unless overridden by the compositor.</p>
<p>Definition at line <b>1390</b> of file <b>wayland-client-protocol-extra.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::xdg_toplevel_t::move_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>move</b> function.</p>
<p>Definition at line <b>1345</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::xdg_toplevel_t::resize_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>resize</b> function.</p>
<p>Definition at line <b>1389</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::xdg_toplevel_t::set_app_id_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_app_id</b> function.</p>
<p>Definition at line <b>1292</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::xdg_toplevel_t::set_fullscreen_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_fullscreen</b> function.</p>
<p>Definition at line <b>1575</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::xdg_toplevel_t::set_max_size_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_max_size</b> function.</p>
<p>Definition at line <b>1435</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::xdg_toplevel_t::set_maximized_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_maximized</b> function.</p>
<p>Definition at line <b>1510</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::xdg_toplevel_t::set_min_size_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_min_size</b> function.</p>
<p>Definition at line <b>1481</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::xdg_toplevel_t::set_minimized_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_minimized</b> function.</p>
<p>Definition at line <b>1620</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::xdg_toplevel_t::set_parent_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_parent</b> function.</p>
<p>Definition at line <b>1240</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::xdg_toplevel_t::set_title_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_title</b> function.</p>
<p>Definition at line <b>1258</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::xdg_toplevel_t::show_window_menu_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>show_window_menu</b> function.</p>
<p>Definition at line <b>1317</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::xdg_toplevel_t::unset_fullscreen_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>unset_fullscreen</b> function.</p>
<p>Definition at line <b>1602</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::xdg_toplevel_t::unset_maximized_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>unset_maximized</b> function.</p>
<p>Definition at line <b>1541</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
