---
title: "xmtextgetselectionwcs(3)"
name: "xmtextgetselectionwcs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextgetselectionwcs/"
description: "XmTextGetSelectionWcs – A Text function that retrieves the value of a wide character encoded primary selection \"XmTextGetSelectionWcs\" \"Text functions\" \"XmTextGetSelectionWcs\""
---

<p><b>XmTextGetSelectionWcs</b> – A Text function that retrieves the value of a wide character encoded primary selection &quot;XmTextGetSelectionWcs&quot; &quot;Text functions&quot; &quot;XmTextGetSelectionWcs&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
wchar_t * XmTextGetSelectionWcs(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextGetSelectionWcs</b> retrieves the value of the primary selection that is encoded in a wide character format. It returns a NULL pointer if no text is selected in the widget. The application is responsible for freeing the storage associated with the wide character buffer by calling <b>XtFree</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the wide character string that is associated with the primary selection in the Text widget.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextgetselection/">XmTextGetSelection</a></b>(3).</p>
