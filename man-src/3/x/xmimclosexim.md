---
title: "xmimclosexim(3)"
name: "xmimclosexim"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmimclosexim/"
description: "XmImCloseXIM – An input manager function that releases the input method associated with a specified widget \"XmImCloseXIM\" \"input manager functions\" \"XmImCloseXIM\""
---

<p><b>XmImCloseXIM</b> – An input manager function that releases the input method associated with a specified widget &quot;XmImCloseXIM&quot; &quot;input manager functions&quot; &quot;XmImCloseXIM&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/XmIm.h&gt;
void XmImCloseXIM(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmImCloseXIM</b> closes all input contexts associated with the Input Method (IM) of <i>widget</i>. <i>widget</i> is used to identify the Display that specifies the Input Method opened for the widget. Upon closure, all widgets registered with the input contexts are unregistered. Also, the Input Method specified by Display is closed.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of a widget whose reference Input Method is to be closed.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmimgetxim/">XmImGetXIM</a></b>(3) and <b><a href="/docs/linux/man/3-xmimregister/">XmImRegister</a></b>(3).</p>
