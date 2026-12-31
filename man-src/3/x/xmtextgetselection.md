---
title: "xmtextgetselection(3)"
name: "xmtextgetselection"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextgetselection/"
description: "XmTextGetSelection – A Text function that retrieves the value of the primary selection \"XmTextGetSelection\" \"Text functions\" \"XmTextGetSelection\""
---

<p><b>XmTextGetSelection</b> – A Text function that retrieves the value of the primary selection &quot;XmTextGetSelection&quot; &quot;Text functions&quot; &quot;XmTextGetSelection&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
char * XmTextGetSelection(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextGetSelection</b> retrieves the value of the primary selection. It returns a NULL pointer if no text is selected in the widget. The application is responsible for freeing the storage associated with the string by calling <b>XtFree</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns a character pointer to the string that is associated with the primary selection.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextgetselectionwcs/">XmTextGetSelectionWcs</a></b>(3).</p>
