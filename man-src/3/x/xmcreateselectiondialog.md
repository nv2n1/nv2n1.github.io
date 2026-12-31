---
title: "xmcreateselectiondialog(3)"
name: "xmcreateselectiondialog"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreateselectiondialog/"
description: "XmCreateSelectionDialog – The SelectionBox SelectionDialog convenience creation function \"XmCreateSelectionDialog\" \"creation functions\" \"XmCreateSelectionDialog\""
---

<p><b>XmCreateSelectionDialog</b> – The SelectionBox SelectionDialog convenience creation function &quot;XmCreateSelectionDialog&quot; &quot;creation functions&quot; &quot;XmCreateSelectionDialog&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/SelectioB.h&gt;
Widget XmCreateSelectionDialog(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateSelectionDialog</b> is a convenience creation function that creates a DialogShell and an unmanaged SelectionBox child of the DialogShell. A SelectionDialog offers the user a choice from a list of alternatives and gets a selection. It includes the following:</p>
<dl> 
<dt> •</dt> 
<dd>A scrolling list of alternatives</dd> 
<dt> •</dt> 
<dd>An editable text field for the selected alternative</dd> 
<dt> •</dt> 
<dd>Labels for the text field</dd> 
<dt> •</dt> 
<dd>Four buttons</dd>
</dl>
<p>The default button labels are <b>OK</b>, <b>Cancel</b>, <b>Apply</b>, and <b>Help</b>. One additional <b>WorkArea</b> child may be added to the SelectionBox after creation.</p>
<p><b>XmCreateSelectionDialog</b> forces the value of the SelectionBox resource <b>XmNdialogType</b> to <b>XmDIALOG_SELECTION</b>.</p>
<p><b>XmCreateSelectionDialog</b> forces the value of the Shell resource <b>XmNallowShellResize</b> to True.</p>
<p>Use <b>XtManageChild</b> to pop up the SelectionDialog (passing the SelectionBox as the widget parameter); use <b>XtUnmanageChild</b> to pop it down.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>)</dd>
</dl>
<p>For a complete definition of SelectionBox and its associated resources, see <b><a href="/docs/linux/man/3-xmselectionbox/">XmSelectionBox</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the SelectionBox widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmselectionbox/">XmSelectionBox</a></b>(3).</p>
