---
title: "xmhierarchygetchildnodes(3)"
name: "xmhierarchygetchildnodes"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmhierarchygetchildnodes/"
description: "XmHierarchyGetChildNodes – A List function that returns all instances of an item in the list \"XmListGetMatchPos\" \"List functions\" \"XmListGetMatchPos\""
---

<p><b>XmHierarchyGetChildNodes</b> – A List function that returns all instances of an item in the list &quot;XmListGetMatchPos&quot; &quot;List functions&quot; &quot;XmListGetMatchPos&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Hierarchy.h&gt;
WidgetList XmHierarchyGetChildNodes(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmHierarchyGetChildNodes</b> is a function that returns a list of child nodes of a Hierarchy.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the Hierarchy widget.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmhierarchy/">XmHierarchy</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns WidgetList with child nodes of the hierarchy, or NULL if the hierarchy contains no children.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmhierarchy/">XmHierarchy</a></b>(3).</p>
