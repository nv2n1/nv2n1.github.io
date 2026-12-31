---
title: "xmdropsiteconfigurestackingorder(3)"
name: "xmdropsiteconfigurestackingorder"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdropsiteconfigurestackingorder/"
description: "XmDropSiteConfigureStackingOrder – A Drag and Drop function that reorders a stack of widgets that are registered drop sites \"XmDropSiteConfigureStack\\%ingOrder\" \"Drag and Drop functions\"..."
---

<p><b>XmDropSiteConfigureStackingOrder</b> – A Drag and Drop function that reorders a stack of widgets that are registered drop sites &quot;XmDropSiteConfigureStack\%ingOrder&quot; &quot;Drag and Drop functions&quot; &quot;XmDropSiteConfigureStack\%ingOrder&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragDrop.h&gt;
void XmDropSiteConfigureStackingOrder(
Widget widget,
Widget sibling,
Cardinal stack_mode);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDropSiteConfigureStackingOrder</b> changes the stacking order of the drop site specified by <i>widget</i>. The stacking order controls the manner in which drag-under effects are clipped by overlapping siblings, regardless of whether they are active. The stack mode is relative either to the entire stack, or to another drop site within the stack. The stack order can be modified only if the drop sites are siblings in both the widget and drop site hierarchy, and the widget parent of the drop sites is registered as a composite drop site.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the drop site to be restacked.</dd> 
<dt><i>sibling</i></dt> 
<dd>Specifies a sibling drop site for stacking operations. If specified, then <i>widget</i> is restacked relative to this drop site's stack position.</dd> 
<dt><i>stack_mode</i></dt> 
<dd>Specifies the new stack position for the specified widget. The values are <b>XmABOVE</b> and <b>XmBELOW</b>. If a sibling is specified, then <i>widget</i> is restacked as follows:</dd>
</dl> <dl> 
<dt><b>XmABOVE</b></dt> 
<dd>The widget is placed just above the sibling.</dd> 
<dt><b>XmBELOW</b></dt> 
<dd>The widget is placed just below the sibling.</dd>
<dd>If the <i>sibling</i> parameter is not specified, then <i>widget</i> is restacked as follows:</dd></dl> <dl> 
<dt><b>XmABOVE</b></dt> 
<dd>The widget is placed at the top of the stack.</dd> 
<dt><b>XmBELOW</b></dt> 
<dd>The widget is placed at the bottom of the stack.</dd>
</dl> <p>For a complete definition of DropSite and its associated resources, see <b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsiteretrieve/">XmDropSiteRetrieve</a></b>(3), and <b><a href="/docs/linux/man/3-xmdropsitequerystackingorder/">XmDropSiteQueryStackingOrder</a></b>(3).</p>
