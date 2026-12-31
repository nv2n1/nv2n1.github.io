---
title: "xmsimplespinboxsetitem(3)"
name: "xmsimplespinboxsetitem"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmsimplespinboxsetitem/"
description: "XmSimpleSpinBoxSetItem – set an item in the XmSimpleSpinBox list"
---

<p><b>XmSimpleSpinBoxSetItem</b> – set an item in the XmSimpleSpinBox list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/SpinB.h&gt;
void XmSimpleSpinBoxSetItem(
Widget w,
XmString item);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>XmSimpleSpinBoxSetItem</b> function selects an item in the list of the given XmSimpleSpinBox widget and makes it the current value.</p>
<p>The <i>w</i> argument specifies the widget ID.</p>
<p>The <i>item</i> argument specifies the <b>XmString</b> for the item to be set in the XmSimpleSpinBox. If the <i>item</i> is not found on the list, <b>XmSimpleSpinBoxSetItem</b> notifies the user via the <b>XtWarning</b> function.</p> <h2>RETURN VALUE</h2>
<p>The <b>XmSimpleSpinBoxSetItem</b> function returns no value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmsimplespinbox/">XmSimpleSpinBox</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-xmsimplespinboxadditem/">XmSimpleSpinBoxAddItem</a></b>(3), <b><a href="/docs/linux/man/3-xmsimplespinboxdeletepos/">XmSimpleSpinBoxDeletePos</a></b>(3); <b><a href="/docs/linux/man/3-xtwarning/">XtWarning</a></b>(3). in the CAE Specification, Window Management: X Toolkit Intrinsics.</p>
