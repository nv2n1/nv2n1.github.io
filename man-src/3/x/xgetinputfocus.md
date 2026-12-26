---
title: "xgetinputfocus(3)"
name: "xgetinputfocus"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgetinputfocus/"
description: "XSetInputFocus, XGetInputFocus – control input focus"
---

<p>XSetInputFocus, XGetInputFocus – control input focus</p> <h2>SYNTAX</h2>
<p>int XSetInputFocus(Display *<i>display</i>, Window <i>focus</i>, int <i>revert_to</i>, Time <i>time</i>);</p>
<p>int XGetInputFocus(Display *<i>display</i>, Window *<i>focus_return</i>, int *<i>revert_to_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>focus</i></dt> 
<dd>Specifies the window, <b>PointerRoot</b>, or <b>None</b>.</dd> 
<dt><i>focus_return</i></dt> 
<dd>Returns the focus window, <b>PointerRoot</b>, or <b>None</b>.</dd> 
<dt><i>revert_to</i></dt> 
<dd>Specifies where the input focus reverts to if the window becomes not viewable. You can pass <b>RevertToParent</b>, <b>RevertToPointerRoot</b>, or <b>RevertToNone</b>.</dd> 
<dt><i>revert_to_return</i></dt> 
<dd>Returns the current focus state (<b>RevertToParent</b>, <b>RevertToPointerRoot</b>, or <b>RevertToNone</b>).</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the time. You can pass either a timestamp or <b>CurrentTime</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetInputFocus</b> function changes the input focus and the last-focus-change time. It has no effect if the specified time is earlier than the current last-focus-change time or is later than the current X server time. Otherwise, the last-focus-change time is set to the specified time (<b>CurrentTime</b> is replaced by the current X server time). <b>XSetInputFocus</b> causes the X server to generate <b>FocusIn</b> and <b>FocusOut</b> events.</p>
<p>Depending on the focus argument, the following occurs:</p>
<ul> <li>If focus is <b>None</b>, all keyboard events are discarded until a new focus window is set, and the revert_to argument is ignored.</li> <li>If focus is a window, it becomes the keyboard's focus window. If a generated keyboard event would normally be reported to this window or one of its inferiors, the event is reported as usual. Otherwise, the event is reported relative to the focus window.</li> <li>If focus is <b>PointerRoot</b>, the focus window is dynamically taken to be the root window of whatever screen the pointer is on at each keyboard event. In this case, the revert_to argument is ignored.</li>
</ul>
<p>The specified focus window must be viewable at the time <b>XSetInputFocus</b> is called, or a <b>BadMatch</b> error results. If the focus window later becomes not viewable, the X server evaluates the revert_to argument to determine the new focus window as follows:</p>
<ul> <li>If revert_to is <b>RevertToParent</b>, the focus reverts to the parent (or the closest viewable ancestor), and the new revert_to value is taken to be <b>RevertToNone</b>.</li> <li>If revert_to is <b>RevertToPointerRoot</b> or <b>RevertToNone</b>, the focus reverts to <b>PointerRoot</b> or <b>None</b>, respectively. When the focus reverts, the X server generates <b>FocusIn</b> and <b>FocusOut</b> events, but the last-focus-change time is not affected.</li>
</ul>
<p><b>XSetInputFocus</b> can generate <b>BadMatch</b>, <b>BadValue</b>, and <b>BadWindow</b> errors.</p>
<p>The <b>XGetInputFocus</b> function returns the focus window and the current focus state.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xwarppointer/">XWarpPointer</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
