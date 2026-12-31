---
title: "xmselectionboxgetchild(3)"
name: "xmselectionboxgetchild"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmselectionboxgetchild/"
description: "XmSelectionBoxGetChild – A SelectionBox function that is used to access a component \"XmSelectionBoxGetChild\" \"SelectionBox functions\" \"XmSelectionBoxGetChild\""
---

<p><b>XmSelectionBoxGetChild</b> – A SelectionBox function that is used to access a component &quot;XmSelectionBoxGetChild&quot; &quot;SelectionBox functions&quot; &quot;XmSelectionBoxGetChild&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/SelectioB.h&gt;
Widget XmSelectionBoxGetChild(
Widget widget,
unsigned char child);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmSelectionBoxGetChild</b> is used to access a component within a SelectionBox. The parameters given to the function are the SelectionBox widget and a value indicating which component to access.</p>
<p>NOTE: This routine is obsolete and exists for compatibility with previous releases. Instead of calling <b>XmSelectionBoxGetChild</b>, you should call <b>XtNameToWidget</b> as described in the <b><a href="/docs/linux/man/3-xmselectionbox/">XmSelectionBox</a></b>(3) reference page.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the SelectionBox widget ID.</dd> 
<dt><i>child</i></dt> 
<dd>Specifies a component within the SelectionBox. The following values are legal for this parameter:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd><b>XmDIALOG_APPLY_BUTTON</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_CANCEL_BUTTON</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_DEFAULT_BUTTON</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_HELP_BUTTON</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_LIST</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_LIST_LABEL</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_OK_BUTTON</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_SELECTION_LABEL</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_SEPARATOR</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_TEXT</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_WORK_AREA</b></dd>
</dl> <p>For a complete definition of SelectionBox and its associated resources, see <b><a href="/docs/linux/man/3-xmselectionbox/">XmSelectionBox</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the widget ID of the specified SelectionBox component. An application should not assume that the returned widget will be of any particular class.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmselectionbox/">XmSelectionBox</a></b>(3).</p>
