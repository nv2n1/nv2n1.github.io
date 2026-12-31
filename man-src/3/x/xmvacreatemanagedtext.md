---
title: "xmvacreatemanagedtext(3)"
name: "xmvacreatemanagedtext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedtext/"
description: "XmVaCreateText, XmVaCreateManagedText – A Text widget convenience creation functions. \"XmVaCreateToggleText\" \"XmVaCreateManagedText\" \"creation functions\" \"XmVaCreateText\""
---

<p><b>XmVaCreateText</b>, <b>XmVaCreateManagedText</b> – A Text widget convenience creation functions. &quot;XmVaCreateToggleText&quot; &quot;XmVaCreateManagedText&quot; &quot;creation functions&quot; &quot;XmVaCreateText&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
Widget XmVaCreateText(
Widget parent,
String name,
...);
Widget XmVaCreateManagedText(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateText</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateText</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Text widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatetext/">XmCreateText</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
