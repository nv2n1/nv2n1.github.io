---
title: "wayland_seat_capability(3)"
name: "wayland_seat_capability"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_seat_capability/"
description: "wayland::seat_capability – seat capability bitmask"
---

<p>wayland::seat_capability – seat capability bitmask</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol.hpp&gt;</code></pre><h3>Static Public Attributes</h3><p>static const wayland::detail::bitfield&lt; 3, 12 &gt; pointer {1} the seat has pointer devices static const wayland::detail::bitfield&lt; 3, 12 &gt; keyboard {2} the seat has one or more keyboards static const wayland::detail::bitfield&lt; 3, 12 &gt; touch {4} the seat has touch devices</p><h2>Detailed Description</h2>
<p>seat capability bitmask</p>
<p>This is a bitmask of capabilities this seat has; if a member is set, then it is present on the seat.</p>
<p>Definition at line <b>2651</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h2>Member Data Documentation</h2> <h3>const bitfield&lt; 3, 12 &gt; seat_capability::keyboard {2} [static]</h3>
<p>the seat has one or more keyboards</p>
<p>Definition at line <b>2660</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 3, 12 &gt; seat_capability::pointer {1} [static]</h3>
<p>the seat has pointer devices</p>
<p>Definition at line <b>2658</b> of file <b>wayland-client-protocol.hpp</b>.</p> <h3>const bitfield&lt; 3, 12 &gt; seat_capability::touch {4} [static]</h3>
<p>the seat has touch devices</p>
<p>Definition at line <b>2662</b> of file <b>wayland-client-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
