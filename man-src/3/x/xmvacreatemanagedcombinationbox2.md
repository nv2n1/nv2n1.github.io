---
title: "xmvacreatemanagedcombinationbox2(3)"
name: "xmvacreatemanagedcombinationbox2"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedcombinationbox2/"
description: "XmVaCreateCombinationBox2, XmVaCreateManagedCombinationBox2 – A Form widget convenience creation functions. \"XmVaCreateCombinationBox2\" \"XmVaCreateManagedCombinationBox2\" \"creation functions\""
---

<p><b>XmVaCreateCombinationBox2</b>, <b>XmVaCreateManagedCombinationBox2</b> – A Form widget convenience creation functions. &quot;XmVaCreateCombinationBox2&quot; &quot;XmVaCreateManagedCombinationBox2&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ComboBox2.h&gt;
Widget XmVaCreateCombinationBox2(
Widget parent,
String name,
...);
Widget XmVaCreateManagedCombinationBox2(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a CombinationBox2 widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateCombinationBox2</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedCombinationBox2</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of Form and its associated resources, see <b>XmCombinationBox2</b>(3).</p> <h2>RETURN</h2>
<p>Returns the CombinationBox2 widget ID.</p> <h2>RELATED</h2>
<p><b>XmCombinationBox2</b>(3), <b><a href="/docs/linux/man/3-xmcreatecombinationbox2/">XmCreateCombinationBox2</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3).</p>
