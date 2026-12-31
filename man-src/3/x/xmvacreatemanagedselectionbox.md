---
title: "xmvacreatemanagedselectionbox(3)"
name: "xmvacreatemanagedselectionbox"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedselectionbox/"
description: "XmVaCreateSelectionBox, XmVaCreateManagedSelectionBox – A SelectionBox widget convenience creation functions. \"XmVaCreateToggleSelectionBox\" \"XmVaCreateManagedSelectionBox\" \"creation functions\" \"XmVaCreateSelectionBox\""
---

<p><b>XmVaCreateSelectionBox</b>, <b>XmVaCreateManagedSelectionBox</b> – A SelectionBox widget convenience creation functions. &quot;XmVaCreateToggleSelectionBox&quot; &quot;XmVaCreateManagedSelectionBox&quot; &quot;creation functions&quot; &quot;XmVaCreateSelectionBox&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/SelectioB.h&gt;
Widget XmVaCreateSelectionBox(
Widget parent,
String name,
...);
Widget XmVaCreateManagedSelectionBox(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateSelectionBox</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateSelectionBox</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of SelectionBox and its associated resources, see <b><a href="/docs/linux/man/3-xmselectionbox/">XmSelectionBox</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the SelectionBox widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmselectionbox/">XmSelectionBox</a></b>(3), <b><a href="/docs/linux/man/3-xmcreateselectionbox/">XmCreateSelectionBox</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
