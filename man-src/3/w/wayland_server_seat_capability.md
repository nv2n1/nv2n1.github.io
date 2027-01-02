---
title: "wayland_server_seat_capability(3)"
name: "wayland_server_seat_capability"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_seat_capability/"
description: "wayland::server::seat_capability – seat capability bitmask"
---

<p>wayland::server::seat_capability – seat capability bitmask</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Static Public Attributes</h3><p>static const wayland::detail::bitfield&lt; 3, 12 &gt; pointer the seat has pointer devices static const wayland::detail::bitfield&lt; 3, 12 &gt; keyboard the seat has one or more keyboards static const wayland::detail::bitfield&lt; 3, 12 &gt; touch the seat has touch devices</p><h2>Detailed Description</h2>
<p>seat capability bitmask</p>
<p>This is a bitmask of capabilities this seat has; if a member is set, then it is present on the seat.</p>
<p>Definition at line <b>2772</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Data Documentation</h2> <h3>const wayland::detail::bitfield&lt;3, 12&gt; wayland::server::seat_capability::keyboard [static]</h3>
<p>the seat has one or more keyboards</p>
<p>Definition at line <b>2781</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;3, 12&gt; wayland::server::seat_capability::pointer [static]</h3>
<p>the seat has pointer devices</p>
<p>Definition at line <b>2779</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;3, 12&gt; wayland::server::seat_capability::touch [static]</h3>
<p>the seat has touch devices</p>
<p>Definition at line <b>2783</b> of file <b>wayland-server-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
