---
title: "xtgetselectionvalues(3)"
name: "xtgetselectionvalues"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtgetselectionvalues/"
description: "XtGetSelectionValue, XtGetSelectionValues – obtain selection values"
---

<p>XtGetSelectionValue, XtGetSelectionValues – obtain selection values</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtGetSelectionValue(Widget <i>w</i>, Atom <i>selection</i>, Atom <i>target</i>, XtSelectionCallbackProc <i>callback</i>, XtPointer <i>client_data</i>, Time <i>time</i>);</p>
<p>void XtGetSelectionValues(Widget <i>w</i>, Atom <i>selection</i>, Atom *<i>targets</i>, int <i>count</i>, XtSelectionCallbackProc <i>callback</i>, XtPointer *<i>client_data</i>, Time <i>time</i>);</p> <h2>ARGUMENTS</h2>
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
<p>The <b>XtGetSelectionValue</b> function requests the value of the selection that has been converted to the target type. The specified callback will be called some time after <b>XtGetSelectionValue</b> is called; in fact, it may be called before or after <b>XtGetSelectionValue</b> returns.</p>
<p>The <b>XtGetSelectionValues</b> function is similar to <b>XtGetSelectionValue</b> except that it takes a list of target types and a list of client data and obtains the current value of the selection converted to each of the targets. The effect is as if each target were specified in a separate call to <b>XtGetSelectionValue</b>. The callback is called once with the corresponding client data for each target. <b>XtGetSelectionValues</b> does guarantee that all the conversions will use the same selection value because the ownership of the selection cannot change in the middle of the list, as would be when calling <b>XtGetSelectionValue</b> repeatedly.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtappgetselectiontimeout/">XtAppGetSelectionTimeout</a>(3), <a href="/docs/linux/man/3-xtownselection/">XtOwnSelection</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
