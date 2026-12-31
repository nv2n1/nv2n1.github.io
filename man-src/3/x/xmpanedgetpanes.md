---
title: "xmpanedgetpanes(3)"
name: "xmpanedgetpanes"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmpanedgetpanes/"
description: "XmPanedGetPanes – A Paned function that returns the number of panes in the paned widget \"XmPanedGetPanes\" \"Paned functions\" \"XmPanedGetPanes\""
---

<p><b>XmPanedGetPanes</b> – A Paned function that returns the number of panes in the paned widget &quot;XmPanedGetPanes&quot; &quot;Paned functions&quot; &quot;XmPanedGetPanes&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Paned.h&gt;
int         XmPanedGetPanes(
Widget      widget,
WidgetList *panes,
int        *num);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmPanedGetPanes</b> Returns the number of panes in the paned widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Paned widget ID</dd>
</dl> <h2>RETURN</h2>
<dl> 
<dt><i>panes</i></dt> 
<dd>Specifies the list of all panes contained in this widget</dd> 
<dt><i>num</i></dt> 
<dd>Specifies the number of panes in the paned widget</dd>
</dl>
<p>Returns the number of panes in the paned widget.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmpaned/">XmPaned</a></b>(3).</p>
