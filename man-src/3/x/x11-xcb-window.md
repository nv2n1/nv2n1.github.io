---
title: "X11::XCB::Window(3)"
name: "x11-xcb-window"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-xcb-window/"
description: "X11::XCB::Window – represents an X11 window"
---

<p>X11::XCB::Window – represents an X11 window</p> <h2>METHODS</h2> <h3>rect</h3>
<p>As long as the window is not mapped, this returns the planned geometry. As soon as the window is mapped, this returns its geometry <b>including</b> the window decorations.</p>
<p>Thus, after the window is mapped, every time you access &quot;rect&quot;, the geometry will be determined by querying X11 about it, thus generating at least 1 round- trip for non-reparenting window managers and two or more round-trips for reparenting window managers.</p>
<p>In scalar context it returns only the window’s geometry, in list context it returns the window’s geometry and the geometry of the top window (the one containing this window but the first one under the root window in hierarchy).</p> <h3>attributes</h3>
<p>Returns the X11 attributes of this window.</p> <h3>map</h3>
<p>Maps the window on the screen, that is, makes it visible.</p> <h3>unmap</h3>
<p>The opposite of map, that is, makes your window invisible.</p> <h3>destroy</h3>
<p>Destroys the window completely</p> <h3>mapped</h3>
<p>Returns whether the window is actually mapped (no internal state, but gets the window attributes from X11 and checks for MAP_STATE_VIEWABLE).</p> <h3>create_child(options)</h3>
<p>Creates a new &quot;X11::XCB::Window&quot; as a child window of the current window.</p> <h3>add_hint($hint)</h3>
<p>Adds the given $hint (one of &quot;urgency&quot;) to the window’s set of hints.</p> <h3>delete_hint($hint)</h3>
<p>Opposite of add_hint.</p> <h3>warp_pointer($x, $y)</h3>
<p>Moves the pointer to the offsets ($x, $y) relative to the origin of the window on which it is called. If $x and $y are undef, moves the pointer into the center of the window.</p> <h3>state</h3>
<p>Returns the WM_STATE of this window (normal, withdrawn, iconic).</p>
