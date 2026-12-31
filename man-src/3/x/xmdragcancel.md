---
title: "xmdragcancel(3)"
name: "xmdragcancel"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdragcancel/"
description: "XmDragCancel – A Drag and Drop function that terminates a drag transaction \"XmDragCancel\" \"Drag and Drop functions\" \"XmDragCancel\""
---

<p><b>XmDragCancel</b> – A Drag and Drop function that terminates a drag transaction &quot;XmDragCancel&quot; &quot;Drag and Drop functions&quot; &quot;XmDragCancel&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragDrop.h&gt;
void XmDragCancel(
Widget dragcontext);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDragCancel</b> terminates a drag operation and cancels any pending actions of the specified DragContext. This routine can only be called by the initiator client.</p>
<dl> 
<dt><i>dragcontext</i></dt> 
<dd>Specifies the ID of the DragContext widget associated with the drag and drop transaction to be terminated</dd>
</dl>
<p>For a complete definition of DragContext and its associated resources, see <b><a href="/docs/linux/man/3-xmdragcontext/">XmDragContext</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdragcontext/">XmDragContext</a></b>(3) and <b><a href="/docs/linux/man/3-xmdragstart/">XmDragStart</a></b>(3).</p>
