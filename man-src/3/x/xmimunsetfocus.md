---
title: "xmimunsetfocus(3)"
name: "xmimunsetfocus"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmimunsetfocus/"
description: "XmImUnsetFocus – An input manager function that notifies an input method that a widget has lost input focus \"XmImUnsetFocus\" \"input manager functions\" \"XmImUnsetFocus\""
---

<p><b>XmImUnsetFocus</b> – An input manager function that notifies an input method that a widget has lost input focus &quot;XmImUnsetFocus&quot; &quot;input manager functions&quot; &quot;XmImUnsetFocus&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/XmIm.h&gt;
void XmImUnsetFocus(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmImUnsetFocus</b> unsets a specified widget's focus, then notifies the input manager that the specified widget has lost its input focus.</p>
<p>Note that the Text, TextField, and List widgets already call the <b>XmImUnsetFocus</b> internally. Therefore, further calls to the <b>XmImUnsetFocus</b> function for those widgets are unnecessary.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget registered with the input manager</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmimsetfocusvalues/">XmImSetFocusValues</a></b>(3) and <b><a href="/docs/linux/man/3-xmimvasetfocusvalues/">XmImVaSetFocusValues</a></b>(3).</p>
