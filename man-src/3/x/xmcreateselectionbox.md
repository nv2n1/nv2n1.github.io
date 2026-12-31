---
title: "xmcreateselectionbox(3)"
name: "xmcreateselectionbox"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreateselectionbox/"
description: "XmCreateSelectionBox – The SelectionBox widget creation function \"XmCreateSelectionBox\" \"creation functions\" \"XmCreateSelectionBox\""
---

<p><b>XmCreateSelectionBox</b> – The SelectionBox widget creation function &quot;XmCreateSelectionBox&quot; &quot;creation functions&quot; &quot;XmCreateSelectionBox&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/SelectioB.h&gt;
Widget XmCreateSelectionBox(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateSelectionBox</b> creates an unmanaged SelectionBox. A SelectionBox is used to get a selection from a list of alternatives from the user and includes the following:</p>
<dl> 
<dt> •</dt> 
<dd>A scrolling list of alternatives</dd> 
<dt> •</dt> 
<dd>An editable text field for the selected alternative</dd> 
<dt> •</dt> 
<dd>Labels for the list and text field</dd> 
<dt> •</dt> 
<dd>Three or four buttons</dd>
</dl>
<p>The default button labels are <b>OK</b>, <b>Cancel</b>, and <b>Help</b>. By default, an <b>Apply</b> button is also created. If the parent of the SelectionBox is a DialogShell, it is managed; otherwise it is unmanaged. Additional work area children may be added to the SelectionBox after creation.</p>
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
