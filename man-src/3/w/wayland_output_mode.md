---
title: "wayland_output_mode(3)"
name: "wayland_output_mode"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_output_mode/"
description: "wayland::output_mode – mode information"
---

<p>wayland::output_mode – mode information</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol.hpp&gt;</code></pre><h3>Static Public Attributes</h3><p>static const wayland::detail::bitfield&lt; 2, 22 &gt; current {0x1} indicates this is the current mode static const wayland::detail::bitfield&lt; 2, 22 &gt; preferred {0x2} indicates this is the preferred mode</p><h2>Detailed Description</h2>
<p>mode information</p>
<p>These flags describe properties of an output mode. They are used in the flags bitfield of the mode event.</p>
<p>Definition at line <b>3765</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h2>Member Data Documentation</h2> <h3>const bitfield&lt; 2, 22 &gt; output_mode::current {0x1} [static]</h3>
<p>indicates this is the current mode</p>
<p>Definition at line <b>3772</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 2, 22 &gt; output_mode::preferred {0x2} [static]</h3>
<p>indicates this is the preferred mode</p>
<p>Definition at line <b>3774</b> of file <b>wayland-client-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
