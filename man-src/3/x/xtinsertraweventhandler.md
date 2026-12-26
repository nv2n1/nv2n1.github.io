---
title: "xtinsertraweventhandler(3)"
name: "xtinsertraweventhandler"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtinsertraweventhandler/"
description: "XtAddEventHandler, XtAddRawEventHandler, XtRemoveEventHandler, XtRemoveRawEventHandler, XtInsertEventHandler, XtInsertRawEventHandler – add and remove event handlers"
---

<p>XtAddEventHandler, XtAddRawEventHandler, XtRemoveEventHandler, XtRemoveRawEventHandler, XtInsertEventHandler, XtInsertRawEventHandler – add and remove event handlers</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtAddEventHandler(Widget <i>w</i>, EventMask <i>event_mask</i>, Boolean <i>nonmaskable</i>, XtEventHandler <i>proc</i>, XtPointer <i>client_data</i>);</p>
<p>void XtAddRawEventHandler(Widget <i>w</i>, EventMask <i>event_mask</i>, Boolean <i>nonmaskable</i>, XtEventHandler <i>proc</i>, XtPointer <i>client_data</i>);</p>
<p>void XtRemoveEventHandler(Widget <i>w</i>, EventMask <i>event_mask</i>, Boolean <i>nonmaskable</i>, XtEventHandler <i>proc</i>, XtPointer <i>client_data</i>);</p>
<p>void XtRemoveRawEventHandler(Widget <i>w</i>, EventMask <i>event_mask</i>, Boolean <i>nonmaskable</i>, XtEventHandler <i>proc</i>, XtPointer <i>client_data</i>);</p>
<p>void XtInsertEventHandler(Widget <i>w</i>, EventMask <i>event_mask</i>, Boolean <i>nonmaskable</i>, XtEventHandler <i>proc</i>, XtPointer <i>client_data</i>, XtListPosition <i>position</i>);</p>
<p>void XtInsertRawEventHandler(Widget <i>w</i>, EventMask <i>event_mask</i>, Boolean <i>nonmaskable</i>, XtEventHandler <i>proc</i>, XtPointer <i>client_data</i>, XtListPosition <i>position</i>);</p>
<p>typedef enum { XtListHead, XtListTail } XtListPosition;</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>client_data</i></dt> 
<dd>Specifies additional data to be passed to the client's event handler.</dd> 
<dt><i>event_mask</i></dt> 
<dd>Specifies the event mask for which to call or unregister this procedure.</dd> 
<dt><i>nonmaskable</i></dt> 
<dd>Specifies a Boolean value that indicates whether this procedure should be called or removed on the nonmaskable events ( <b>GraphicsExpose</b>, <b>NoExpose</b>, <b>SelectionClear</b>, <b>SelectionRequest</b>, <b>SelectionNotify</b>, <b>ClientMessage</b>, and <b>MappingNotify</b>).</dd> 
<dt><i>proc</i></dt> 
<dd>Specifies the procedure that is to be added or removed.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget for which this event handler is being registered.</dd> 
<dt><i>position</i></dt> 
<dd>Specifies when the event handler is to be called relative to other previously registered handlers.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtAddEventHandler</b> function registers a procedure with the dispatch mechanism that is to be called when an event that matches the mask occurs on the specified widget. If the procedure is already registered with the same client_data, the specified mask is ORed into the existing mask. If the widget is realized, <b>XtAddEventHandler</b> calls <b>XSelectInput</b>, if necessary.</p>
<p>The <b>XtAddRawEventHandler</b> function is similar to <b>XtAddEventHandler</b> except that it does not affect the widget's mask and never causes an <b>XSelectInput</b> for its events. Note that the widget might already have those mask bits set because of other nonraw event handlers registered on it.</p>
<p>The <b>XtRemoveRawEventHandler</b> function stops the specified procedure from receiving the specified events. Because the procedure is a raw event handler, this does not affect the widget's mask and never causes a call on <b>XSelectInput</b>.</p>
<p><b>XtInsertEventHandler</b> is identical to <b>XtAddEventHandler</b> with the additional <i>position</i> argument. If <i>position</i> is <b>XtListHead</b>, the event handler is registered to that it will be called before any event handlers that were previously registered for the same widget. If <i>position</i> is <b>XtListTail</b>, the event handler is registered to be called after any previously registered event handlers. If the procedure is already registered with the same <i>client_data</i> value, the specified mask augments the existing mask and the procedure is repositioned in the list.</p>
<p><b>XtInsertRawEventHandler</b> is similar to <b>XtInsertEventHandler</b> except that it does not modify the widget's event mask and never causes an <b>XSelectInput</b> for the specified events. If the procedure is already registered with the same <i>client_data</i> value, the specified mask augments the existing mask and the procedure is repositioned in the list.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtappnextevent/">XtAppNextEvent</a>(3), <a href="/docs/linux/man/3-xtbuildeventmask/">XtBuildEventMask</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
