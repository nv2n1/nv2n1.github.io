---
title: "xmcontainergetitemchildren(3)"
name: "xmcontainergetitemchildren"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcontainergetitemchildren/"
description: "XmContainerGetItemChildren – Container widget function to find all children of an item \"XmContainerGetItemChildren\" \"XmContainer\""
---

<p><b>XmContainerGetItemChildren</b> – Container widget function to find all children of an item &quot;XmContainerGetItemChildren&quot; &quot;XmContainer&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Container.h&gt;
int XmContainerGetItemChildren(
Widget container,
Widget item,
WidgetList * item_children);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmContainerGetItemChildren</b> allocates a WidgetList and stores within it the widget IDs of all widgets that have <i>item</i> specified as the value of their <b>XmNentryParent</b> resource. The application programmer is responsible for freeing the allocated WidgetList using XtFree. The number of widget IDs returned in <i>item_children</i> is returned by the function. If no widgets specify <i>item</i> as the value of their <b>XmNentryParent</b> resource, the function returns zero and <i>item_children</i> is left unchanged.</p>
<dl> 
<dt><i>container</i></dt> 
<dd>Specifies the Container widget ID.</dd> 
<dt><i>item</i></dt> 
<dd>Specifies a widgetID within <i>container</i>.</dd> 
<dt><i>item_children</i></dt> 
<dd>Returned array of Widgets.</dd>
</dl>
<p>For a complete definition of Container and its associated resources, see <b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3).</p> <h2>RETURN</h2>
<p>This function returns a count of all widgets that have <i>item</i> specified as the value of their <b>XmNentryParent</b> resource.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3).</p>
