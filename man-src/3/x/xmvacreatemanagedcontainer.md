---
title: "xmvacreatemanagedcontainer(3)"
name: "xmvacreatemanagedcontainer"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedcontainer/"
description: "XmVaCreateContainer, XmVaCreateManagedContainer – A Container widget convenience creation functions. \"XmVaCreateContainer\" \"XmVaCreateManagedContainer\" \"creation functions\""
---

<p><b>XmVaCreateContainer</b>, <b>XmVaCreateManagedContainer</b> – A Container widget convenience creation functions. &quot;XmVaCreateContainer&quot; &quot;XmVaCreateManagedContainer&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Container.h&gt;
Widget XmVaCreateContainer(
Widget parent,
String name,
...);
Widget XmVaCreateManagedContainer(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a Container widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateContainer</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreatemanagedContainer</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of Container and its associated resources, see <b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Container widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatecontainer/">XmCreateContainer</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
