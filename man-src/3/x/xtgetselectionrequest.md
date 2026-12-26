---
title: "xtgetselectionrequest(3)"
name: "xtgetselectionrequest"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtgetselectionrequest/"
description: "XtGetSelectionRequest – retrieve the event that triggered the XtConvertSelectionProc"
---

<p>XtGetSelectionRequest – retrieve the event that triggered the XtConvertSelectionProc</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XSelectionRequestEvent* XtGetSelectionRequest(Widget <i>w</i>, Atom <i>selection</i>, XtRequestId <i>request_id</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>w</i></dt> 
<dd>Specifies the widget.</dd> 
<dt><i>selection</i></dt> 
<dd>Specifies the selection being processed.</dd> 
<dt><i>request_id</i></dt> 
<dd>Specifies the requestor id in the case of incremental selections, or NULL in the case of atomic transfers.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtGetSelectionRequest</b> may only be called from within an <b>XtConvertSelectionProc</b> procedure and returns a pointer to the <b>SelectionRequest</b> event that caused the conversion procedure to be invoked. <i>Request_id</i> specifies a unique id for the individual request in the case that multiple incremental transfers are outstanding. For atomic transfers, <i>request_id</i> must be specified as NULL. If no <b>SelectionRequest</b> event is being processed for the specified <i>widget</i>, <i>selection</i>, and <i>request_id</i>, <b>XtGetSelectionRequest</b> returns NULL.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
