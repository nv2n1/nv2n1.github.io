---
title: "xtremovegrab(3)"
name: "xtremovegrab"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtremovegrab/"
description: "XtAddGrab, XtRemoveGrab – redirect user input to a modal widget"
---

<p>XtAddGrab, XtRemoveGrab – redirect user input to a modal widget</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtAddGrab(Widget <i>w</i>, Boolean <i>exclusive</i>, Boolean <i>spring_loaded</i>);</p>
<p>void XtRemoveGrab(Widget <i>w</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>exclusive</i></dt> 
<dd>Specifies whether user events should be dispatched exclusively to this widget or also to previous widgets in the cascade.</dd> 
<dt><i>spring_loaded</i></dt> 
<dd>Specifies whether this widget was popped up because the user pressed a pointer button.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget to add to or remove from the modal cascade.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtAddGrab</b> function appends the widget (and associated parameters) to the modal cascade and checks that exclusive is <b>True</b> if spring_loaded is <b>True</b>. If these are not <b>True</b>, <b>XtAddGrab</b> generates an error.</p>
<p>The modal cascade is used by <b>XtDispatchEvent</b> when it tries to dispatch a user event. When at least one modal widget is in the widget cascade, <b>XtDispatchEvent</b> first determines if the event should be delivered. It starts at the most recent cascade entry and follows the cascade up to and including the most recent cascade entry added with the exclusive parameter <b>True</b>.</p>
<p>This subset of the modal cascade along with all descendants of these widgets comprise the active subset. User events that occur outside the widgets in this subset are ignored or remapped. Modal menus with submenus generally add a submenu widget to the cascade with exclusive <b>False</b>. Modal dialog boxes that need to restrict user input to the most deeply nested dialog box add a subdialog widget to the cascade with exclusive <b>True</b>. User events that occur within the active subset are delivered to the appropriate widget, which is usually a child or further descendant of the modal widget.</p>
<p>Regardless of where on the screen they occur, remap events are always delivered to the most recent widget in the active subset of the cascade that has spring_loaded <b>True</b>, if any such widget exists.</p>
<p>The <b>XtRemoveGrab</b> function removes widgets from the modal cascade starting at the most recent widget up to and including the specified widget. It issues an error if the specified widget is not on the modal cascade.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
