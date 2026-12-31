---
title: "xmtextfieldgetstringwcs(3)"
name: "xmtextfieldgetstringwcs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldgetstringwcs/"
description: "XmTextFieldGetStringWcs – A TextField function that retrieves a copy of the wide character string value of a TextField widget \"XmTextFieldGetStringWcs\" \"TextField functions\" \"XmTextFieldGetStringWcs\""
---

<p><b>XmTextFieldGetStringWcs</b> – A TextField function that retrieves a copy of the wide character string value of a TextField widget &quot;XmTextFieldGetStringWcs&quot; &quot;TextField functions&quot; &quot;XmTextFieldGetStringWcs&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
wchar_t * XmTextFieldGetStringWcs(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldGetStringWcs</b> retrieves a copy of the wide character string value of the TextField widget. The application is responsible for freeing the storage associated with the string by calling <b>XtFree</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the wide character string value of the TextField widget. The function returns an empty string if the length of the TextField widget's string is 0 (zero).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextfieldgetstring/">XmTextFieldGetString</a></b>(3).</p>
