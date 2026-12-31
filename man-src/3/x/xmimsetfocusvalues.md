---
title: "xmimsetfocusvalues(3)"
name: "xmimsetfocusvalues"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmimsetfocusvalues/"
description: "XmImSetFocusValues – An input manager function that notifies an input manager that a widget has received input focus and updates the input context attributes \"XmImSetFocusValues\" \"input manager functions\"..."
---

<p><b>XmImSetFocusValues</b> – An input manager function that notifies an input manager that a widget has received input focus and updates the input context attributes &quot;XmImSetFocusValues&quot; &quot;input manager functions&quot; &quot;XmImSetFocusValues&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/XmIm.h&gt;
void XmImSetFocusValues(
Widget widget,
ArgList arglist,
Cardinal argcount,
);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmImSetFocusValues</b> notifies the input manager that the specified widget has received input focus. This function also updates the attributes of the input context associated with the widget. The focus window for the XIC is set to the window of the widget. The <i>arglist</i> argument is a list of attribute/value pairs for the input context. This function passes the attributes and values to <b>XICSetValues</b>. The caller of this routine should pass in only those values that have changed since the last call to any of these functions; <b>XmImSetValues</b>, <b>XmImSetFocusValues</b>, <b>XmImVaSetValues</b>, or <b>XmImVaSetFocusValues</b>. See the description in the <b><a href="/docs/linux/man/3-xmimsetvalues/">XmImSetValues</a></b>(3) reference page for a list of associated resources.</p>
<p>If the previous parameters for the widget's XIC do not allow the previously registered XIC to be reused, that XIC will be unregistered, and a new one will be created and registered with the widget. Note that sharing of data is preserved.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget registered with the input manager.</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the list of attribute/value pairs to be passed to <b>XICSetValues</b>. See the description in the <b><a href="/docs/linux/man/3-xmimsetvalues/">XmImSetValues</a></b>(3) man page for a description of resources.</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/values pairs in the argument list (<i>arglist)</i></dd>
</dl>
<p>Note that the Text and TextField widgets call the <b>XmImSetFocusValues</b> function when they receive focus. Therefore, further calls to the <b>XmImSetFocusValues</b> function for these widgets are unnecessary.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmimsetvalues/">XmImSetValues</a></b>(3), <b><a href="/docs/linux/man/3-xmimvasetfocusvalues/">XmImVaSetFocusValues</a></b>(3), and <b><a href="/docs/linux/man/3-xmimvasetvalues/">XmImVaSetValues</a></b>(3).</p>
