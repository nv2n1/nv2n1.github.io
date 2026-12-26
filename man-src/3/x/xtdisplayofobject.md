---
title: "xtdisplayofobject(3)"
name: "xtdisplayofobject"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtdisplayofobject/"
description: "XtDisplay, XtDisplayOfObject, XtScreen, XtScreenOfObject, XtWindow, XtWindowOfObject – obtain window information about a widget"
---

<p>XtDisplay, XtDisplayOfObject, XtScreen, XtScreenOfObject, XtWindow, XtWindowOfObject – obtain window information about a widget</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>Display *XtDisplay(Widget <i>w</i>);</p>
<p>Display *XtDisplayOfObject(Widget <i>object</i>);</p>
<p>Screen *XtScreen(Widget <i>w</i>);</p>
<p>Screen *XtScreenOfObject(Widget <i>object</i>);</p>
<p>Window XtWindow(Widget <i>w</i>);</p>
<p>Window XtWindowOfObject(Widget <i>object</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>w</i></dt> 
<dd>Specifies the widget.</dd> 
<dt><i>object</i></dt> 
<dd>Specifies the widget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtDisplay</b> returns the display pointer for the specified widget.</p>
<p><b>XtDisplayOfObject</b> returns the display pointer for the specified object.</p>
<p><b>XtScreen</b> returns the screen pointer for the specified widget.</p>
<p><b>XtScreenOfObject</b> returns the screen pointer for the specified object.</p>
<p><b>XtWindow</b> returns the window of the specified widget.</p>
<p><b>XtWindowOfObject</b> returns the window of the specified object.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
