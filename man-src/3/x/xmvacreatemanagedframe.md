---
title: "xmvacreatemanagedframe(3)"
name: "xmvacreatemanagedframe"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedframe/"
description: "XmVaCreateFrame, XmVaCreateManagedFrame – A Frame widget convenience creation functions. \"XmVaCreateFrame\" \"XmVaCreateManagedFrame\" \"creation functions\""
---

<p><b>XmVaCreateFrame</b>, <b>XmVaCreateManagedFrame</b> – A Frame widget convenience creation functions. &quot;XmVaCreateFrame&quot; &quot;XmVaCreateManagedFrame&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Frame.h&gt;
Widget XmVaCreateFrame(
Widget parent,
String name,
...);
Widget XmVaCreateManagedFrame(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a Frame widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateFrame</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedFrame</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of Frame and its associated resources, see <b><a href="/docs/linux/man/3-xmframe/">XmFrame</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Frame widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmframe/">XmFrame</a></b>(3), <b><a href="/docs/linux/man/3-xmcreateframe/">XmCreateFrame</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
