---
title: "xmtextfieldgetstring(3)"
name: "xmtextfieldgetstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldgetstring/"
description: "XmTextFieldGetString – A TextField function that accesses the string value \"XmTextFieldGetString\" \"TextField functions\" \"XmTextFieldGetString\""
---

<p><b>XmTextFieldGetString</b> – A TextField function that accesses the string value &quot;XmTextFieldGetString&quot; &quot;TextField functions&quot; &quot;XmTextFieldGetString&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
char * XmTextFieldGetString(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldGetString</b> accesses the string value of the TextField widget. The application is responsible for freeing the storage associated with the string by calling <b>XtFree</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns a character pointer to the string value of the TextField widget. This returned value is a copy of the value of the <b>XmNvalue</b> resource. Returns an empty string if the length of the TextField widget's string is 0 (zero).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextfieldgetstringwcs/">XmTextFieldGetStringWcs</a></b>(3).</p>
