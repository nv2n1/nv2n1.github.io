---
title: "xmtextfieldsetmaxlength(3)"
name: "xmtextfieldsetmaxlength"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldsetmaxlength/"
description: "XmTextFieldSetMaxLength – A TextField function that sets the value of the current maximum allowable length of a text string entered from the keyboard \"XmTextFieldSetMaxLength\" \"TextField functions\"..."
---

<p><b>XmTextFieldSetMaxLength</b> – A TextField function that sets the value of the current maximum allowable length of a text string entered from the keyboard &quot;XmTextFieldSetMaxLength&quot; &quot;TextField functions&quot; &quot;XmTextFieldSetMaxLength&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
void XmTextFieldSetMaxLength(
Widget widget,
int max_length);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldSetMaxLength</b> sets the value of the current maximum allowable length of the text string in the TextField widget. The maximum allowable length prevents the user from entering a text string from the keyboard that is larger than this limit. Strings that are entered using the <b>XmNvalue</b> (or <b>XmNvalueWcs</b>) resource, or the <b>XmTextFieldSetString</b> (or <b>XmTextFieldSetStringWcs</b>) function ignore this resource.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd> 
<dt><i>max_length</i></dt> 
<dd>Specifies the maximum allowable length of the text string</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldsetstring/">XmTextFieldSetString</a></b>(3), and <b><a href="/docs/linux/man/3-xmtextfieldsetstringwcs/">XmTextFieldSetStringWcs</a></b>(3).</p>
