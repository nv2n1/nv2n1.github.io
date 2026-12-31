---
title: "xmvacreatemanagedoutline(3)"
name: "xmvacreatemanagedoutline"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedoutline/"
description: "XmVaCreateOutline, XmVaCreateManagedOutline – A Outline widget convenience creation functions. \"XmVaCreateOutline\" \"XmVaCreateManagedOutline\" \"creation functions\""
---

<p><b>XmVaCreateOutline</b>, <b>XmVaCreateManagedOutline</b> – A Outline widget convenience creation functions. &quot;XmVaCreateOutline&quot; &quot;XmVaCreateManagedOutline&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Outline.h&gt;
Widget XmVaCreateOutline(
Widget parent,
String name,
...);
Widget XmVaCreateManagedOutline(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a Outline widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateOutline</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedOutline</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of Outline and its associated resources, see <b><a href="/docs/linux/man/3-xmoutline/">XmOutline</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Outline widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcreateoutline/">XmCreateOutline</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xmoutline/">XmOutline</a></b>(3).</p>
