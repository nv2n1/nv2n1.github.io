---
title: "xtcancelselectionrequest(3)"
name: "xtcancelselectionrequest"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtcancelselectionrequest/"
description: "XtCreateSelectionRequest, XtSendSelectionRequest, XtCancelSelectionRequest – bundle multiple selection conversion requests into a single request using MULTIPLE target"
---

<p>XtCreateSelectionRequest, XtSendSelectionRequest, XtCancelSelectionRequest – bundle multiple selection conversion requests into a single request using MULTIPLE target</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtCreateSelectionRequest(Widget <i>requestor</i>, Atom <i>selection</i>);</p>
<p>void XtSendSelectionRequest(Widget <i>requestor</i>, Atom <i>selection</i>, Time <i>time</i>);</p>
<p>void XtCancelSelectionRequest(Widget <i>requestor</i>, Atom <i>selection</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>requestor</i></dt> 
<dd>Specifies the widget making the request. Must be of class Core or a subclass thereof.</dd> 
<dt><i>selection</i></dt> 
<dd>Specifies the particular selection desired.</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the timestamp to be used in making the request.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>When <b>XtCreateSelectionRequest</b> is called, subsequent calls to <b>XtGetSelectionValue</b> and <b>XtGetSelectionValueIncremental</b> with the requestor and selection as specified to <b>XtCreateSelectionRequest</b> will be bundled into a single selection conversion request with multiple targets. The request is actually initiated by calling <b>XtSendSelectionRequest</b>.</p>
<p>When <b>XtSendSelectionRequest</b> is called with a value of <i>requestor</i> and <i>selection</i> matching a previous call to <b>XtCreateSelectionRequest</b>, a selection conversion request is actually sent to the selection owner. If a single target request is queued, that request is made. If multiple targets are queued they are bundled into a single request with the target MULTIPLE using the specified timestamp. As the conversions are made, the callbacks associated with each <b>XtGetSelectionValue</b> and <b>XtGetSelectionValueIncremental</b> are invoked in turn.</p>
<p>Multi-threaded applications should lock the application context before calling <b>XtCreateSelectionRequest</b> and release the lock after calling <b>XtSendSelectionRequest</b> to ensure that the thread assembling the request is safe from interference by another thread assembling a different request naming the same widget and selection.</p>
<p>When <b>XtCancelSelectionRequest</b> is called, any requests queued since the last call to <b>XtCreateSelectionRequest</b> are cleaned up. Subsequent calls to <b>XtGetSelectionValue</b>, <b>XtGetSelectionValues</b>, <b>XtGetSelectionValueIncremental</b>, and <b>XtGetSelectionValuesIncremental</b> will not be deferred.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
