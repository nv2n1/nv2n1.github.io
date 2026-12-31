---
title: "xmgetxmdisplay(3)"
name: "xmgetxmdisplay"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmgetxmdisplay/"
description: "XmGetXmDisplay – A Display function that returns the XmDisplay object ID for a specified display \"XmGetXmDisplay\" \"Display functions\" \"XmGetXmDisplay\""
---

<p><b>XmGetXmDisplay</b> – A Display function that returns the XmDisplay object ID for a specified display &quot;XmGetXmDisplay&quot; &quot;Display functions&quot; &quot;XmGetXmDisplay&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Display.h&gt;
Widget XmGetXmDisplay(
Display *display);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmGetXmDisplay</b> returns the <b>XmDisplay</b> object ID associated with a display. The application can access Display resources with <b>XtGetValues</b>.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the display for which the <b>XmDisplay</b> object ID is to be returned</dd>
</dl>
<p>For a complete definition of Display and its associated resources, see <b><a href="/docs/linux/man/3-xmdisplay/">XmDisplay</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the <b>XmDisplay</b> object ID for the specified display.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdisplay/">XmDisplay</a></b>(3).</p>
