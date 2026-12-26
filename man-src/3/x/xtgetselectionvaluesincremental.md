---
title: "xtgetselectionvaluesincremental(3)"
name: "xtgetselectionvaluesincremental"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtgetselectionvaluesincremental/"
description: "XtGetSelectionValueIncremental, XtGetSelectionValuesIncremental – obtain selection values"
---

<p>XtGetSelectionValueIncremental, XtGetSelectionValuesIncremental – obtain selection values</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtGetSelectionValueIncremental(Widget <i>w</i>, Atom <i>selection</i>, Atom <i>target</i>, XtSelectionCallbackProc <i>callback</i>, XtPointer <i>client_data</i>, Time <i>time</i>);</p>
<p>void XtGetSelectionValuesIncremental(Widget <i>w</i>, Atom <i>selection</i>, Atom *<i>targets</i>, int <i>count</i>, XtSelectionCallbackProc <i>callback</i>, XtPointer *<i>client_data</i>, Time <i>time</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>callback</i></dt> 
<dd>Specifies the callback procedure that is to be called when the selection value has been obtained.</dd> 
<dt><i>client_data</i></dt> 
<dd>Specifies the argument that is to be passed to the specified procedure when it is called.</dd> 
<dt><i>client_data</i></dt> 
<dd>Specifies the client data (one for each target type) that is passed to the callback procedure when it is called for that target.</dd> 
<dt><i>count</i></dt> 
<dd>Specifies the length of the targets and client_data lists.</dd> 
<dt><i>selection</i></dt> 
<dd>Specifies the particular selection desired (that is, primary or secondary).</dd> 
<dt><i>target</i></dt> 
<dd>Specifies the type of the information that is needed about the selection.</dd> 
<dt><i>targets</i></dt> 
<dd>Specifies the types of information that is needed about the selection.</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the timestamp that indicates when the selection value is desired.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget that is making the request.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtGetSelectionValueIncremental</b> function is similar to <b>XtGetSelectionValue</b> except that the <i>selection_callback</i> procedure will be called repeatedly upon delivery of multiple segments of the selection value. The end of the selection value is indicated when <i>selection_callback</i> is called with a non-NULL value of length zero, which must still be freed by the client. If the transfer of the selection is aborted in the middle of a transfer (for example, because to timeout), the <i>selection_callback</i> procedure is called with a type value equal to the symbolic constant <b>XT_CONVERT_FAIL</b> so that the requestor can dispose of the partial selection value it has collected up until that point. Upon receiving <b>XT_CONVERT_FAIL</b>, the requesting client must determine for itself whether or not a partially completed transfer is meaningful.</p>
<p>The <b>XtGetSelectionValuesIncremental</b> function is similar to <b>XtGetSelectionValueIncremental</b> except that it takes a list of target types and a list of client data and obtains the current value of the selection converted to each of the targets. The effect is as if each target were specified in a separate call to <b>XtGetSelectionValueIncremental</b>. The callback is called once with the corresponding client data for each target. <b>XtGetSelectionValuesIncremental</b> does guarantee that all the conversions will use the same selection value because the ownership of the selection cannot change in the middle of the list, as would be when calling <b>XtGetSelectionValueIncremental</b> repeatedly.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
