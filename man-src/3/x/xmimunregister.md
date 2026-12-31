---
title: "xmimunregister(3)"
name: "xmimunregister"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmimunregister/"
description: "XmImUnregister – An input manager function that removes a widget from association with its input manager \"XmImUnregister\" \"input manager functions\" \"XmImUnregister\""
---

<p><b>XmImUnregister</b> – An input manager function that removes a widget from association with its input manager &quot;XmImUnregister&quot; &quot;input manager functions&quot; &quot;XmImUnregister&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/XmIm.h&gt;
void XmImUnregister(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmImUnregister</b> removes the specified widget from the list of widgets registered for input by the input manager.</p>
<p>Note that the Text, TextField, and List widgets already call the <b>XmImRegister</b> internally. You should call the <b>XmImUnregister</b> function for these widgets before calling <b>XmImRegister</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget to be unregistered</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmimregister/">XmImRegister</a></b>(3).</p>
