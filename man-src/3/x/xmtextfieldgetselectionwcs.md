---
title: "xmtextfieldgetselectionwcs(3)"
name: "xmtextfieldgetselectionwcs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldgetselectionwcs/"
description: "XmTextFieldGetSelectionWcs – A TextField function that retrieves the value of a wide character encoded primary selection \"XmTextFieldGetSelection\\%Wcs\" \"TextField functions\" \"XmTextFieldGetSelection\\%Wcs\""
---

<p><b>XmTextFieldGetSelectionWcs</b> – A TextField function that retrieves the value of a wide character encoded primary selection &quot;XmTextFieldGetSelection\%Wcs&quot; &quot;TextField functions&quot; &quot;XmTextFieldGetSelection\%Wcs&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
wchar_t * XmTextFieldGetSelectionWcs(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldGetSelectionWcs</b> retrieves the value of the primary selection, encoded in a wide character format. It returns a NULL pointer if no text is selected in the widget. The application is responsible for freeing the storage associated with the wide character buffer by calling <b>XtFree</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the wide character string that is associated with the primary selection in the TextField widget.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextfieldgetselection/">XmTextFieldGetSelection</a></b>(3).</p>
