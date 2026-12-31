---
title: "xmfileselectionboxgetchild(3)"
name: "xmfileselectionboxgetchild"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfileselectionboxgetchild/"
description: "XmFileSelectionBoxGetChild – A FileSelectionBox function used to access a component \"XmFileSelectionBoxGetChild\" \"FileSelectionBox functions\" \"XmFileSelectionBoxGetChild\""
---

<p><b>XmFileSelectionBoxGetChild</b> – A FileSelectionBox function used to access a component &quot;XmFileSelectionBoxGetChild&quot; &quot;FileSelectionBox functions&quot; &quot;XmFileSelectionBoxGetChild&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/FileSB.h&gt;
Widget XmFileSelectionBoxGetChild(
Widget widget,
unsigned char child);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFileSelectionBoxGetChild</b> is used to access a component within a FileSelectionBox. The parameters given to the function are the FileSelectionBox widget and a value indicating which component to access.</p>
<p>NOTE: This routine is obsolete and exists for compatibility with previous releases. Instead of calling <b>XmFileSelectionBoxGetChild</b>, you should call <b>XtNameToWidget</b> as described in the <b><a href="/docs/linux/man/3-xmfileselectionbox/">XmFileSelectionBox</a></b>(3) reference page.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the FileSelectionBox widget ID.</dd> 
<dt><i>child</i></dt> 
<dd>Specifies a component within the FileSelectionBox. The following are legal values for this parameter:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd><b>XmDIALOG_APPLY_BUTTON</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_CANCEL_BUTTON</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_DEFAULT_BUTTON</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_DIR_LIST</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_DIR_LIST_LABEL</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_FILTER_LABEL</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_FILTER_TEXT</b></dd> 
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
</dl> <p>For a complete definition of FileSelectionBox and its associated resources, see <b><a href="/docs/linux/man/3-xmfileselectionbox/">XmFileSelectionBox</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the widget ID of the specified FileSelectionBox component. An application should not assume that the returned widget will be of any particular class.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfileselectionbox/">XmFileSelectionBox</a></b>(3).</p>
