---
title: "xmdragstart(3)"
name: "xmdragstart"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdragstart/"
description: "XmDragStart – A Drag and Drop function that initiates a drag and drop transaction \"XmDragStart\" \"Drag and Drop functions\" \"XmDragStart\""
---

<p><b>XmDragStart</b> – A Drag and Drop function that initiates a drag and drop transaction &quot;XmDragStart&quot; &quot;Drag and Drop functions&quot; &quot;XmDragStart&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragDrop.h&gt;
Widget XmDragStart(
Widget widget,
XEvent *event,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDragStart</b> initiates a drag operation. This routine returns the DragContext widget that it initializes for the associated drag transaction. The toolkit is responsible for freeing the DragContext when the drag and drop transaction is complete.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the smallest widget and/or gadget that encloses the source elements selected for a drag operation.</dd> 
<dt><i>event</i></dt> 
<dd>Specifies the <b>XEvent</b> that triggered the drag operation. This event must be a ButtonPress event.</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list. Any <b>XmDragContext</b> resources not specified in the argument list are obtained from the resource database or are set to their default values.</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>)</dd>
</dl>
<p>For a complete definition of DragContext and its associated resources, see <b><a href="/docs/linux/man/3-xmdragcontext/">XmDragContext</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ID of the DragContext widget that controls this drag and drop transaction. Returns NULL if the drag cannot be initiated.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdragcancel/">XmDragCancel</a></b>(3) and <b><a href="/docs/linux/man/3-xmdragcontext/">XmDragContext</a></b>(3).</p>
