---
title: "xmgetdestination(3)"
name: "xmgetdestination"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmgetdestination/"
description: "XmGetDestination – A function that returns the widget ID of the widget to be used as the current destination for quick paste and certain clipboard operations \"XmGetDestination\""
---

<p><b>XmGetDestination</b> – A function that returns the widget ID of the widget to be used as the current destination for quick paste and certain clipboard operations &quot;XmGetDestination&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Widget XmGetDestination(
Display *display);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmGetDestination</b> returns the widget that is the current destination on the specified display. The destination is generally the last editable widget on which a select, edit, insert, or paste operation was performed and is the destination for quick paste and certain clipboard functions. The destination is NULL until a keyboard or mouse operation has been done on an editable widget. Refer to the <i>Motif Programmer's Guide</i> for a description of keyboard focus.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the display whose destination widget is to be queried</dd>
</dl> <h2>RETURN</h2>
<p>Returns the widget ID for the current destination or NULL if there is no current destination.</p>
