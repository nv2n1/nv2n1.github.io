---
title: "xmvacreatemanagedarrowbutton(3)"
name: "xmvacreatemanagedarrowbutton"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedarrowbutton/"
description: "XmVaCreateArrowButton, XmVaCreateManagedArrowButton – A ArrowButton widget convenience creation functions. \"XmVaCreateArrowButton\" \"XmVaCreateManagedArrowButton\" \"creation functions\""
---

<p><b>XmVaCreateArrowButton</b>, <b>XmVaCreateManagedArrowButton</b> – A ArrowButton widget convenience creation functions. &quot;XmVaCreateArrowButton&quot; &quot;XmVaCreateManagedArrowButton&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ArrowB.h&gt;
Widget XmVaCreateArrowButton(
Widget parent,
String name,
...);
Widget XmVaCreateManagedArrowButton(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a ArrowButton widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateArrowButton</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedArrowButton</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of ArrowButton and its associated resources, see <b><a href="/docs/linux/man/3-xmarrowbutton/">XmArrowButton</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ArrowButton widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmarrowbutton/">XmArrowButton</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatearrowbutton/">XmCreateArrowButton</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
