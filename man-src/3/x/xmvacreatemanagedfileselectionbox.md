---
title: "xmvacreatemanagedfileselectionbox(3)"
name: "xmvacreatemanagedfileselectionbox"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedfileselectionbox/"
description: "XmVaCreateFileSelectionBox, XmVaCreateManagedFileSelectionBox – A FileSelectionBox widget convenience creation functions. \"XmVaCreateFileSelectionBox\" \"XmVaCreateManagedFileSelectionBox\" \"creation functions\""
---

<p><b>XmVaCreateFileSelectionBox</b>, <b>XmVaCreateManagedFileSelectionBox</b> – A FileSelectionBox widget convenience creation functions. &quot;XmVaCreateFileSelectionBox&quot; &quot;XmVaCreateManagedFileSelectionBox&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/FileSB.h&gt;
Widget XmVaCreateFileSelectionBox(
Widget parent,
String name,
...);
Widget XmVaCreateManagedFileSelectionBox(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a FileSelectionBox widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateFileSelectionBox</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedFileSelectionBox</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of FileSelectionBox and its associated resources, see <b><a href="/docs/linux/man/3-xmfileselectionbox/">XmFileSelectionBox</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the FileSelectionBox widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcreatefileselectionbox/">XmCreateFileSelectionBox</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xmfileselectionbox/">XmFileSelectionBox</a></b>(3).</p>
