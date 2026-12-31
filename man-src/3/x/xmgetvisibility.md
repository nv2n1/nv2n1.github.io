---
title: "xmgetvisibility(3)"
name: "xmgetvisibility"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmgetvisibility/"
description: "XmGetVisibility – A function that determines if a widget is visible \"XmGetVisibility\""
---

<p><b>XmGetVisibility</b> – A function that determines if a widget is visible &quot;XmGetVisibility&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmVisibility XmGetVisibility(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmGetVisibility</b> returns the visibility state of the specified widget. It checks to see if some part of the widget's rectangular area is unobscured by the widget's ancestors, or some part of the widget's rectangular area is inside the work window (but possibly outside the clip window) of a ScrolledWindow whose <b>XmNscrollingPolicy</b> is <b>XmAUTOMATIC</b> and whose <b>XmNtraverseObscuredCallback</b> is not NULL.</p>
<p><b>XmGetVisibility</b> does not check to see if <i>widget</i> is obscured by its siblings or by siblings of its ancestors. Consequently, <b>XmGetVisibility</b> returns <b>XmVISIBILITY_UNOBSCURED</b> for widgets which are completely or partially covered by one or more siblings of <i>widget</i> by one or more siblings of ancestors of <i>widget</i>.</p>
<p>When a widget which is unrealized is being queried, it is indicated that the widget is fully obscured. If an application unmaps a <i>widget</i> that has its <b>XmNmappedWhenManaged</b> resource set to True, the return value is undefined. When a widget which is unmanaged is being queried, it is indicated that the widget is fully obscured.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget</dd>
</dl> <h2>RETURN</h2>
<p>Returns one of the following values:</p>
<dl> 
<dt><b>XmVISIBILITY_UNOBSCURED</b></dt> 
<dd>Indicates that the widget is mapped, not obscured, and is completely visible on the screen.</dd> 
<dt><b>XmVISIBILITY_PARTIALLY_OBSCURED</b></dt> 
<dd>Indicates that the widget is mapped, and is not completely visible on the screen (partially obscured).</dd> 
<dt><b>XmVISIBILITY_FULLY_OBSCURED</b></dt> 
<dd>Indicates that the widget is not at all visible on the screen.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmistraversable/">XmIsTraversable</a></b>(3), <b><a href="/docs/linux/man/3-xmmanager/">XmManager</a></b>(3), and <b><a href="/docs/linux/man/3-xmprocesstraversal/">XmProcessTraversal</a></b>(3).</p>
