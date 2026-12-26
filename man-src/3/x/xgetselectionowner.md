---
title: "xgetselectionowner(3)"
name: "xgetselectionowner"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgetselectionowner/"
description: "XSetSelectionOwner, XGetSelectionOwner, XConvertSelection – manipulate window selection"
---

<p>XSetSelectionOwner, XGetSelectionOwner, XConvertSelection – manipulate window selection</p> <h2>SYNTAX</h2>
<p>int XSetSelectionOwner(Display *<i>display</i>, Atom <i>selection</i>, Window <i>owner</i>, Time <i>time</i>);</p>
<p>Window XGetSelectionOwner(Display *<i>display</i>, Atom <i>selection</i>);</p>
<p>int XConvertSelection(Display *<i>display</i>, Atom <i>selection</i>, Atom <i>target</i>, Atom <i>property</i>, Window <i>requestor</i>, Time <i>time</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>owner</i></dt> 
<dd>Specifies the owner of the specified selection atom. You can pass a window or <b>None</b>.</dd> 
<dt><i>property</i></dt> 
<dd>Specifies the property name. You also can pass <b>None</b>.</dd> 
<dt><i>requestor</i></dt> 
<dd>Specifies the requestor.</dd> 
<dt><i>selection</i></dt> 
<dd>Specifies the selection atom.</dd> 
<dt><i>target</i></dt> 
<dd>Specifies the target atom.</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the time. You can pass either a timestamp or <b>CurrentTime</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetSelectionOwner</b> function changes the owner and last-change time for the specified selection and has no effect if the specified time is earlier than the current last-change time of the specified selection or is later than the current X server time. Otherwise, the last-change time is set to the specified time, with <b>CurrentTime</b> replaced by the current server time. If the owner window is specified as <b>None</b>, then the owner of the selection becomes <b>None</b> (that is, no owner). Otherwise, the owner of the selection becomes the client executing the request.</p>
<p>If the new owner (whether a client or <b>None</b>) is not the same as the current owner of the selection and the current owner is not <b>None</b>, the current owner is sent a <b>SelectionClear</b> event. If the client that is the owner of a selection is later terminated (that is, its connection is closed) or if the owner window it has specified in the request is later destroyed, the owner of the selection automatically reverts to <b>None</b>, but the last-change time is not affected. The selection atom is uninterpreted by the X server. <b>XGetSelectionOwner</b> returns the owner window, which is reported in <b>SelectionRequest</b> and <b>SelectionClear</b> events. Selections are global to the X server.</p>
<p><b>XSetSelectionOwner</b> can generate <b>BadAtom</b> and <b>BadWindow</b> errors.</p>
<p>The <b>XGetSelectionOwner</b> function returns the window ID associated with the window that currently owns the specified selection. If no selection was specified, the function returns the constant <b>None</b>. If <b>None</b> is returned, there is no owner for the selection.</p>
<p><b>XGetSelectionOwner</b> can generate a <b>BadAtom</b> error.</p>
<p><b>XConvertSelection</b> requests that the specified selection be converted to the specified target type:</p>
<ul> <li>If the specified selection has an owner, the X server sends a <b>SelectionRequest</b> event to that owner.</li> <li>If no owner for the specified selection exists, the X server generates a <b>SelectionNotify</b> event to the requestor with property <b>None</b>.</li>
</ul>
<p>The arguments are passed on unchanged in either of the events. There are two predefined selection atoms: PRIMARY and SECONDARY.</p>
<p><b>XConvertSelection</b> can generate <b>BadAtom</b> and <b>BadWindow</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAtom</b></dt> 
<dd>A value for an Atom argument does not name a defined Atom.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>Xlib - C Language X Interface</i></p>
