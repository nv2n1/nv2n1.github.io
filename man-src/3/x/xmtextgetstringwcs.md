---
title: "xmtextgetstringwcs(3)"
name: "xmtextgetstringwcs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextgetstringwcs/"
description: "XmTextGetStringWcs – A Text function that retrieves a copy of the wide character string value of a Text widget \"XmTextGetStringWcs\" \"Text functions\" \"XmTextGetStringWcs\""
---

<p><b>XmTextGetStringWcs</b> – A Text function that retrieves a copy of the wide character string value of a Text widget &quot;XmTextGetStringWcs&quot; &quot;Text functions&quot; &quot;XmTextGetStringWcs&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
wchar_t * XmTextGetStringWcs(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextGetStringWcs</b> retrieves a copy of the wide character string value of the Text widget. The application is responsible for freeing the storage associated with the string by calling <b>XtFree</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the wide character string value of the Text widget. The function returns an empty string if the length of the Text widget's string is 0 (zero).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3) and <b><a href="/docs/linux/man/3-xmtextgetstring/">XmTextGetString</a></b>(3).</p>
