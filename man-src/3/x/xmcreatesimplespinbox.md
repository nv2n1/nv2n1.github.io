---
title: "xmcreatesimplespinbox(3)"
name: "xmcreatesimplespinbox"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatesimplespinbox/"
description: "XmCreateSimpleSpinBox – the SimpleSpinBox widget creation function"
---

<p><b>XmCreateSimpleSpinBox</b> – the SimpleSpinBox widget creation function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/SSpinB.h&gt;
Widget XmCreateSimpleSpinBox(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>XmCreateSimpleSpinBox</b> function creates an instance of a SpinBox widget and returns the associated widget ID.</p>
<p>The <i>parent</i> argument specifies the parent widget ID.</p>
<p>The <i>name</i> argument specifies the name of the created widget.</p>
<p>The <i>arglist</i> argument specifies the argument list.</p>
<p>The <i>argcount</i> argument specifies the number of attribute/value pairs in the argument list.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the <b>XmCreateSimpleSpinBox</b> function returns the SimpleSpinBox widget ID.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmsimplespinbox/">XmSimpleSpinBox</a></b>(3).</p>
