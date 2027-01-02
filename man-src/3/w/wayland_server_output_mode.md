---
title: "wayland_server_output_mode(3)"
name: "wayland_server_output_mode"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_output_mode/"
description: "wayland::server::output_mode – mode information"
---

<p>wayland::server::output_mode – mode information</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Static Public Attributes</h3><p>static const wayland::detail::bitfield&lt; 2, 22 &gt; current indicates this is the current mode static const wayland::detail::bitfield&lt; 2, 22 &gt; preferred indicates this is the preferred mode</p><h2>Detailed Description</h2>
<p>mode information</p>
<p>These flags describe properties of an output mode. They are used in the flags bitfield of the mode event.</p>
<p>Definition at line <b>4022</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Data Documentation</h2> <h3>const wayland::detail::bitfield&lt;2, 22&gt; wayland::server::output_mode::current [static]</h3>
<p>indicates this is the current mode</p>
<p>Definition at line <b>4029</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;2, 22&gt; wayland::server::output_mode::preferred [static]</h3>
<p>indicates this is the preferred mode</p>
<p>Definition at line <b>4031</b> of file <b>wayland-server-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
