---
title: "wayland_zxdg_toplevel_v6_t(3)"
name: "wayland_zxdg_toplevel_v6_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_zxdg_toplevel_v6_t/"
description: "wayland::zxdg_toplevel_v6_t – toplevel surface"
---

<p>wayland::zxdg_toplevel_v6_t – toplevel surface</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><p>Inherits wayland::proxy_t.</p><h3>Public Types</h3><p>enum class wrapper_type { standard, display, foreign, proxy_wrapper }</p><h3>Public Member Functions</h3><p>void set_parent (zxdg_toplevel_v6_t const &amp;parent) set the parent of this surface void set_title (std::string const &amp;title) set surface title void set_app_id (std::string const &amp;app_id) set application ID void show_window_menu (seat_t const &amp;seat, uint32_t serial, int32_t x, int32_t y) show the window menu void move (seat_t const &amp;seat, uint32_t serial) start an interactive move void resize (seat_t const &amp;seat, uint32_t serial, zxdg_toplevel_v6_resize_edge const &amp;edges) start an interactive resize void set_max_size (int32_t width, int32_t height) set the maximum size void set_min_size (int32_t width, int32_t height) set the minimum size void set_maximized () maximize the window void unset_maximized () unmaximize the window void set_fullscreen (output_t const &amp;output) set the window as fullscreen on a monitor void set_minimized () set the window as minimized std::function&lt; void(int32_t, int32_t, array_t)&gt; &amp; on_configure () suggest a surface change std::function&lt; void()&gt; &amp; on_close () surface wants to be closed uint32_t get_id () const Get the id of a proxy object. std::string get_class () const Get the interface name (class) of a proxy object. uint32_t get_version () const Get the protocol object version of a proxy object. wrapper_type get_wrapper_type () const Get the type of a proxy object. void set_queue (event_queue_t queue) Assign a proxy to an event queue. wl_proxy * c_ptr () const Get a pointer to the underlying C struct. bool proxy_has_object () const Check whether this wrapper actually wraps an object. operator bool () const Check whether this wrapper actually wraps an object. bool operator== (const proxy_t &amp;right) const Check whether two wrappers refer to the same object. bool operator!= (const proxy_t &amp;right) const Check whether two wrappers refer to different objects. void proxy_release () Release the wrapped object (if any), making this an empty wrapper.</p><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t set_parent_since_version = 1 Minimum protocol version required for the set_parent function. static constexpr std::uint32_t set_title_since_version = 1 Minimum protocol version required for the set_title function. static constexpr std::uint32_t set_app_id_since_version = 1 Minimum protocol version required for the set_app_id function. static constexpr std::uint32_t show_window_menu_since_version = 1 Minimum protocol version required for the show_window_menu function. static constexpr std::uint32_t move_since_version = 1 Minimum protocol version required for the move function. static constexpr std::uint32_t resize_since_version = 1 Minimum protocol version required for the resize function. static constexpr std::uint32_t set_max_size_since_version = 1 Minimum protocol version required for the set_max_size function. static constexpr std::uint32_t set_min_size_since_version = 1 Minimum protocol version required for the set_min_size function. static constexpr std::uint32_t set_maximized_since_version = 1 Minimum protocol version required for the set_maximized function. static constexpr std::uint32_t unset_maximized_since_version = 1 Minimum protocol version required for the unset_maximized function. static constexpr std::uint32_t set_fullscreen_since_version = 1 Minimum protocol version required for the set_fullscreen function. static constexpr std::uint32_t unset_fullscreen_since_version = 1 Minimum protocol version required for the unset_fullscreen function. static constexpr std::uint32_t set_minimized_since_version = 1 Minimum protocol version required for the set_minimized function.</p><h2>Detailed Description</h2>
<p>toplevel surface</p>
<p>This interface defines an xdg_surface role which allows a surface to, among other things, set window-like properties such as maximize, fullscreen, and minimize, set application-specific metadata like title and id, and well as trigger user interactive operations such as interactive resize and move.</p>
<p>Definition at line <b>8258</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Enumeration Documentation</h2> <h3>enum class <b>wayland::proxy_t::wrapper_type</b> [strong], [inherited]</h3>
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
<p>Definition at line <b>303</b> of file <b>wayland-client.hpp</b>.</p> <h3>void zxdg_toplevel_v6_t::move (<b>seat_t</b> const &amp; seat, uint32_t serial)</h3>
<p>start an interactive move</p>
<p><b>Parameters</b></p>
<p><i>seat</i> the wl_seat of the user event
<br/>
<i>serial</i> the serial of the user event</p>
<p>Start an interactive, user-driven move of the surface.</p>

<p>This request must be used in response to some sort of user action like a button press, key press, or touch down event. The passed serial is used to determine the type of interactive move (touch, pointer, etc).</p>

<p>The server may ignore move requests depending on the state of the surface (e.g. fullscreen or maximized), or if the passed serial is no longer valid.</p>

<p>If triggered, the surface will lose the focus of the device (wl_pointer, wl_touch, etc) used for the move. It is up to the compositor to visually indicate that the move is taking place, such as updating a pointer cursor, during the move. There is no guarantee that the device focus will return when the move is completed.</p>
<p>Definition at line <b>10000</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; zxdg_toplevel_v6_t::on_close ()</h3>
<p>surface wants to be closed The close event is sent by the compositor when the user wants the surface to be closed. This should be equivalent to the user clicking the close button in client-side decorations, if your application has any.</p>

<p>This is only a request that the user intends to close the window. The client may choose to ignore this request, or show a dialog to ask the user to save their data, etc.</p>
<p>Definition at line <b>10059</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t, array_t)&gt; &amp; zxdg_toplevel_v6_t::on_configure ()</h3>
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
<p>Definition at line <b>10054</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>wayland::proxy_t::operator bool () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>bool wayland::proxy_t::operator!= (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to different objects.</p> <h3>bool wayland::proxy_t::operator== (const proxy_t &amp; right) const [inherited]</h3>
<p>Check whether two wrappers refer to the same object.</p> <h3>bool wayland::proxy_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h3>void wayland::proxy_t::proxy_release () [inherited]</h3>
<p>Release the wrapped object (if any), making this an empty wrapper. Note that <b>display_t</b> instances cannot be released this way. Attempts to do so are ignored.</p>
<p><b>Examples</b> <br/> <b>foreign_display.cpp</b>.</p> <h3>void zxdg_toplevel_v6_t::resize (<b>seat_t</b> const &amp; seat, uint32_t serial, <b>zxdg_toplevel_v6_resize_edge</b> const &amp; edges)</h3>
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

<p>The edges parameter specifies how the surface should be resized, and is one of the values of the resize_edge enum. The compositor may use this information to update the surface position for example when dragging the top left corner. The compositor may also use this information to adapt its behavior, e.g. choose an appropriate cursor image.</p>
<p>Definition at line <b>10006</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zxdg_toplevel_v6_t::set_app_id (std::string const &amp; app_id)</h3>
<p>set application ID</p>
<p><b>Parameters</b></p>
<p><i>app_id</i></p>
<p>Set an application identifier for the surface.</p>

<p>The app ID identifies the general class of applications to which the surface belongs. The compositor can use this to group multiple surfaces together, or to determine how to launch a new application.</p>

<p>For D-Bus activatable applications, the app ID is used as the D-Bus service name.</p>

<p>The compositor shell will try to group application surfaces together by their app ID. As a best practice, it is suggested to select app ID's that match the basename of the application's .desktop file. For example, &quot;org.freedesktop.FooViewer&quot; where the .desktop file is &quot;org.freedesktop.FooViewer.desktop&quot;.</p>

<p>See the desktop-entry specification [0] for more details on application identifiers and how they relate to well-known D-Bus names and .desktop files.</p>

<p>[0] http://standards.freedesktop.org/desktop-entry-spec/</p>
<p>Definition at line <b>9988</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zxdg_toplevel_v6_t::set_fullscreen (<b>output_t</b> const &amp; output)</h3>
<p>set the window as fullscreen on a monitor</p>
<p><b>Parameters</b></p>
<p><i>output</i></p>
<p>Make the surface fullscreen.</p>

<p>You can specify an output that you would prefer to be fullscreen. If this value is NULL, it's up to the compositor to choose which display will be used to map this surface.</p>

<p>If the surface doesn't cover the whole output, the compositor will position the surface in the center of the output and compensate with black borders filling the rest of the output.</p>
<p>Definition at line <b>10036</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zxdg_toplevel_v6_t::set_max_size (int32_t width, int32_t height)</h3>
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
<p>Definition at line <b>10012</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zxdg_toplevel_v6_t::set_maximized ()</h3>
<p>maximize the window Maximize the surface.</p>

<p>After requesting that the surface should be maximized, the compositor will respond by emitting a configure event with the &quot;maximized&quot; state and the required window geometry. The client should then update its content, drawing it in a maximized state, i.e. without shadow or other decoration outside of the window geometry. The client must also acknowledge the configure when committing the new content (see ack_configure).</p>

<p>It is up to the compositor to decide how and where to maximize the surface, for example which output and what region of the screen should be used.</p>

<p>If the surface was already maximized, the compositor will still emit a configure event with the &quot;maximized&quot; state.</p>
<p>Definition at line <b>10024</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zxdg_toplevel_v6_t::set_min_size (int32_t width, int32_t height)</h3>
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
<p>Definition at line <b>10018</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zxdg_toplevel_v6_t::set_minimized ()</h3>
<p>set the window as minimized Request that the compositor minimize your surface. There is no way to know if the surface is currently minimized, nor is there any way to unset minimization on this surface.</p>

<p>If you are looking to throttle redrawing when minimized, please instead use the wl_surface.frame event for this, as this will also work with live previews on windows in Alt-Tab, Expose or similar compositor features.</p>
<p>Definition at line <b>10048</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zxdg_toplevel_v6_t::set_parent (zxdg_toplevel_v6_t const &amp; parent)</h3>
<p>set the parent of this surface</p>
<p><b>Parameters</b></p>
<p><i>parent</i></p>
<p>Set the &quot;parent&quot; of this surface. This window should be stacked above a parent. The parent surface must be mapped as long as this surface is mapped.</p>

<p>Parent windows should be set on dialogs, toolboxes, or other &quot;auxiliary&quot; surfaces, so that the parent is raised when the dialog is raised.</p>
<p>Definition at line <b>9976</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void wayland::proxy_t::set_queue (<b>event_queue_t</b> queue) [inherited]</h3>
<p>Assign a proxy to an event queue.</p>
<p><b>Parameters</b></p>
<p><i>queue</i> The event queue that will handle this proxy</p>
<p>Assign proxy to event queue. Events coming from proxy will be queued in queue instead of the display's main queue.</p>

<p>See also: <b>display_t::dispatch_queue()</b>.</p>
<p><b>Examples</b> <br/> <b>proxy_wrapper.cpp</b>.</p> <h3>void zxdg_toplevel_v6_t::set_title (std::string const &amp; title)</h3>
<p>set surface title</p>
<p><b>Parameters</b></p>
<p><i>title</i></p>
<p>Set a short title for the surface.</p>

<p>This string may be used to identify the surface in a task bar, window list, or other user interface elements provided by the compositor.</p>

<p>The string must be encoded in UTF-8.</p>
<p>Definition at line <b>9982</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zxdg_toplevel_v6_t::show_window_menu (<b>seat_t</b> const &amp; seat, uint32_t serial, int32_t x, int32_t y)</h3>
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
<p>Definition at line <b>9994</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h3>void zxdg_toplevel_v6_t::unset_maximized ()</h3>
<p>unmaximize the window Unmaximize the surface.</p>

<p>After requesting that the surface should be unmaximized, the compositor will respond by emitting a configure event without the &quot;maximized&quot; state. If available, the compositor will include the window geometry dimensions the window had prior to being maximized in the configure request. The client must then update its content, drawing it in a regular state, i.e. potentially with shadow, etc. The client must also acknowledge the configure when committing the new content (see ack_configure).</p>

<p>It is up to the compositor to position the surface after it was unmaximized; usually the position the surface had before maximizing, if applicable.</p>

<p>If the surface was already not maximized, the compositor will still emit a configure event without the &quot;maximized&quot; state.</p>
<p>Definition at line <b>10030</b> of file <b>wayland-client-protocol-unstable.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::zxdg_toplevel_v6_t::move_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>move</b> function.</p>
<p>Definition at line <b>8400</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_toplevel_v6_t::resize_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>resize</b> function.</p>
<p>Definition at line <b>8443</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_toplevel_v6_t::set_app_id_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_app_id</b> function.</p>
<p>Definition at line <b>8347</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_toplevel_v6_t::set_fullscreen_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_fullscreen</b> function.</p>
<p>Definition at line <b>8608</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_toplevel_v6_t::set_max_size_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_max_size</b> function.</p>
<p>Definition at line <b>8489</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_toplevel_v6_t::set_maximized_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_maximized</b> function.</p>
<p>Definition at line <b>8561</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_toplevel_v6_t::set_min_size_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_min_size</b> function.</p>
<p>Definition at line <b>8535</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_toplevel_v6_t::set_minimized_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_minimized</b> function.</p>
<p>Definition at line <b>8635</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_toplevel_v6_t::set_parent_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_parent</b> function.</p>
<p>Definition at line <b>8298</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_toplevel_v6_t::set_title_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>set_title</b> function.</p>
<p>Definition at line <b>8316</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_toplevel_v6_t::show_window_menu_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>show_window_menu</b> function.</p>
<p>Definition at line <b>8372</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_toplevel_v6_t::unset_fullscreen_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>unset_fullscreen</b> function.</p>
<p>Definition at line <b>8617</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>std::uint32_t wayland::zxdg_toplevel_v6_t::unset_maximized_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>unset_maximized</b> function.</p>
<p>Definition at line <b>8588</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
