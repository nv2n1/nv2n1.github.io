---
title: "xmtextgetstring(3)"
name: "xmtextgetstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextgetstring/"
description: "XmTextGetString – A Text function that accesses the string value \"XmTextGetString\" \"Text functions\" \"XmTextGetString\""
---

<p><b>XmTextGetString</b> – A Text function that accesses the string value &quot;XmTextGetString&quot; &quot;Text functions&quot; &quot;XmTextGetString&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
char * XmTextGetString(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextGetString</b> accesses the string value of the Text widget. The application is responsible for freeing the storage associated with the string by calling <b>XtFree</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns a character pointer to the string value of the text widget. This returned value is a copy of the value of the <b>XmNvalue</b> resource. Returns an empty string if the length of the Text widget's string is 0 (zero).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextgetstringwcs/">XmTextGetStringWcs</a></b>(3).</p>
