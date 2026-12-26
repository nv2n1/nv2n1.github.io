---
title: "xtungrabkeyboard(3)"
name: "xtungrabkeyboard"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtungrabkeyboard/"
description: "XtGrabKey, XtUngrabKey, XtGrabKeyboard, XtUngrabKeyboard, XtGrabButton, XtUngrabButton, XtGrabPointer, XtUngrabPointer – manage grabs"
---

<p>XtGrabKey, XtUngrabKey, XtGrabKeyboard, XtUngrabKeyboard, XtGrabButton, XtUngrabButton, XtGrabPointer, XtUngrabPointer – manage grabs</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtGrabKey(Widget <i>widget</i>, KeyCode <i>keycode</i>, Modifiers <i>modifiers</i>, Boolean <i>owner_events</i>, int <i>pointer_mode</i>, int <i>keyboard_mode</i>);</p>
<p>void XtUngrabKey(Widget <i>widget</i>, KeyCode <i>keycode</i>, Modifiers <i>modifiers</i>);</p>
<p>int XtGrabKeyboard(Widget <i>widget</i>, Boolean <i>owner_events</i>, int <i>pointer_mode</i>, int <i>keyboard_mode</i>, Time <i>time</i>);</p>
<p>void XtUngrabKeyboard(Widget <i>widget</i>, Time <i>time</i>);</p>
<p>void XtGrabButton(Widget <i>widget</i>, int <i>button</i>, Modifiers <i>modifiers</i>, Boolean <i>owner_events</i>, unsigned int <i>event_mask</i>, int <i>pointer_mode</i>, int <i>keyboard_mode</i>, Window <i>confine_to</i>, Cursor <i>cursor</i>);</p>
<p>void XtUngrabButton(Widget <i>widget</i>, unsigned <i>button</i>, Modifiers <i>modifiers</i>);</p>
<p>int XtGrabPointer(Widget <i>widget</i>, Boolean <i>owner_events</i>, unsigned int <i>event_mask</i>, int <i>pointer_mode</i>, int <i>keyboard_mode</i>, Window <i>confine_to</i>, Cursor <i>cursor</i>, Time <i>time</i>);</p>
<p>void XtUngrabPointer(Widget <i>widget</i>, Time <i>time</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the widget in whose window the grab will occur. Must be of class Core or a subclass thereof.  </dd> 
<dt><i>keycode</i></dt> 
<dd></dd> 
<dt><i>modifiers</i></dt> 
<dd></dd> 
<dt><i>owner_events</i></dt> 
<dd></dd> 
<dt><i>pointer_mode</i></dt> 
<dd></dd> 
<dt><i>keyboard_mode</i></dt> 
<dd></dd> 
<dt><i>time</i></dt> 
<dd></dd> 
<dt><i>button</i></dt> 
<dd></dd> 
<dt><i>confine_to</i></dt> 
<dd></dd> 
<dt><i>cursor</i></dt> 
<dd>Specifies arguments to the associated Xlib function call.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtGrabKey</b> calls <b>XGrabKey</b> specifying the widget's window as the grab window if the widget is realized. The remaining arguments are exactly as for <b>XGrabKey</b>. If the widget is not realized, or is later unrealized, the call to <b>XGrabKey</b> will be performed (again) when the widget is realized and its window becomes mapped. In the future, if <b>XtDispatchEvent</b> is called with a <b>KeyPress</b> event matching the specified keycode and modifiers (which may be <b>AnyKey</b> or <b>AnyModifier</b>, respectively) for the widget's window, the Intrinsics will call <b>XtUngrabKeyboard</b> with the timestamp from the <b>KeyPress</b> event if either of the following conditions is true:</p>
<ul> <li>There is a modal cascade and the widget is not in the active subset of the cascade and the keyboard was not previously grabbed, or</li> <li><b>XFilterEvent</b> returns <b>True</b>.</li>
</ul>
<p><b>XtUngrabKey</b> calls <b>XUngrabKey</b> specifying the widget's window as the ungrab window if the widget is realized. The remaining arguments are exactly as for <b>XUngrabKey</b>. If the widget is not realized, <b>XtUngrabKey</b> removes a deferred <b>XtGrabKey</b> request, if any, for the specified widget, keycode, and modifiers.</p>
<p>If the specified widget is realized <b>XtGrabKeyboard</b> calls <b>XGrabKeyboard</b> specifying the widget's window as the grab window. The remaining arguments and return value are exactly as for <b>XGrabKeyboard</b>. If the widget is not realized, <b>XtGrabKeyboard</b> immediately returns <b>GrabNotViewable</b>. No future ungrab is implied by <b>XtGrabKeyboard</b>.</p>
<p><b>XtUngrabKeyboard</b> calls <b>XUngrabKeyboard</b> with the specified time.</p>
<p><b>XtGrabButton</b> calls <b>XGrabButton</b> specifying the widget's window as the grab window if the widget is realized. The remaining arguments are exactly as for <b>XGrabButton</b>. If the widget is not realized, or is later unrealized, the call to <b>XGrabButton</b> will be performed (again) when the widget is realized and its window becomes mapped. In the future, if <b>XtDispatchEvent</b> is called with a <b>ButtonPress</b> event matching the specified button and modifiers (which may be <b>AnyButton</b> or <b>AnyModifier</b>, respectively) for the widget's window, the Intrinsics will call <b>XtUngrabPointer</b> with the timestamp from the <b>ButtonPress</b> event if either of the following conditions is true:</p>
<ul> <li>There is a modal cascade and the widget is not in the active subset of the cascade and the pointer was not previously grabbed, or</li> <li><b>XFilterEvent</b> returns <b>True</b>.</li>
</ul>
<p><b>XtUngrabButton</b> calls <b>XUngrabButton</b> specifying the widget's window as the ungrab window if the widget is realized. The remaining arguments are exactly as for <b>XUngrabButton</b>. If the widget is not realized, <b>XtUngrabButton</b> removes a deferred <b>XtGrabButton</b> request, if any, for the specified widget, button, and modifiers.</p>
<p><b>XtGrabPointer</b> calls <b>XGrabPointer</b> specifying the widget's window as the grab window. The remaining arguments and return value are exactly as for <b>XGrabPointer</b>. If the widget is not realized, <b>XtGrabPointer</b> immediately returns <b>GrabNotViewable</b>. No future ungrab is implied by <b>XtGrabPointer</b>.</p>
<p><b>XtUngrabPointer</b> calls <b>XUngrabPointer</b> with the specified time.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
