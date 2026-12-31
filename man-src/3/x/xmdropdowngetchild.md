---
title: "xmdropdowngetchild(3)"
name: "xmdropdowngetchild"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdropdowngetchild/"
description: "XmDropDownGetChild – A DropDown function that is used to access a component \"XmDropDownGetChild\" \"DropDown functions\" \"XmDropDownGetChild\""
---

<p><b>XmDropDownGetChild</b> – A DropDown function that is used to access a component &quot;XmDropDownGetChild&quot; &quot;DropDown functions&quot; &quot;XmDropDownGetChild&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DropDown.h&gt;
Widget XmDropDownGetChild(
Widget widget,
int child);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDropDownGetChild</b> is used to access a component within a DropDown. The parameters given to the function are the DropDown widget and a value indicating which component to access.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the DropDown widget ID.</dd> 
<dt><i>child</i></dt> 
<dd>Specifies a component within the DropDown. The following are legal values for this parameter:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd><b>XmDROPDOWN_LABEL</b></dd> 
<dt> •</dt> 
<dd><b>XmDROPDOWN_TEXT</b></dd> 
<dt> •</dt> 
<dd><b>XmDROPDOWN_ARROW_BUTTON</b></dd> 
<dt> •</dt> 
<dd><b>XmDROPDOWN_LIST</b></dd>
</dl> <p>For a complete definition of DropDown and its associated resources, see <b><a href="/docs/linux/man/3-xmdropdown/">XmDropDown</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the widget ID of the specified DropDown component. An application should not assume that the returned widget will be of any particular class.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdropdown/">XmDropDown</a></b>(3).</p>
