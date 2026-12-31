---
title: "xmtargetsarecompatible(3)"
name: "xmtargetsarecompatible"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtargetsarecompatible/"
description: "XmTargetsAreCompatible – A function that tests whether the target types match between a drop site and source object \"XmTargetsAreCompatible\" \"Drag and Drop functions\" \"XmTargetsAreCompatible\""
---

<p><b>XmTargetsAreCompatible</b> – A function that tests whether the target types match between a drop site and source object &quot;XmTargetsAreCompatible&quot; &quot;Drag and Drop functions&quot; &quot;XmTargetsAreCompatible&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragDrop.h&gt;
Boolean XmTargetsAreCompatible(
Display *display,
Atom *export_targets,
Cardinal num_export_targets,
Atom *import_targets,
Cardinal num_import_targets);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTargetsAreCompatible</b> determines whether the import targets of the destination match any of the export targets of a source. If there is at least one target in common, the function returns True.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the display connection.</dd> 
<dt><i>export_targets</i></dt> 
<dd>Specifies the list of target atoms associated with the source object. This resource identifies the selection targets the source can convert to.</dd> 
<dt><i>num_export_targets</i></dt> 
<dd>Specifies the number of entries in the list of export targets.</dd> 
<dt><i>import_targets</i></dt> 
<dd>Specifies the list of targets to be checked against the <b>XmNexportTargets</b> of the source associated with the specified DragContext</dd> 
<dt><i>num_import_targets</i></dt> 
<dd>Specifies the number of entries in the <i>import_targets</i> list.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a Boolean value that indicates whether the destination targets are compatible with the source targets. If there is at least one target in common, the routine returns True; otherwise, returns False.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdragcontext/">XmDragContext</a></b>(3) and <b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3).</p>
