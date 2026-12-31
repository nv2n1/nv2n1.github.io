---
title: "xmimvasetvalues(3)"
name: "xmimvasetvalues"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmimvasetvalues/"
description: "XmImVaSetValues – An input manager function that updates attributes of an input context \"XmImVaSetValues\" \"input manager functions\" \"XmImVaSetValues\""
---

<p><b>XmImVaSetValues</b> – An input manager function that updates attributes of an input context &quot;XmImVaSetValues&quot; &quot;input manager functions&quot; &quot;XmImVaSetValues&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/XmIm.h&gt;
void XmImVaSetValues(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmImVaSetValues</b> updates attributes of the input context associated with the specified widget. This function passes the attributes to <b>XICSetValues</b>. The initial call to this routine should pass in all of the input context attributes. Thereafter, the application programmer calls <b>XmImVaSetValues</b> only if a value has changed. See the description in the <b><a href="/docs/linux/man/3-xmimsetvalues/">XmImSetValues</a></b>(3) man page for a list of associated resources.</p>
<p>This routine uses the ANSI C variable-length argument list (varargs) calling convention. The variable-length argument list consists of groups of arguments each of which contains an attribute followed by the value of the attribute. The last argument in the list must be NULL.</p>
<p>Note that the List and TextField widgets call the <b>XmImVaSetValues</b> function internally. Therefore, further calls to the <b>XmImVaSetValues</b> function for these widgets are unnecessary.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget registered with the input manager</dd>
</dl>
<p>For more information on variable-length argument lists, see the X Toolkit Intrinsics documentation.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmimsetfocusvalues/">XmImSetFocusValues</a></b>(3), <b><a href="/docs/linux/man/3-xmimsetvalues/">XmImSetValues</a></b>(3), and <b><a href="/docs/linux/man/3-xmimvasetfocusvalues/">XmImVaSetFocusValues</a></b>(3).</p>
