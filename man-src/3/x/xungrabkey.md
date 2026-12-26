---
title: "xungrabkey(3)"
name: "xungrabkey"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xungrabkey/"
description: "XGrabKey, XUngrabKey – grab keyboard keys"
---

<p>XGrabKey, XUngrabKey – grab keyboard keys</p> <h2>SYNTAX</h2>
<p>int XGrabKey(Display *<i>display</i>, int <i>keycode</i>, unsigned int <i>modifiers</i>, Window <i>grab_window</i>, Bool <i>owner_events</i>, int <i>pointer_mode</i>, int <i>keyboard_mode</i>);</p>
<p>int XUngrabKey(Display *<i>display</i>, int <i>keycode</i>, unsigned int <i>modifiers</i>, Window <i>grab_window</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>grab_window</i></dt> 
<dd>Specifies the grab window.</dd> 
<dt><i>keyboard_mode</i></dt> 
<dd>Specifies further processing of keyboard events. You can pass <b>GrabModeSync</b> or <b>GrabModeAsync</b>.</dd> 
<dt><i>keycode</i></dt> 
<dd>Specifies the KeyCode or <b>AnyKey</b>.</dd> 
<dt><i>modifiers</i></dt> 
<dd>Specifies the set of keymasks or <b>AnyModifier</b>. The mask is the bitwise inclusive OR of the valid keymask bits.</dd> 
<dt><i>owner_events</i></dt> 
<dd>Specifies a Boolean value that indicates whether the keyboard events are to be reported as usual.</dd> 
<dt><i>pointer_mode</i></dt> 
<dd>Specifies further processing of pointer events. You can pass <b>GrabModeSync</b> or <b>GrabModeAsync</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XGrabKey</b> function establishes a passive grab on the keyboard. In the future, the keyboard is actively grabbed (as for <b>XGrabKeyboard</b>), the last-keyboard-grab time is set to the time at which the key was pressed (as transmitted in the <b>KeyPress</b> event), and the <b>KeyPress</b> event is reported if all of the following conditions are true:</p>
<ul> <li>The keyboard is not grabbed and the specified key (which can itself be a modifier key) is logically pressed when the specified modifier keys are logically down, and no other modifier keys are logically down.</li> <li>Either the grab_window is an ancestor of (or is) the focus window, or the grab_window is a descendant of the focus window and contains the pointer.</li> <li>A passive grab on the same key combination does not exist on any ancestor of grab_window.</li>
</ul>
<p>The interpretation of the remaining arguments is as for <b>XGrabKeyboard</b>. The active grab is terminated automatically when the logical state of the keyboard has the specified key released (independent of the logical state of the modifier keys), at which point a <b>KeyRelease</b> event is reported to the grabbing window.</p>
<p>Note that the logical state of a device (as seen by client applications) may lag the physical state if device event processing is frozen.</p>
<p>A modifiers argument of <b>AnyModifier</b> is equivalent to issuing the request for all possible modifier combinations (including the combination of no modifiers). It is not required that all modifiers specified have currently assigned KeyCodes. A keycode argument of <b>AnyKey</b> is equivalent to issuing the request for all possible KeyCodes. Otherwise, the specified keycode must be in the range specified by min_keycode and max_keycode in the connection setup, or a <b>BadValue</b> error results.</p>
<p>If some other client has issued a <b>XGrabKey</b> with the same key combination on the same window, a <b>BadAccess</b> error results. When using <b>AnyModifier</b> or <b>AnyKey</b>, the request fails completely, and a <b>BadAccess</b> error results (no grabs are established) if there is a conflicting grab for any combination.</p>
<p><b>XGrabKey</b> can generate <b>BadAccess</b>, <b>BadValue</b>, and <b>BadWindow</b> errors.</p>
<p>The <b>XUngrabKey</b> function releases the key combination on the specified window if it was grabbed by this client. It has no effect on an active grab. A modifiers of <b>AnyModifier</b> is equivalent to issuing the request for all possible modifier combinations (including the combination of no modifiers). A keycode argument of <b>AnyKey</b> is equivalent to issuing the request for all possible key codes.</p>
<p><b>XUngrabKey</b> can generate <b>BadValue</b> and <b>BadWindow</b> error.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAccess</b></dt> 
<dd>A client attempted to grab a key/button combination already grabbed by another client.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xallowevents/">XAllowEvents</a></b>(3), <b><a href="/docs/linux/man/3-xgrabbutton/">XGrabButton</a></b>(3), <b><a href="/docs/linux/man/3-xgrabkeyboard/">XGrabKeyboard</a></b>(3), <b><a href="/docs/linux/man/3-xgrabpointer/">XGrabPointer</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
