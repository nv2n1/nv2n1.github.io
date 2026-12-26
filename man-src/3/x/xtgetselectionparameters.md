---
title: "xtgetselectionparameters(3)"
name: "xtgetselectionparameters"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtgetselectionparameters/"
description: "XtGetSelectionParameters – retrieve target parameters for a selection request with a single target"
---

<p>XtGetSelectionParameters – retrieve target parameters for a selection request with a single target</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtGetSelectionParameters(Widget <i>owner</i>, Atom <i>selection</i>, XtRequestId <i>request_id</i>, Atom *<i>type_return</i>, XtPointer *<i>value_return</i>, unsigned long *<i>length_return</i>, int *<i>format_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>owner</i></dt> 
<dd>Specifies the widget that owns the specified selection.</dd> 
<dt><i>selection</i></dt> 
<dd>Specifies the selection being processed.</dd> 
<dt><i>request_id</i></dt> 
<dd>Specifies the requestor id in the case of incremental selections, or NULL in the case of atomic transfers.</dd> 
<dt><i>type_return</i></dt> 
<dd>Specifies a pointer to an atom in which the property type of the parameters will be stored.</dd> 
<dt><i>value_return</i></dt> 
<dd>Specifies a pointer into which a pointer to the parameters are to be stored. A NULL will be stored if no parameters accompany the request.</dd> 
<dt><i>length_return</i></dt> 
<dd>Specifies a pointer into which the number of data elements in <i>value_return</i> of size indicated by <i>format_return</i> will be stored.</dd> 
<dt><i>format_return</i></dt> 
<dd>Specifies a pointer into which the size in bits of the parameter data in the elements of <i>value_return</i> will be stored.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtGetSelectionParameters</b> may only be called from within an <b>XtConvertSelectionProc</b> or from within the last call to an <b>XtConvertSelectionIncrProc</b> with a new request_id.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtsetselectionparameters/">XtSetSelectionParameters</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
