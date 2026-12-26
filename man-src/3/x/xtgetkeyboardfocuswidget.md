---
title: "xtgetkeyboardfocuswidget(3)"
name: "xtgetkeyboardfocuswidget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtgetkeyboardfocuswidget/"
description: "XtGetKeyboardFocusWidget – extension event handling"
---

<p>XtGetKeyboardFocusWidget – extension event handling</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>Widget XtGetKeyboardFocusWidget(Widget <i>widget</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the widget for this event handler. Must be of class Core or any subclass thereof.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtGetKeyboardFocusWidget</b> function returns the widget that would be the end result of keyboard event forwarding for a keyboard event for the specified widget.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtinserteventtypehandler/">XtInsertEventTypeHandler</a>(3), <a href="/docs/linux/man/3-xtremoveeventtypehandler/">XtRemoveEventTypeHandler</a>(3), <a href="/docs/linux/man/3-xtregisterextensionselector/">XtRegisterExtensionSelector</a>(3), <a href="/docs/linux/man/3-xtseteventdispatcher/">XtSetEventDispatcher</a>(3), <a href="/docs/linux/man/3-xtdispatcheventtowidget/">XtDispatchEventToWidget</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
