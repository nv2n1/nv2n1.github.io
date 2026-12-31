---
title: "xmmessageboxgetchild(3)"
name: "xmmessageboxgetchild"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmmessageboxgetchild/"
description: "XmMessageBoxGetChild – A MessageBox function that is used to access a component \"XmMessageBoxGetChild\" \"MessageBox functions\" \"XmMessageBoxGetChild\""
---

<p><b>XmMessageBoxGetChild</b> – A MessageBox function that is used to access a component &quot;XmMessageBoxGetChild&quot; &quot;MessageBox functions&quot; &quot;XmMessageBoxGetChild&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MessageB.h&gt;
Widget XmMessageBoxGetChild(
Widget widget,
unsigned char child);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmMessageBoxGetChild</b> is used to access a component within a MessageBox. The parameters given to the function are the MessageBox widget and a value indicating which component to access.</p>
<p>NOTE: This routine is obsolete and exists for compatibility with previous releases. Instead of calling <b>XmMessageBoxGetChild</b>, you should call <b>XtNameToWidget</b> as described in the <b><a href="/docs/linux/man/3-xmmessagebox/">XmMessageBox</a></b>(3) reference page.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the MessageBox widget ID.</dd> 
<dt><i>child</i></dt> 
<dd>Specifies a component within the MessageBox. The following are legal values for this parameter:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd><b>XmDIALOG_CANCEL_BUTTON</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_DEFAULT_BUTTON</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_HELP_BUTTON</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_MESSAGE_LABEL</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_OK_BUTTON</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_SEPARATOR</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_SYMBOL_LABEL</b></dd>
</dl> <p>For a complete definition of MessageBox and its associated resources, see <b><a href="/docs/linux/man/3-xmmessagebox/">XmMessageBox</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the widget ID of the specified MessageBox component. An application should not assume that the returned widget will be of any particular class.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmessagebox/">XmMessageBox</a></b>(3).</p>
