---
title: "xmtextfieldgetselection(3)"
name: "xmtextfieldgetselection"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldgetselection/"
description: "XmTextFieldGetSelection – A TextField function that retrieves the value of the primary selection \"XmTextFieldGetSelection\" \"TextField functions\" \"XmTextFieldGetSelection\""
---

<p><b>XmTextFieldGetSelection</b> – A TextField function that retrieves the value of the primary selection &quot;XmTextFieldGetSelection&quot; &quot;TextField functions&quot; &quot;XmTextFieldGetSelection&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
char * XmTextFieldGetSelection(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldGetSelection</b> retrieves the value of the primary selection. It returns a NULL pointer if no text is selected in the widget. The application is responsible for freeing the storage associated with the string by calling <b>XtFree</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns a character pointer to the string that is associated with the primary selection.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextfieldgetselectionwcs/">XmTextFieldGetSelectionWcs</a></b>(3).</p>
