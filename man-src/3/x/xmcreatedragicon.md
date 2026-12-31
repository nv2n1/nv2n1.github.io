---
title: "xmcreatedragicon(3)"
name: "xmcreatedragicon"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatedragicon/"
description: "XmCreateDragIcon – A Drag and Drop function that creates a DragIcon widget \"XmCreateDragIcon\" \"Drag and Drop functions\" \"XmCreateDragIcon\" \"creation functions\" \"XmCreateDragIcon\""
---

<p><b>XmCreateDragIcon</b> – A Drag and Drop function that creates a DragIcon widget &quot;XmCreateDragIcon&quot; &quot;Drag and Drop functions&quot; &quot;XmCreateDragIcon&quot; &quot;creation functions&quot; &quot;XmCreateDragIcon&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragIcon.h&gt;
Widget XmCreateDragIcon(
Widget widget,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateDragIcon</b> creates a DragIcon and returns the associated widget ID.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget that the function uses to access default values for visual attributes of the DragIcon. This widget may be different than the actual parent of the DragIcon.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the DragIcon widget.</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list.</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>).</dd>
</dl>
<p>For a complete definition of DragIcon and its associated resources, see <b><a href="/docs/linux/man/3-xmdragicon/">XmDragIcon</a></b>(3).</p> <h2>RETURN</h2>
<p>The function creates a DragIcon and returns the associated widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdragcontext/">XmDragContext</a></b>(3), <b><a href="/docs/linux/man/3-xmdragicon/">XmDragIcon</a></b>(3), and <b><a href="/docs/linux/man/3-xmscreen/">XmScreen</a></b>(3).</p>
