---
title: "wayland_xdg_positioner_constraint_adjustment(3)"
name: "wayland_xdg_positioner_constraint_adjustment"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_xdg_positioner_constraint_adjustment/"
description: "wayland::xdg_positioner_constraint_adjustment – constraint adjustments"
---

<p>wayland::xdg_positioner_constraint_adjustment – constraint adjustments</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-extra.hpp&gt;</code></pre><h2>Detailed Description</h2>
<p>constraint adjustments</p>
<p>The constraint adjustment value define ways the compositor will adjust the position of the surface, if the unadjusted position would result in the surface being partly constrained.</p>

<p>Whether a surface is considered 'constrained' is left to the compositor to determine. For example, the surface may be partly outside the compositor's defined 'work area', thus necessitating the child surface's position be adjusted until it is entirely inside the work area.</p>

<p>The adjustments can be combined, according to a defined precedence: 1) Flip, 2) Slide, 3) Resize.</p>
<p>Definition at line <b>937</b> of file <b>wayland-client-protocol-extra.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
