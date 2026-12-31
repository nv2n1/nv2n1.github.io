---
title: "xmvacreatemanagedpushbuttongadget(3)"
name: "xmvacreatemanagedpushbuttongadget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedpushbuttongadget/"
description: "XmVaCreateManagedPushButtonGadget – A PushButtonGadget widget convenience creation functions. \"XmVaCreateTogglePushButtonGadget\" \"XmVaCreateManagedPushButtonGadget\" \"creation functions\" \"XmVaCreatePushButtonGadget\""
---

<p><b>XmVaCreatePushButtonGadget</b>, <b>XmVaCreateManagedPushButtonGadget</b> – A PushButtonGadget widget convenience creation functions. &quot;XmVaCreateTogglePushButtonGadget&quot; &quot;XmVaCreateManagedPushButtonGadget&quot; &quot;creation functions&quot; &quot;XmVaCreatePushButtonGadget&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/PushBG.h&gt;
Widget XmVaCreatePushButtonGadget(
Widget parent,
String name,
...);
Widget XmVaCreateManagedPushButtonGadget(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreatePushButtonGadget</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreatePushButtonGadget</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of PushButtonGadget and its associated resources, see <b><a href="/docs/linux/man/3-xmpushbuttongadget/">XmPushButtonGadget</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the PushButtonGadget widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmpushbuttongadget/">XmPushButtonGadget</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatepushbuttongadget/">XmCreatePushButtonGadget</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
