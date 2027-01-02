---
title: "wayland_server_output_transform(3)"
name: "wayland_server_output_transform"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_output_transform/"
description: "wayland::server::output_transform – transform from framebuffer to output"
---

<p>wayland::server::output_transform – transform from framebuffer to output</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Static Public Attributes</h3><p>static const wayland::detail::bitfield&lt; 3, 21 &gt; normal no transform static const wayland::detail::bitfield&lt; 3, 21 &gt; _90 90 degrees counter-clockwise static const wayland::detail::bitfield&lt; 3, 21 &gt; _180 180 degrees counter-clockwise static const wayland::detail::bitfield&lt; 3, 21 &gt; _270 270 degrees counter-clockwise static const wayland::detail::bitfield&lt; 3, 21 &gt; flipped 180 degree flip around a vertical axis static const wayland::detail::bitfield&lt; 3, 21 &gt; flipped_90 flip and rotate 90 degrees counter-clockwise static const wayland::detail::bitfield&lt; 3, 21 &gt; flipped_180 flip and rotate 180 degrees counter-clockwise static const wayland::detail::bitfield&lt; 3, 21 &gt; flipped_270 flip and rotate 270 degrees counter-clockwise</p><h2>Detailed Description</h2>
<p>transform from framebuffer to output</p>
<p>This describes the transform that a compositor will apply to a surface to compensate for the rotation or mirroring of an output device.</p>

<p>The flipped values correspond to an initial flip around a vertical axis followed by rotation.</p>

<p>The purpose is mainly to allow clients to render accordingly and tell the compositor, so that for fullscreen surfaces, the compositor will still be able to scan out directly from client surfaces.</p>
<p>Definition at line <b>3992</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Data Documentation</h2> <h3>const wayland::detail::bitfield&lt;3, 21&gt; wayland::server::output_transform::_180 [static]</h3>
<p>180 degrees counter-clockwise</p>
<p>Definition at line <b>4003</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;3, 21&gt; wayland::server::output_transform::_270 [static]</h3>
<p>270 degrees counter-clockwise</p>
<p>Definition at line <b>4005</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;3, 21&gt; wayland::server::output_transform::_90 [static]</h3>
<p>90 degrees counter-clockwise</p>
<p>Definition at line <b>4001</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;3, 21&gt; wayland::server::output_transform::flipped [static]</h3>
<p>180 degree flip around a vertical axis</p>
<p>Definition at line <b>4007</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;3, 21&gt; wayland::server::output_transform::flipped_180 [static]</h3>
<p>flip and rotate 180 degrees counter-clockwise</p>
<p>Definition at line <b>4011</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;3, 21&gt; wayland::server::output_transform::flipped_270 [static]</h3>
<p>flip and rotate 270 degrees counter-clockwise</p>
<p>Definition at line <b>4013</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;3, 21&gt; wayland::server::output_transform::flipped_90 [static]</h3>
<p>flip and rotate 90 degrees counter-clockwise</p>
<p>Definition at line <b>4009</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;3, 21&gt; wayland::server::output_transform::normal [static]</h3>
<p>no transform</p>
<p>Definition at line <b>3999</b> of file <b>wayland-server-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
