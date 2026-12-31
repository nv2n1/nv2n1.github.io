---
title: "xmimvasetfocusvalues(3)"
name: "xmimvasetfocusvalues"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmimvasetfocusvalues/"
description: "XmImVaSetFocusValues – An input manager function that notifies an input manager that a widget has received input focus and updates the input context attributes \"XmImVaSetFocusValues\" \"input manager functions\"..."
---

<p><b>XmImVaSetFocusValues</b> – An input manager function that notifies an input manager that a widget has received input focus and updates the input context attributes &quot;XmImVaSetFocusValues&quot; &quot;input manager functions&quot; &quot;XmImVaSetFocusValues&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/XmIm.h&gt;
void XmImVaSetFocusValues(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmImVaSetFocusValues</b> notifies the input manager that the specified widget has received input focus. This function also updates the attributes of the input context associated with the widget. This function passes the attributes and values to <b>XICSetValues</b>. The caller of this routine should pass in only those values that have changed since the last call to any of these functions; <b>XmImVaSetValues</b>, <b>XmImVaSetFocusValues</b>, <b>XmImSetValues</b>, or <b>XmImSetFocusValues</b>. See the description in the <b><a href="/docs/linux/man/3-xmimsetvalues/">XmImSetValues</a></b>(3) reference page for a list of associated resources.</p>
<p>This routine uses the ANSI C variable-length argument list (varargs) calling conventions. The variable-length argument list consists of groups of arguments each of which contains an attribute followed by the value of the attribute. The last argument in the list must be NULL</p>
<p>Note that the List and TextField widgets call the <b>XmImVaSetFocusValues</b> function when they receive focus. Therefore, further calls to the <b>XmImVaSetFocusValues</b> function for these widgets are unnecessary.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget registered with the input manager</dd>
</dl>
<p>For more information on variable-length argument lists, see the X Toolkit Intrinsics documentation.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmimsetfocusvalues/">XmImSetFocusValues</a></b>(3), <b><a href="/docs/linux/man/3-xmimsetvalues/">XmImSetValues</a></b>(3), and <b><a href="/docs/linux/man/3-xmimvasetvalues/">XmImVaSetValues</a></b>(3).</p>
