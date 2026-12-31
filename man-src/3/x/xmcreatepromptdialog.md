---
title: "xmcreatepromptdialog(3)"
name: "xmcreatepromptdialog"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatepromptdialog/"
description: "XmCreatePromptDialog – The SelectionBox PromptDialog convenience creation function \"XmCreatePromptDialog\" \"creation functions\" \"XmCreatePromptDialog\""
---

<p><b>XmCreatePromptDialog</b> – The SelectionBox PromptDialog convenience creation function &quot;XmCreatePromptDialog&quot; &quot;creation functions&quot; &quot;XmCreatePromptDialog&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/SelectioB.h&gt;
Widget XmCreatePromptDialog(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreatePromptDialog</b> is a convenience creation function that creates a DialogShell and an unmanaged SelectionBox child of the DialogShell. A PromptDialog prompts the user for text input. It includes a message, a text input region, and three managed buttons. The default button labels are <b>OK</b>, <b>Cancel</b>, and <b>Help</b>. An additional button, with <b>Apply</b> as the default label, is created unmanaged; it may be explicitly managed if needed. One additional <b>WorkArea</b> child may be added to the SelectionBox after creation.</p>
<p><b>XmCreatePromptDialog</b> forces the value of the SelectionBox resource <b>XmNdialogType</b> to <b>XmDIALOG_PROMPT</b>.</p>
<p>Use <b>XtManageChild</b> to pop up the PromptDialog (passing the SelectionBox as the widget parameter); use <b>XtUnmanageChild</b> to pop it down.</p>
<p><b>XmCreatePromptDialog</b> forces the value of the Shell resource <b>XmNallowShellResize</b> to True.</p>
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
