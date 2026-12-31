---
title: "xmsimplespinboxadditem(3)"
name: "xmsimplespinboxadditem"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmsimplespinboxadditem/"
description: "XmSimpleSpinBoxAddItem – add an item to the XmSimpleSpinBox"
---

<p><b>XmSimpleSpinBoxAddItem</b> – add an item to the XmSimpleSpinBox</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/SSpinB.h&gt;
void XmSimpleSpinBoxAddItem(
Widget w,
XmString item,
int pos);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>XmSimpleSpinBoxAddItem</b> function adds the given item to the XmSimpleSpinBox at the given position.</p>
<p>The <i>w</i> argument specifies the widget ID.</p>
<p>The <i>item</i> argument specifies the <b>XmString</b> for the new item.</p>
<p>The <i>pos</i> argument specifies the position of the new item.</p> <h2>RETURN VALUE</h2>
<p>The <b>XmSimpleSpinBoxAddItem</b> function returns no value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmsimplespinbox/">XmSimpleSpinBox</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-xmsimplespinboxdeletepos/">XmSimpleSpinBoxDeletePos</a></b>(3), <b><a href="/docs/linux/man/3-xmsimplespinboxsetitem/">XmSimpleSpinBoxSetItem</a></b>(3).</p>
