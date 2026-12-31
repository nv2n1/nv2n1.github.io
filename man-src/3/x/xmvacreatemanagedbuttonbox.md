---
title: "xmvacreatemanagedbuttonbox(3)"
name: "xmvacreatemanagedbuttonbox"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedbuttonbox/"
description: "XmVaCreateButtonBox, XmVaCreateManagedButtonBox – A ButtonBox widget convenience creation functions. \"XmVaCreateButtonBox\" \"XmVaCreateManagedButtonBox\" \"creation functions\""
---

<p><b>XmVaCreateButtonBox</b>, <b>XmVaCreateManagedButtonBox</b> – A ButtonBox widget convenience creation functions. &quot;XmVaCreateButtonBox&quot; &quot;XmVaCreateManagedButtonBox&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ButtonBox.h&gt;
Widget XmVaCreateButtonBox(
Widget parent,
String name,
...);
Widget XmVaCreateManagedButtonBox(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a ButtonBox widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateButtonBox</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedButtonBox</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of ButtonBox and its associated resources, see <b><a href="/docs/linux/man/3-xmbuttonbox/">XmButtonBox</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ButtonBox widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmbuttonbox/">XmButtonBox</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatebuttonbox/">XmCreateButtonBox</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
