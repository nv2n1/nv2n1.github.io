---
title: "wayland_server_shell_surface_resize(3)"
name: "wayland_server_shell_surface_resize"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_shell_surface_resize/"
description: "wayland::server::shell_surface_resize – edge values for resizing"
---

<p>wayland::server::shell_surface_resize – edge values for resizing</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Static Public Attributes</h3><p>static const wayland::detail::bitfield&lt; 4, 8 &gt; none no edge static const wayland::detail::bitfield&lt; 4, 8 &gt; top top edge static const wayland::detail::bitfield&lt; 4, 8 &gt; bottom bottom edge static const wayland::detail::bitfield&lt; 4, 8 &gt; left left edge static const wayland::detail::bitfield&lt; 4, 8 &gt; top_left top and left edges static const wayland::detail::bitfield&lt; 4, 8 &gt; bottom_left bottom and left edges static const wayland::detail::bitfield&lt; 4, 8 &gt; right right edge static const wayland::detail::bitfield&lt; 4, 8 &gt; top_right top and right edges static const wayland::detail::bitfield&lt; 4, 8 &gt; bottom_right bottom and right edges</p><h2>Detailed Description</h2>
<p>edge values for resizing</p>
<p>These values are used to indicate which edge of a surface is being dragged in a resize operation. The server may use this information to adapt its behavior, e.g. choose an appropriate cursor image.</p>
<p>Definition at line <b>2031</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Data Documentation</h2> <h3>const wayland::detail::bitfield&lt;4, 8&gt; wayland::server::shell_surface_resize::bottom [static]</h3>
<p>bottom edge</p>
<p>Definition at line <b>2042</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;4, 8&gt; wayland::server::shell_surface_resize::bottom_left [static]</h3>
<p>bottom and left edges</p>
<p>Definition at line <b>2048</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;4, 8&gt; wayland::server::shell_surface_resize::bottom_right [static]</h3>
<p>bottom and right edges</p>
<p>Definition at line <b>2054</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;4, 8&gt; wayland::server::shell_surface_resize::left [static]</h3>
<p>left edge</p>
<p>Definition at line <b>2044</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;4, 8&gt; wayland::server::shell_surface_resize::none [static]</h3>
<p>no edge</p>
<p>Definition at line <b>2038</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;4, 8&gt; wayland::server::shell_surface_resize::right [static]</h3>
<p>right edge</p>
<p>Definition at line <b>2050</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;4, 8&gt; wayland::server::shell_surface_resize::top [static]</h3>
<p>top edge</p>
<p>Definition at line <b>2040</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;4, 8&gt; wayland::server::shell_surface_resize::top_left [static]</h3>
<p>top and left edges</p>
<p>Definition at line <b>2046</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;4, 8&gt; wayland::server::shell_surface_resize::top_right [static]</h3>
<p>top and right edges</p>
<p>Definition at line <b>2052</b> of file <b>wayland-server-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
