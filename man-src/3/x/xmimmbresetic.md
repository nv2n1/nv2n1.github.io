---
title: "xmimmbresetic(3)"
name: "xmimmbresetic"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmimmbresetic/"
description: "XmImMbResetIC – An input manager function that resets the input context for a widget"
---

<p><b>XmImMbResetIC</b> – An input manager function that resets the input context for a widget</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/XmIm.h&gt;
void XmImMbResetIC(
Widget widget,
char **mb);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmImMbResetIC</b> gets the XIC of the widget and resets it. It puts a pointer to a string containing the current preedit string to <i>mb</i>. The caller should free the returned string after use by calling <b>Xfree</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget.</dd> 
<dt><i>mb</i></dt> 
<dd>Contains a pointer to the preedit string upon return.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>None</p>
