---
title: "xungrabkeyboard(3)"
name: "xungrabkeyboard"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xungrabkeyboard/"
description: "XGrabKeyboard, XUngrabKeyboard – grab the keyboard"
---

<p>XGrabKeyboard, XUngrabKeyboard – grab the keyboard</p> <h2>SYNTAX</h2>
<p>int XGrabKeyboard(Display *<i>display</i>, Window <i>grab_window</i>, Bool <i>owner_events</i>, int <i>pointer_mode</i>, int <i>keyboard_mode</i>, Time <i>time</i>);</p>
<p>int XUngrabKeyboard(Display *<i>display</i>, Time <i>time</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>grab_window</i></dt> 
<dd>Specifies the grab window.</dd> 
<dt><i>keyboard_mode</i></dt> 
<dd>Specifies further processing of keyboard events. You can pass <b>GrabModeSync</b> or <b>GrabModeAsync</b>.</dd> 
<dt><i>owner_events</i></dt> 
<dd>Specifies a Boolean value that indicates whether the keyboard events are to be reported as usual.</dd> 
<dt><i>pointer_mode</i></dt> 
<dd>Specifies further processing of pointer events. You can pass <b>GrabModeSync</b> or <b>GrabModeAsync</b>.</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the time. You can pass either a timestamp or <b>CurrentTime</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XGrabKeyboard</b> function actively grabs control of the keyboard and generates <b>FocusIn</b> and <b>FocusOut</b> events. Further key events are reported only to the grabbing client. <b>XGrabKeyboard</b> overrides any active keyboard grab by this client. If owner_events is <b>False</b>, all generated key events are reported with respect to grab_window. If owner_events is <b>True</b> and if a generated key event would normally be reported to this client, it is reported normally; otherwise, the event is reported with respect to the grab_window. Both <b>KeyPress</b> and <b>KeyRelease</b> events are always reported, independent of any event selection made by the client.</p>
<p>If the keyboard_mode argument is <b>GrabModeAsync</b>, keyboard event processing continues as usual. If the keyboard is currently frozen by this client, then processing of keyboard events is resumed. If the keyboard_mode argument is <b>GrabModeSync</b>, the state of the keyboard (as seen by client applications) appears to freeze, and the X server generates no further keyboard events until the grabbing client issues a releasing <b>XAllowEvents</b> call or until the keyboard grab is released. Actual keyboard changes are not lost while the keyboard is frozen; they are simply queued in the server for later processing.</p>
<p>If pointer_mode is <b>GrabModeAsync</b>, pointer event processing is unaffected by activation of the grab. If pointer_mode is <b>GrabModeSync</b>, the state of the pointer (as seen by client applications) appears to freeze, and the X server generates no further pointer events until the grabbing client issues a releasing <b>XAllowEvents</b> call or until the keyboard grab is released. Actual pointer changes are not lost while the pointer is frozen; they are simply queued in the server for later processing.</p>
<p>If the keyboard is actively grabbed by some other client, <b>XGrabKeyboard</b> fails and returns <b>AlreadyGrabbed</b>. If grab_window is not viewable, it fails and returns <b>GrabNotViewable</b>. If the keyboard is frozen by an active grab of another client, it fails and returns <b>GrabFrozen</b>. If the specified time is earlier than the last-keyboard-grab time or later than the current X server time, it fails and returns <b>GrabInvalidTime</b>. Otherwise, the last-keyboard-grab time is set to the specified time (<b>CurrentTime</b> is replaced by the current X server time).</p>
<p><b>XGrabKeyboard</b> can generate <b>BadValue</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XUngrabKeyboard</b> function releases the keyboard and any queued events if this client has it actively grabbed from either <b>XGrabKeyboard</b> or <b>XGrabKey</b>. <b>XUngrabKeyboard</b> does not release the keyboard and any queued events if the specified time is earlier than the last-keyboard-grab time or is later than the current X server time. It also generates <b>FocusIn</b> and <b>FocusOut</b> events. The X server automatically performs an <b>UngrabKeyboard</b> request if the event window for an active keyboard grab becomes not viewable.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xallowevents/">XAllowEvents</a></b>(3), <b><a href="/docs/linux/man/3-xgrabbutton/">XGrabButton</a></b>(3), <b><a href="/docs/linux/man/3-xgrabkey/">XGrabKey</a></b>(3), <b><a href="/docs/linux/man/3-xgrabpointer/">XGrabPointer</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
