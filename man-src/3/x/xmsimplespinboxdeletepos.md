---
title: "xmsimplespinboxdeletepos(3)"
name: "xmsimplespinboxdeletepos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmsimplespinboxdeletepos/"
description: "XmSimpleSpinBoxDeletePos – delete a XmSimpleSpinBox item"
---

<p><b>XmSimpleSpinBoxDeletePos</b> – delete a XmSimpleSpinBox item</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/SpinB.h&gt;
void XmSimpleSpinBoxDeletePos(
Widget w,
int pos);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>XmSimpleSpinBoxDeletePos</b> function deletes a specified item from a XmSimpleSpinBox widget.</p>
<p>The <i>w</i> argument specifies the widget ID.</p>
<p>The <i>pos</i> argument specifies the position of the item to be deleted. A value of 1 means the first item in the list; zero means the last item.</p> <h2>RETURN VALUE</h2>
<p>The <b>XmSimpleSpinBoxDeletePos</b> function returns no value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmsimplespinbox/">XmSimpleSpinBox</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-xmsimplespinboxadditem/">XmSimpleSpinBoxAddItem</a></b>(3), <b><a href="/docs/linux/man/3-xmsimplespinboxsetitem/">XmSimpleSpinBoxSetItem</a></b>(3).</p>
