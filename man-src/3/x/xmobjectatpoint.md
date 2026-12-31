---
title: "xmobjectatpoint(3)"
name: "xmobjectatpoint"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmobjectatpoint/"
description: "XmObjectAtPoint – A toolkit function that determines which child intersects or comes closest to a specified point \"XmObjectAtPoint\""
---

<p><b>XmObjectAtPoint</b> – A toolkit function that determines which child intersects or comes closest to a specified point &quot;XmObjectAtPoint&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Widget XmObjectAtPoint(
Widget widget,
Position x,
Position y);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmObjectAtPoint</b> searches the child list of the specified manager <i>widget</i> and returns the child most closely associated with the specified <i>x</i>,<i>y</i> coordinate pair.</p>
<p>For the typical Motif manager <i>widget</i>, <b>XmObjectAtPoint</b> uses the following rules to determine the returned object:</p>
<dl> 
<dt> •</dt> 
<dd>If one child intersects <i>x,y</i>, <b>XmObjectAtPoint</b> returns the widget ID of that child.</dd> 
<dt> •</dt> 
<dd>If more than one child intersects <i>x,y</i>, <b>XmObjectAtPoint</b> returns the widget ID of the visible child.</dd> 
<dt> •</dt> 
<dd>If no child intersects <i>x</i>,<i>y</i>, <b>XmObjectAtPoint</b> returns NULL.</dd>
</dl>
<p>The preceding rules are only general. In fact, each manager <i>widget</i> is free to define &quot;most closely associated&quot; as it desires. For example, if no child intersects <i>x,y</i>, a manager might return the child closest to <i>x,y</i>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies a manager widget.</dd> 
<dt><i>x</i></dt> 
<dd>Specifies the x-coordinate about which you are seeking child information. The x-coordinate must be specified in pixels, relative to the left side of <i>manager</i>.</dd> 
<dt><i>y</i></dt> 
<dd>Specifies the y-coordinate about which you are seeking child information. The y-coordinate must be specified in pixels, relative to the top side of <i>manager</i>.</dd>
</dl> <h2>RETURN</h2>
<p>Returns the child of <i>manager</i> most closely associated with <i>x,y</i>. If none of its children are sufficiently associated with <i>x,y</i>, returns NULL.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmanager/">XmManager</a></b>(3).</p>
