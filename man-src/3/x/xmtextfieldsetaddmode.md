---
title: "xmtextfieldsetaddmode(3)"
name: "xmtextfieldsetaddmode"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldsetaddmode/"
description: "XmTextFieldSetAddMode – A TextField function that sets the state of Add mode \"XmTextFieldSetAddMode\" \"TextField functions\" \"XmTextFieldSetAddMode\""
---

<p><b>XmTextFieldSetAddMode</b> – A TextField function that sets the state of Add mode &quot;XmTextFieldSetAddMode&quot; &quot;TextField functions&quot; &quot;XmTextFieldSetAddMode&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
void XmTextFieldSetAddMode(
Widget widget,
Boolean state);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldSetAddMode</b> controls whether or not the TextField widget is in Add mode. When the widget is in Add mode, the insert cursor can be moved without disturbing the primary selection.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd> 
<dt><i>state</i></dt> 
<dd>Specifies whether or not the widget is in Add mode. A value of True turns on Add mode; a value of False turns off Add mode.</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p>
