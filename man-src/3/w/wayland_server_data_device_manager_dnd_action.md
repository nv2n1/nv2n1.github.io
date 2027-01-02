---
title: "wayland_server_data_device_manager_dnd_action(3)"
name: "wayland_server_data_device_manager_dnd_action"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_data_device_manager_dnd_action/"
description: "wayland::server::data_device_manager_dnd_action – drag and drop actions"
---

<p>wayland::server::data_device_manager_dnd_action – drag and drop actions</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol.hpp&gt;</code></pre><h3>Static Public Attributes</h3><p>static const wayland::detail::bitfield&lt; 3, 6 &gt; none no action static const wayland::detail::bitfield&lt; 3, 6 &gt; copy copy action static const wayland::detail::bitfield&lt; 3, 6 &gt; move move action static const wayland::detail::bitfield&lt; 3, 6 &gt; ask ask action</p><h2>Detailed Description</h2>
<p>drag and drop actions</p>
<p>This is a bitmask of the available/preferred actions in a drag-and-drop operation.</p>

<p>In the compositor, the selected action is a result of matching the actions offered by the source and destination sides. &quot;action&quot; events with a &quot;none&quot; action will be sent to both source and destination if there is no match. All further checks will effectively happen on (source actions ∩ destination actions).</p>

<p>In addition, compositors may also pick different actions in reaction to key modifiers being pressed. One common design that is used in major toolkits (and the behavior recommended for compositors) is:</p>

<ul> <li>If no modifiers are pressed, the first match (in bit order) will be used.</li> <li>Pressing Shift selects &quot;move&quot;, if enabled in the mask.</li> <li>Pressing Control selects &quot;copy&quot;, if enabled in the mask.</li>
</ul>
<p>Behavior beyond that is considered implementation-dependent. Compositors may for example bind other modifiers (like Alt/Meta) or drags initiated with other buttons than BTN_LEFT to specific actions (e.g. &quot;ask&quot;).</p>
<p>Definition at line <b>1639</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h2>Member Data Documentation</h2> <h3>const wayland::detail::bitfield&lt;3, 6&gt; wayland::server::data_device_manager_dnd_action::ask [static]</h3>
<p>ask action</p>
<p>Definition at line <b>1652</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;3, 6&gt; wayland::server::data_device_manager_dnd_action::copy [static]</h3>
<p>copy action</p>
<p>Definition at line <b>1648</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;3, 6&gt; wayland::server::data_device_manager_dnd_action::move [static]</h3>
<p>move action</p>
<p>Definition at line <b>1650</b> of file <b>wayland-server-protocol.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;3, 6&gt; wayland::server::data_device_manager_dnd_action::none [static]</h3>
<p>no action</p>
<p>Definition at line <b>1646</b> of file <b>wayland-server-protocol.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
