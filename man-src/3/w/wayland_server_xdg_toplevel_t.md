---
title: "wayland_server_xdg_toplevel_t(3)"
name: "wayland_server_xdg_toplevel_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_xdg_toplevel_t/"
description: "wayland::server::xdg_toplevel_t – toplevel surface"
---

<p>wayland::server::xdg_toplevel_t – toplevel surface</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-extra.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>std::function&lt; void()&gt; &amp; on_destroy ()
destroy the xdg_toplevel std::function&lt; void(xdg_toplevel_t)&gt; &amp; on_set_parent ()
set the parent of this surface std::function&lt; void(std::string)&gt; &amp; on_set_title ()
set surface title std::function&lt; void(std::string)&gt; &amp; on_set_app_id ()
set application ID std::function&lt; void(seat_t, uint32_t, int32_t, int32_t)&gt; &amp; on_show_window_menu ()
show the window menu std::function&lt; void(seat_t, uint32_t)&gt; &amp; on_move ()
start an interactive move std::function&lt; void(seat_t, uint32_t, xdg_toplevel_resize_edge)&gt; &amp; on_resize ()
start an interactive resize std::function&lt; void(int32_t, int32_t)&gt; &amp; on_set_max_size ()
set the maximum size std::function&lt; void(int32_t, int32_t)&gt; &amp; on_set_min_size ()
set the minimum size std::function&lt; void()&gt; &amp; on_set_maximized ()
maximize the window std::function&lt; void()&gt; &amp; on_unset_maximized ()
unmaximize the window std::function&lt; void(output_t)&gt; &amp; on_set_fullscreen ()
set the window as fullscreen on an output std::function&lt; void()&gt; &amp; on_unset_fullscreen ()
unset the window as fullscreen std::function&lt; void()&gt; &amp; on_set_minimized ()
set the window as minimized void configure (int32_t width, int32_t height, array_t const &amp;states, bool post=true)
suggest a surface change void close (bool post=true)
surface wants to be closed void configure_bounds (int32_t width, int32_t height, bool post=true)
recommended window geometry bounds bool can_configure_bounds () const
Check whether the configure_bounds function is available with the currently bound version of the protocol. void post_invalid_resize_edge (std::string const &amp;msg)
Post error: provided value is not a valid variant of the resize_edge enum. bool proxy_has_object () const
Check whether this wrapper actually wraps an object. void post_no_memory () const
uint32_t get_id () const
client_t get_client () const
unsigned int get_version () const
std::string get_class ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr std::uint32_t configure_since_version = 1 Minimum protocol version required for the configure function. static constexpr std::uint32_t close_since_version = 1 Minimum protocol version required for the close function. static constexpr std::uint32_t configure_bounds_since_version = 4 Minimum protocol version required for the configure_bounds function.</p><h2>Detailed Description</h2>
<p>toplevel surface</p>
<p>This interface defines an xdg_surface role which allows a surface to, among other things, set window-like properties such as maximize, fullscreen, and minimize, set application-specific metadata like title and id, and well as trigger user interactive operations such as interactive resize and move.</p>

<p>Unmapping an xdg_toplevel means that the surface cannot be shown by the compositor until it is explicitly mapped again. All active operations (e.g., move, resize) are canceled and all attributes (e.g. title, state, stacking, ...) are discarded for an xdg_toplevel surface when it is unmapped. The xdg_toplevel returns to the state it had right after xdg_surface.get_toplevel. The client can re-map the toplevel by perfoming a commit without any buffer attached, waiting for a configure event and handling it as usual (see xdg_surface description).</p>

<p>Attaching a null buffer to a toplevel unmaps the surface.</p>
<p>Definition at line <b>1301</b> of file <b>wayland-server-protocol-extra.hpp</b>.</p> <h2>Member Function Documentation</h2> <h3>bool xdg_toplevel_t::can_configure_bounds () const</h3>
<p>Check whether the <b>configure_bounds</b> function is available with the currently bound version of the protocol.</p>
<p>Definition at line <b>1351</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void xdg_toplevel_t::close (bool post = true)</h3>
<p>surface wants to be closed The close event is sent by the compositor when the user wants the surface to be closed. This should be equivalent to the user clicking the close button in client-side decorations, if your application has any.</p>

<p>This is only a request that the user intends to close the window. The client may choose to ignore this request, or show a dialog to ask the user to save their data, etc.</p>
<p>Definition at line <b>1341</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void xdg_toplevel_t::configure (int32_t width, int32_t height, array_t const &amp; states, bool post = true)</h3>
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
<p>Definition at line <b>1336</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void xdg_toplevel_t::configure_bounds (int32_t width, int32_t height, bool post = true)</h3>
<p>recommended window geometry bounds</p>
<p><b>Parameters</b></p>
<p><i>width</i>
<br/>
<i>height</i></p>
<p>The configure_bounds event may be sent prior to a xdg_toplevel.configure event to communicate the bounds a window geometry size is recommended to constrain to.</p>

<p>The passed width and height are in surface coordinate space. If width and height are 0, it means bounds is unknown and equivalent to as if no configure_bounds event was ever sent for this surface.</p>

<p>The bounds can for example correspond to the size of a monitor excluding any panels or other shell components, so that a surface isn't created in a way that it cannot fit.</p>

<p>The bounds may change at any point, and in such a case, a new xdg_toplevel.configure_bounds will be sent, followed by xdg_toplevel.configure and xdg_surface.configure.</p>
<p>Definition at line <b>1346</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::string wayland::server::resource_t::get_class () [inherited]</h3>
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
<p>Interface version this resource has been constructed with.</p> <h3>std::function&lt; void()&gt; &amp; xdg_toplevel_t::on_destroy ()</h3>
<p>destroy the xdg_toplevel This request destroys the role surface and unmaps the surface; see &quot;Unmapping&quot; behavior in interface section for details.</p>
<p>Definition at line <b>1252</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(<b>seat_t</b>, uint32_t)&gt; &amp; xdg_toplevel_t::on_move ()</h3>
<p>start an interactive move</p>
<p><b>Parameters</b></p>
<p><i>seat</i> the wl_seat of the user event
<br/>
<i>serial</i> the serial of the user event</p>
<p>Start an interactive, user-driven move of the surface.</p>

<p>This request must be used in response to some sort of user action like a button press, key press, or touch down event. The passed serial is used to determine the type of interactive move (touch, pointer, etc).</p>

<p>The server may ignore move requests depending on the state of the surface (e.g. fullscreen or maximized), or if the passed serial is no longer valid.</p>

<p>If triggered, the surface will lose the focus of the device (wl_pointer, wl_touch, etc) used for the move. It is up to the compositor to visually indicate that the move is taking place, such as updating a pointer cursor, during the move. There is no guarantee that the device focus will return when the move is completed.</p>
<p>Definition at line <b>1282</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(<b>seat_t</b>, uint32_t, <b>xdg_toplevel_resize_edge</b>)&gt; &amp; xdg_toplevel_t::on_resize ()</h3>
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
<p>Definition at line <b>1288</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(std::string)&gt; &amp; xdg_toplevel_t::on_set_app_id ()</h3>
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
<p>Definition at line <b>1270</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(<b>output_t</b>)&gt; &amp; xdg_toplevel_t::on_set_fullscreen ()</h3>
<p>set the window as fullscreen on an output</p>
<p><b>Parameters</b></p>
<p><i>output</i></p>
<p>Make the surface fullscreen.</p>

<p>After requesting that the surface should be fullscreened, the compositor will respond by emitting a configure event. Whether the client is actually put into a fullscreen state is subject to compositor policies. The client must also acknowledge the configure when committing the new content (see ack_configure).</p>

<p>The output passed by the request indicates the client's preference as to which display it should be set fullscreen on. If this value is NULL, it's up to the compositor to choose which display will be used to map this surface.</p>

<p>If the surface doesn't cover the whole output, the compositor will position the surface in the center of the output and compensate with with border fill covering the rest of the output. The content of the border fill is undefined, but should be assumed to be in some way that attempts to blend into the surrounding area (e.g. solid black).</p>

<p>If the fullscreened surface is not opaque, the compositor must make sure that other screen content not part of the same surface tree (made up of subsurfaces, popups or similarly coupled surfaces) are not visible below the fullscreened surface.</p>
<p>Definition at line <b>1318</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t)&gt; &amp; xdg_toplevel_t::on_set_max_size ()</h3>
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
<p>Definition at line <b>1294</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; xdg_toplevel_t::on_set_maximized ()</h3>
<p>maximize the window Maximize the surface.</p>

<p>After requesting that the surface should be maximized, the compositor will respond by emitting a configure event. Whether this configure actually sets the window maximized is subject to compositor policies. The client must then update its content, drawing in the configured state. The client must also acknowledge the configure when committing the new content (see ack_configure).</p>

<p>It is up to the compositor to decide how and where to maximize the surface, for example which output and what region of the screen should be used.</p>

<p>If the surface was already maximized, the compositor will still emit a configure event with the &quot;maximized&quot; state.</p>

<p>If the surface is in a fullscreen state, this request has no direct effect. It may alter the state the surface is returned to when unmaximized unless overridden by the compositor.</p>
<p>Definition at line <b>1306</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(int32_t, int32_t)&gt; &amp; xdg_toplevel_t::on_set_min_size ()</h3>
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
<p>Definition at line <b>1300</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; xdg_toplevel_t::on_set_minimized ()</h3>
<p>set the window as minimized Request that the compositor minimize your surface. There is no way to know if the surface is currently minimized, nor is there any way to unset minimization on this surface.</p>

<p>If you are looking to throttle redrawing when minimized, please instead use the wl_surface.frame event for this, as this will also work with live previews on windows in Alt-Tab, Expose or similar compositor features.</p>
<p>Definition at line <b>1330</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(xdg_toplevel_t)&gt; &amp; xdg_toplevel_t::on_set_parent ()</h3>
<p>set the parent of this surface</p>
<p><b>Parameters</b></p>
<p><i>parent</i></p>
<p>Set the &quot;parent&quot; of this surface. This surface should be stacked above the parent surface and all other ancestor surfaces.</p>

<p>Parent windows should be set on dialogs, toolboxes, or other &quot;auxiliary&quot; surfaces, so that the parent is raised when the dialog is raised.</p>

<p>Setting a null parent for a child window removes any parent-child relationship for the child. Setting a null parent for a window which currently has no parent is a no-op.</p>

<p>If the parent is unmapped then its children are managed as though the parent of the now-unmapped parent has become the parent of this surface. If no parent exists for the now-unmapped parent then the children are managed as though they have no parent surface.</p>
<p>Definition at line <b>1258</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(std::string)&gt; &amp; xdg_toplevel_t::on_set_title ()</h3>
<p>set surface title</p>
<p><b>Parameters</b></p>
<p><i>title</i></p>
<p>Set a short title for the surface.</p>

<p>This string may be used to identify the surface in a task bar, window list, or other user interface elements provided by the compositor.</p>

<p>The string must be encoded in UTF-8.</p>
<p>Definition at line <b>1264</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void(<b>seat_t</b>, uint32_t, int32_t, int32_t)&gt; &amp; xdg_toplevel_t::on_show_window_menu ()</h3>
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
<p>Definition at line <b>1276</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; xdg_toplevel_t::on_unset_fullscreen ()</h3>
<p>unset the window as fullscreen Make the surface no longer fullscreen.</p>

<p>After requesting that the surface should be unfullscreened, the compositor will respond by emitting a configure event. Whether this actually removes the fullscreen state of the client is subject to compositor policies.</p>

<p>Making a surface unfullscreen sets states for the surface based on the following: the state(s) it may have had before becoming fullscreen any state(s) decided by the compositor any state(s) requested by the client while the surface was fullscreen</p>

<p>The compositor may include the previous window geometry dimensions in the configure event, if applicable.</p>

<p>The client must also acknowledge the configure when committing the new content (see ack_configure).</p>
<p>Definition at line <b>1324</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>std::function&lt; void()&gt; &amp; xdg_toplevel_t::on_unset_maximized ()</h3>
<p>unmaximize the window Unmaximize the surface.</p>

<p>After requesting that the surface should be unmaximized, the compositor will respond by emitting a configure event. Whether this actually un-maximizes the window is subject to compositor policies. If available and applicable, the compositor will include the window geometry dimensions the window had prior to being maximized in the configure event. The client must then update its content, drawing it in the configured state. The client must also acknowledge the configure when committing the new content (see ack_configure).</p>

<p>It is up to the compositor to position the surface after it was unmaximized; usually the position the surface had before maximizing, if applicable.</p>

<p>If the surface was already not maximized, the compositor will still emit a configure event without the &quot;maximized&quot; state.</p>

<p>If the surface is in a fullscreen state, this request has no direct effect. It may alter the state the surface is returned to when unmaximized unless overridden by the compositor.</p>
<p>Definition at line <b>1312</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void xdg_toplevel_t::post_invalid_resize_edge (std::string const &amp; msg)</h3>
<p>Post error: provided value is not a valid variant of the resize_edge enum.</p>
<p>Definition at line <b>1356</b> of file <b>wayland-server-protocol-extra.cpp</b>.</p> <h3>void wayland::server::resource_t::post_no_memory () const [inherited]</h3>
<p>Post &quot;not enough memory&quot; error to the client</p>

<p>If the compositor has not enough memory to fulfill a certail request of the client, this function can be called to notify the client of this circumstance.</p> <h3>bool wayland::server::resource_t::proxy_has_object () const [inherited]</h3>
<p>Check whether this wrapper actually wraps an object.</p>
<p><b>Returns</b></p>
<p>true if there is an underlying object, false if this wrapper is empty</p> <h2>Member Data Documentation</h2> <h3>std::uint32_t wayland::server::xdg_toplevel_t::close_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>close</b> function.</p>
<p>Definition at line <b>1751</b> of file <b>wayland-server-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::server::xdg_toplevel_t::configure_bounds_since_version = 4 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>configure_bounds</b> function.</p>
<p>Definition at line <b>1778</b> of file <b>wayland-server-protocol-extra.hpp</b>.</p> <h3>std::uint32_t wayland::server::xdg_toplevel_t::configure_since_version = 1 [static], [constexpr]</h3>
<p>Minimum protocol version required for the <b>configure</b> function.</p>
<p>Definition at line <b>1733</b> of file <b>wayland-server-protocol-extra.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
