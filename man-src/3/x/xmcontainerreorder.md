---
title: "xmcontainerreorder(3)"
name: "xmcontainerreorder"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcontainerreorder/"
description: "XmContainerReorder – Container widget function to reorder children \"XmContainerReorder\" \"XmContainer\""
---

<p><b>XmContainerReorder</b> – Container widget function to reorder children &quot;XmContainerReorder&quot; &quot;XmContainer&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Container.h&gt;
void XmContainerReorder(
Widget container,
WidgetList widgets,
int num_widgets);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmContainerReorder</b> obtains the <b>XmNpositionIndex</b> constraint resources of each widget specified in <i>widgets</i>, sorts them in ascending order, and inserts the <b>XmNpositionIndex</b> constraint resources in the new order into each widget. If the <b>XmNlayoutType</b> resource of Container is <b>XmOUTLINE</b> or <b>XmDETAIL</b>, <b>XmContainerReorder</b> will force a layout of all items.</p>
<dl> 
<dt><i>container</i></dt> 
<dd>Specifies the Container widget ID.</dd> 
<dt><i>widgets</i></dt> 
<dd>Specifies an array of widget children of <i>container</i>.</dd> 
<dt><i>num_widgets</i></dt> 
<dd>Specifies the number of items in the <i>widgets</i> array.</dd>
</dl>
<p>For a complete definition of Container and its associated resources, see <b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3).</p>
