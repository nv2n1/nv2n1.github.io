---
title: "wayland_output_transform(3)"
name: "wayland_output_transform"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_output_transform/"
description: "wayland::output_transform – transform from framebuffer to output"
---

<p>wayland::output_transform – transform from framebuffer to output</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol.hpp&gt;</code></pre><h3>Static Public Attributes</h3><p>static const wayland::detail::bitfield&lt; 3, 21 &gt; normal {0} no transform static const wayland::detail::bitfield&lt; 3, 21 &gt; _90 {1} 90 degrees counter-clockwise static const wayland::detail::bitfield&lt; 3, 21 &gt; _180 {2} 180 degrees counter-clockwise static const wayland::detail::bitfield&lt; 3, 21 &gt; _270 {3} 270 degrees counter-clockwise static const wayland::detail::bitfield&lt; 3, 21 &gt; flipped {4} 180 degree flip around a vertical axis static const wayland::detail::bitfield&lt; 3, 21 &gt; flipped_90 {5} flip and rotate 90 degrees counter-clockwise static const wayland::detail::bitfield&lt; 3, 21 &gt; flipped_180 {6} flip and rotate 180 degrees counter-clockwise static const wayland::detail::bitfield&lt; 3, 21 &gt; flipped_270 {7} flip and rotate 270 degrees counter-clockwise</p><h2>Detailed Description</h2>
<p>transform from framebuffer to output</p>
<p>This describes the transform that a compositor will apply to a surface to compensate for the rotation or mirroring of an output device.</p>

<p>The flipped values correspond to an initial flip around a vertical axis followed by rotation.</p>

<p>The purpose is mainly to allow clients to render accordingly and tell the compositor, so that for fullscreen surfaces, the compositor will still be able to scan out directly from client surfaces.</p>
<p>Definition at line <b>3735</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h2>Member Data Documentation</h2> <h3>const bitfield&lt; 3, 21 &gt; output_transform::_180 {2} [static]</h3>
<p>180 degrees counter-clockwise</p>
<p>Definition at line <b>3746</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 3, 21 &gt; output_transform::_270 {3} [static]</h3>
<p>270 degrees counter-clockwise</p>
<p>Definition at line <b>3748</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 3, 21 &gt; output_transform::_90 {1} [static]</h3>
<p>90 degrees counter-clockwise</p>
<p>Definition at line <b>3744</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 3, 21 &gt; output_transform::flipped {4} [static]</h3>
<p>180 degree flip around a vertical axis</p>
<p>Definition at line <b>3750</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 3, 21 &gt; output_transform::flipped_180 {6} [static]</h3>
<p>flip and rotate 180 degrees counter-clockwise</p>
<p>Definition at line <b>3754</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 3, 21 &gt; output_transform::flipped_270 {7} [static]</h3>
<p>flip and rotate 270 degrees counter-clockwise</p>
<p>Definition at line <b>3756</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 3, 21 &gt; output_transform::flipped_90 {5} [static]</h3>
<p>flip and rotate 90 degrees counter-clockwise</p>
<p>Definition at line <b>3752</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 3, 21 &gt; output_transform::normal {0} [static]</h3>
<p>no transform</p>
<p>Definition at line <b>3742</b> of file <b>wayland-client-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
