---
title: "wayland_shell_surface_resize(3)"
name: "wayland_shell_surface_resize"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_shell_surface_resize/"
description: "wayland::shell_surface_resize – edge values for resizing"
---

<p>wayland::shell_surface_resize – edge values for resizing</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol.hpp&gt;</code></pre><h3>Static Public Attributes</h3><p>static const wayland::detail::bitfield&lt; 4, 8 &gt; none {0} no edge static const wayland::detail::bitfield&lt; 4, 8 &gt; top {1} top edge static const wayland::detail::bitfield&lt; 4, 8 &gt; bottom {2} bottom edge static const wayland::detail::bitfield&lt; 4, 8 &gt; left {4} left edge static const wayland::detail::bitfield&lt; 4, 8 &gt; top_left {5} top and left edges static const wayland::detail::bitfield&lt; 4, 8 &gt; bottom_left {6} bottom and left edges static const wayland::detail::bitfield&lt; 4, 8 &gt; right {8} right edge static const wayland::detail::bitfield&lt; 4, 8 &gt; top_right {9} top and right edges static const wayland::detail::bitfield&lt; 4, 8 &gt; bottom_right {10} bottom and right edges</p><h2>Detailed Description</h2>
<p>edge values for resizing</p>
<p>These values are used to indicate which edge of a surface is being dragged in a resize operation. The server may use this information to adapt its behavior, e.g. choose an appropriate cursor image.</p>
<p>Definition at line <b>1898</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h2>Member Data Documentation</h2> <h3>const bitfield&lt; 4, 8 &gt; shell_surface_resize::bottom {2} [static]</h3>
<p>bottom edge</p>
<p>Definition at line <b>1909</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 4, 8 &gt; shell_surface_resize::bottom_left {6} [static]</h3>
<p>bottom and left edges</p>
<p>Definition at line <b>1915</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 4, 8 &gt; shell_surface_resize::bottom_right {10} [static]</h3>
<p>bottom and right edges</p>
<p>Definition at line <b>1921</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 4, 8 &gt; shell_surface_resize::left {4} [static]</h3>
<p>left edge</p>
<p>Definition at line <b>1911</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 4, 8 &gt; shell_surface_resize::none {0} [static]</h3>
<p>no edge</p>
<p>Definition at line <b>1905</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 4, 8 &gt; shell_surface_resize::right {8} [static]</h3>
<p>right edge</p>
<p>Definition at line <b>1917</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 4, 8 &gt; shell_surface_resize::top {1} [static]</h3>
<p>top edge</p>
<p>Definition at line <b>1907</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 4, 8 &gt; shell_surface_resize::top_left {5} [static]</h3>
<p>top and left edges</p>
<p>Definition at line <b>1913</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 4, 8 &gt; shell_surface_resize::top_right {9} [static]</h3>
<p>top and right edges</p>
<p>Definition at line <b>1919</b> of file <b>wayland-client-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
