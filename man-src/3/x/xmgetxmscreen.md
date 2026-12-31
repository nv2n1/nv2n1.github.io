---
title: "xmgetxmscreen(3)"
name: "xmgetxmscreen"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmgetxmscreen/"
description: "XmGetXmScreen – A Screen function that returns the XmScreen object ID for a specified screen \"XmGetXmScreen\""
---

<p><b>XmGetXmScreen</b> – A Screen function that returns the XmScreen object ID for a specified screen &quot;XmGetXmScreen&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Screen.h&gt;
Widget XmGetXmScreen(
Screen *screen);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmGetXmScreen</b> returns the <b>XmScreen</b> object ID associated with a screen. The application can access and manipulate Screen resources with <b>XtGetValues</b> and <b>XtSetValues</b>.</p>
<dl> 
<dt><i>screen</i></dt> 
<dd>Specifies the screen for which the <b>XmScreen</b> ID is to be returned</dd>
</dl>
<p>For a complete definition of Screen and its associated resources, see <b><a href="/docs/linux/man/3-xmscreen/">XmScreen</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the <b>XmScreen</b> object ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmscreen/">XmScreen</a></b>(3).</p>
