---
title: "xmgetdragcontext(3)"
name: "xmgetdragcontext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmgetdragcontext/"
description: "XmGetDragContext – A Drag and Drop function that retrieves the DragContext widget ID associated with a timestamp \"XmGetDragContext\" \"Drag and Drop functions\" \"XmGetDragContext\""
---

<p><b>XmGetDragContext</b> – A Drag and Drop function that retrieves the DragContext widget ID associated with a timestamp &quot;XmGetDragContext&quot; &quot;Drag and Drop functions&quot; &quot;XmGetDragContext&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragC.h&gt;
Widget XmGetDragContext(
Widget refwidget,
Time timestamp);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmGetDragContext</b> returns the widget ID of the active DragContext associated with a given display and timestamp. A timestamp uniquely identifies which DragContext is active when more than one drag and drop transaction has been initiated on a display. If the specified timestamp matches a timestamp processed between the start and finish of a single drag and drop transaction, the function returns the corresponding DragContext ID.</p>
<dl> 
<dt><i>refwidget</i></dt> 
<dd>Specifies the ID of the widget that the routine uses to identify the intended display. The function returns the ID of the DragContext associated with the display value passed by this widget.</dd> 
<dt><i>timestamp</i></dt> 
<dd>Specifies a timestamp.</dd>
</dl>
<p>For a complete definition of DragContext and its associated resources, see <b><a href="/docs/linux/man/3-xmdragcontext/">XmDragContext</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ID of the DragContext widget that is active for the specified timestamp. Otherwise, returns NULL if no active DragContext is found.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdragcontext/">XmDragContext</a></b>(3).</p>
