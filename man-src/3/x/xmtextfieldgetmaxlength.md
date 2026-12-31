---
title: "xmtextfieldgetmaxlength(3)"
name: "xmtextfieldgetmaxlength"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldgetmaxlength/"
description: "XmTextFieldGetMaxLength – A TextField function that accesses the value of the current maximum allowable length of a text string entered from the keyboard \"XmTextFieldGetMaxLength\" \"TextField functions\"..."
---

<p><b>XmTextFieldGetMaxLength</b> – A TextField function that accesses the value of the current maximum allowable length of a text string entered from the keyboard &quot;XmTextFieldGetMaxLength&quot; &quot;TextField functions&quot; &quot;XmTextFieldGetMaxLength&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
int XmTextFieldGetMaxLength(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldGetMaxLength</b> accesses the value of the current maximum allowable length of the text string in the TextField widget entered from the keyboard. The maximum allowable length prevents the user from entering a text string larger than this limit. Note that the maximum allowable length is the same as the value of the widget's <b>XmNmaxLength</b> resource.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the integer value that indicates the string's maximum allowable length that can be entered from the keyboard.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p>
