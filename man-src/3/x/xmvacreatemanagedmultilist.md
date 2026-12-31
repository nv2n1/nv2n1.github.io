---
title: "xmvacreatemanagedmultilist(3)"
name: "xmvacreatemanagedmultilist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedmultilist/"
description: "XmVaCreateMultiList, XmVaCreateManagedMultiList – A MultiList widget convenience creation functions. \"XmVaCreateToggleMultiList\" \"XmVaCreateManagedMultiList\" \"creation functions\" \"XmVaCreateMultiList\""
---

<p><b>XmVaCreateMultiList</b>, <b>XmVaCreateManagedMultiList</b> – A MultiList widget convenience creation functions. &quot;XmVaCreateToggleMultiList&quot; &quot;XmVaCreateManagedMultiList&quot; &quot;creation functions&quot; &quot;XmVaCreateMultiList&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MultiList.h&gt;
Widget XmVaCreateMultiList(
Widget parent,
String name,
...);
Widget XmVaCreateManagedMultiList(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateMultiList</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateMultiList</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of MultiList and its associated resources, see <b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the MultiList widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmultilist/">XmMultiList</a></b>(3), <b>XmCreateMultiList</b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
