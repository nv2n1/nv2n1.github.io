---
title: "xmcreatefileselectiondialog(3)"
name: "xmcreatefileselectiondialog"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatefileselectiondialog/"
description: "XmCreateFileSelectionDialog – The FileSelectionBox FileSelectionDialog convenience creation function \"XmCreateFileSelection\\%Dialog\" \"creation functions\" \"XmCreateFileSelection\\%Dialog\""
---

<p><b>XmCreateFileSelectionDialog</b> – The FileSelectionBox FileSelectionDialog convenience creation function &quot;XmCreateFileSelection\%Dialog&quot; &quot;creation functions&quot; &quot;XmCreateFileSelection\%Dialog&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/FileSB.h&gt;
Widget XmCreateFileSelectionDialog(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateFileSelectionDialog</b> is a convenience creation function that creates a DialogShell and an unmanaged FileSelectionBox child of the DialogShell. A FileSelectionDialog selects a file. It includes the following:</p>
<dl> 
<dt> •</dt> 
<dd>An editable text field for the directory mask</dd> 
<dt> •</dt> 
<dd>A scrolling list of filenames</dd> 
<dt> •</dt> 
<dd>An editable text field for the selected file</dd> 
<dt> •</dt> 
<dd>Labels for the list and text fields</dd> 
<dt> •</dt> 
<dd>Four buttons</dd>
</dl>
<p>The default button labels are <b>OK</b>, <b>Filter</b>, <b>Cancel</b>, and <b>Help</b>. One additional <b>WorkArea</b> child may be added to the FileSelectionBox after creation.</p>
<p>Use <b>XtManageChild</b> to pop up the FileSelectionDialog (passing the FileSelectionBox as the widget parameter); use <b>XtUnmanageChild</b> to pop it down.</p>
<p><b>XmCreateFileSelectionDialog</b> forces the value of the Shell resource <b>XmNallowShellResize</b> to True.</p>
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
<p>For a complete definition of FileSelectionBox and its associated resources, see <b><a href="/docs/linux/man/3-xmfileselectionbox/">XmFileSelectionBox</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the FileSelectionBox widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfileselectionbox/">XmFileSelectionBox</a></b>(3).</p>
