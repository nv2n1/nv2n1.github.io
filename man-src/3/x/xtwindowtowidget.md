---
title: "xtwindowtowidget(3)"
name: "xtwindowtowidget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtwindowtowidget/"
description: "XtNameToWidget, XtWindowToWidget – translating strings to widgets or widgets to windows"
---

<p>XtNameToWidget, XtWindowToWidget – translating strings to widgets or widgets to windows</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>Widget XtNameToWidget(Widget <i>reference</i>, const char *<i>names</i>);</p>
<p>Widget XtWindowToWidget(Display *<i>display</i>, Window <i>window</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the display on which the window is defined.</dd> 
<dt><i>names</i></dt> 
<dd>Specifies the fully qualified name of the desired widget.</dd> 
<dt><i>reference</i></dt> 
<dd>Specifies the widget from which the search is to start.</dd> 
<dt><i>window</i></dt> 
<dd>Specify the window for which you want the widget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtNameToWidget</b> function looks for a widget whose name is the first component in the specified names and that is a pop-up child of reference (or a normal child if reference is a subclass of <b>compositeWidgetClass</b>). It then uses that widget as the new reference and repeats the search after deleting the first component from the specified names. If it cannot find the specified widget, <b>XtNameToWidget</b> returns NULL.</p>
<p>Note that the names argument contains the name of a widget with respect to the specified reference widget and can contain more than one widget name (separated by periods) for widgets that are not direct children of the specified reference widget.</p>
<p>If more than one child of the reference widget matches the name, <b>XtNameToWidget</b> can return any of the children. The Intrinsics do not require that all children of a widget have unique names. If the specified names contain more than one component and if more than one child matches the first component, <b>XtNameToWidget</b> can return NULL if the single branch that it follows does not contain the named widget. That is, <b>XtNameToWidget</b> does not back up and follow other matching branches of the widget tree.</p>
<p>The <b>XtWindowToWidget</b> function translates the specified window and display pointer into the appropriate widget instance.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
