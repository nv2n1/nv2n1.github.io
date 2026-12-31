---
title: "xmvacreatemanagedmainwindow(3)"
name: "xmvacreatemanagedmainwindow"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedmainwindow/"
description: "XmVaCreateMainWindow, XmVaCreateManagedMainWindow – A MainWindow widget convenience creation functions. \"XmVaCreateMainWindow\" \"XmVaCreateManagedMainWindow\" \"creation functions\""
---

<p><b>XmVaCreateMainWindow</b>, <b>XmVaCreateManagedMainWindow</b> – A MainWindow widget convenience creation functions. &quot;XmVaCreateMainWindow&quot; &quot;XmVaCreateManagedMainWindow&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MainW.h&gt;
Widget XmVaCreateMainWindow(
Widget parent,
String name,
...);
Widget XmVaCreateManagedMainWindow(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a MainWindow widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateMainWindow</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedMainWindow</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of MainWindow and its associated resources, see <b><a href="/docs/linux/man/3-xmmainwindow/">XmMainWindow</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the MainWindow widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmainwindow/">XmMainWindow</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatemainwindow/">XmCreateMainWindow</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
