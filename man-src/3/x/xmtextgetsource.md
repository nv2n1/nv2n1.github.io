---
title: "xmtextgetsource(3)"
name: "xmtextgetsource"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextgetsource/"
description: "XmTextGetSource – A Text function that accesses the source of the widget \"XmTextGetSource\" \"Text functions\" \"XmTextGetSource\""
---

<p><b>XmTextGetSource</b> – A Text function that accesses the source of the widget &quot;XmTextGetSource&quot; &quot;Text functions&quot; &quot;XmTextGetSource&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
XmTextSource XmTextGetSource(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextGetSource</b> accesses the source of the Text widget. Text widgets can share sources of text so that editing in one widget is reflected in another. This function accesses the source of one widget so that it can be made the source of another widget, using the function <b><a href="/docs/linux/man/3-xmtextsetsource/">XmTextSetSource</a></b>(3).</p>
<p>Setting a new text source destroys the old text source if no other Text widgets are using that source. To replace a text source but keep it for later use, create an unmanaged Text widget and set its source to the text source you want to keep.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns an <b>XmTextSource</b> value that represents the source of the Text widget.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
