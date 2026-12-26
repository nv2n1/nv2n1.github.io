---
title: "xungrabbutton(3)"
name: "xungrabbutton"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xungrabbutton/"
description: "XGrabButton, XUngrabButton – grab pointer buttons"
---

<p>XGrabButton, XUngrabButton – grab pointer buttons</p> <h2>SYNTAX</h2>
<p>int XGrabButton(Display *<i>display</i>, unsigned int <i>button</i>, unsigned int <i>modifiers</i>, Window <i>grab_window</i>, Bool <i>owner_events</i>, unsigned int <i>event_mask</i>, int <i>pointer_mode</i>, <i>keyboard_mode</i>, Window <i>confine_to</i>, Cursor <i>cursor</i>);</p>
<p>int XUngrabButton(Display *<i>display</i>, unsigned int <i>button</i>, unsigned int <i>modifiers</i>, Window <i>grab_window</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>button</i></dt> 
<dd>Specifies the pointer button that is to be grabbed or released or <b>AnyButton</b>.</dd> 
<dt><i>confine_to</i></dt> 
<dd>Specifies the window to confine the pointer in or <b>None</b>.</dd> 
<dt><i>cursor</i></dt> 
<dd>Specifies the cursor that is to be displayed or <b>None</b>.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>event_mask</i></dt> 
<dd>Specifies which pointer events are reported to the client. The mask is the bitwise inclusive OR of the valid pointer event mask bits.</dd> 
<dt><i>grab_window</i></dt> 
<dd>Specifies the grab window.</dd> 
<dt><i>keyboard_mode</i></dt> 
<dd>Specifies further processing of keyboard events. You can pass <b>GrabModeSync</b> or <b>GrabModeAsync</b>.</dd> 
<dt><i>modifiers</i></dt> 
<dd>Specifies the set of keymasks or <b>AnyModifier</b>. The mask is the bitwise inclusive OR of the valid keymask bits.</dd> 
<dt><i>owner_events</i></dt> 
<dd>Specifies a Boolean value that indicates whether the pointer events are to be reported as usual or reported with respect to the grab window if selected by the event mask.</dd> 
<dt><i>pointer_mode</i></dt> 
<dd>Specifies further processing of pointer events. You can pass <b>GrabModeSync</b> or <b>GrabModeAsync</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XGrabButton</b> function establishes a passive grab. In the future, the pointer is actively grabbed (as for <b>XGrabPointer</b>), the last-pointer-grab time is set to the time at which the button was pressed (as transmitted in the <b>ButtonPress</b> event), and the <b>ButtonPress</b> event is reported if all of the following conditions are true:</p>
<ul> <li>The pointer is not grabbed, and the specified button is logically pressed when the specified modifier keys are logically down, and no other buttons or modifier keys are logically down.</li> <li>The grab_window contains the pointer.</li> <li>The confine_to window (if any) is viewable.</li> <li>A passive grab on the same button/key combination does not exist on any ancestor of grab_window.</li>
</ul>
<p>The interpretation of the remaining arguments is as for <b>XGrabPointer</b>. The active grab is terminated automatically when the logical state of the pointer has all buttons released (independent of the state of the logical modifier keys), at which point a <b>ButtonRelease</b> event is reported to the grabbing window.</p>
<p>Note that the logical state of a device (as seen by client applications) may lag the physical state if device event processing is frozen.</p>
<p>This request overrides all previous grabs by the same client on the same button/key combinations on the same window. A modifiers of <b>AnyModifier</b> is equivalent to issuing the grab request for all possible modifier combinations (including the combination of no modifiers). It is not required that all modifiers specified have currently assigned KeyCodes. A button of <b>AnyButton</b> is equivalent to issuing the request for all possible buttons. Otherwise, it is not required that the specified button currently be assigned to a physical button.</p>
<p>If some other client has already issued a <b>XGrabButton</b> with the same button/key combination on the same window, a <b>BadAccess</b> error results. When using <b>AnyModifier</b> or <b>AnyButton</b>, the request fails completely, and a <b>BadAccess</b> error results (no grabs are established) if there is a conflicting grab for any combination. <b>XGrabButton</b> has no effect on an active grab.</p>
<p><b>XGrabButton</b> can generate <b>BadCursor</b>, <b>BadValue</b>, and <b>BadWindow</b> errors.</p>
<p>The <b>XUngrabButton</b> function releases the passive button/key combination on the specified window if it was grabbed by this client. A modifiers of <b>AnyModifier</b> is equivalent to issuing the ungrab request for all possible modifier combinations, including the combination of no modifiers. A button of <b>AnyButton</b> is equivalent to issuing the request for all possible buttons. <b>XUngrabButton</b> has no effect on an active grab.</p>
<p><b>XUngrabButton</b> can generate <b>BadValue</b> and <b>BadWindow</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadCursor</b></dt> 
<dd>A value for a Cursor argument does not name a defined Cursor.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xallowevents/">XAllowEvents</a></b>(3), <b><a href="/docs/linux/man/3-xgrabpointer/">XGrabPointer</a></b>(3), <b><a href="/docs/linux/man/3-xgrabkey/">XGrabKey</a></b>(3), <b><a href="/docs/linux/man/3-xgrabkeyboard/">XGrabKeyboard</a></b>(3), <br/> <i>Xlib - C Language X Interface</i></p>
