---
title: "xreparentwindow(3)"
name: "xreparentwindow"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xreparentwindow/"
description: "XReparentWindow – reparent windows"
---

<p>XReparentWindow – reparent windows</p> <h2>SYNTAX</h2>
<p>int XReparentWindow(Display *<i>display</i>, Window <i>w</i>, Window <i>parent</i>, int <i>x</i>, int <i>y</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent window.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd> 
<dt><i>x</i></dt> 
<dd></dd> 
<dt><i>y</i></dt> 
<dd>Specify the x and y coordinates of the position in the new parent window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If the specified window is mapped, <b>XReparentWindow</b> automatically performs an <b>UnmapWindow</b> request on it, removes it from its current position in the hierarchy, and inserts it as the child of the specified parent. The window is placed in the stacking order on top with respect to sibling windows.</p>
<p>After reparenting the specified window, <b>XReparentWindow</b> causes the X server to generate a <b>ReparentNotify</b> event. The override_redirect member returned in this event is set to the window's corresponding attribute. Window manager clients usually should ignore this window if this member is set to <b>True</b>. Finally, if the specified window was originally mapped, the X server automatically performs a <b>MapWindow</b> request on it.</p>
<p>The X server performs normal exposure processing on formerly obscured windows. The X server might not generate <b>Expose</b> events for regions from the initial <b>UnmapWindow</b> request that are immediately obscured by the final <b>MapWindow</b> request. A <b>BadMatch</b> error results if:</p>
<ul> <li>The new parent window is not on the same screen as the old parent window.</li> <li>The new parent window is the specified window or an inferior of the specified window.</li> <li>The new parent is <b>InputOnly</b>, and the window is not.</li> <li>The specified window has a <b>ParentRelative</b> background, and the new parent window is not the same depth as the specified window.</li>
</ul>
<p><b>XReparentWindow</b> can generate <b>BadMatch</b> and <b>BadWindow</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xchangesaveset/">XChangeSaveSet</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
