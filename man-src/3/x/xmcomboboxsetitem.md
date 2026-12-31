---
title: "xmcomboboxsetitem(3)"
name: "xmcomboboxsetitem"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcomboboxsetitem/"
description: "XmComboBoxSetItem – set an item in the XmComboBox list"
---

<p><b>XmComboBoxSetItem</b> – set an item in the XmComboBox list</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ComboBox.h&gt;
void XmComboBoxSetItem(
Widget w,
XmString item);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>XmComboBoxSetItem</b> function selects an item in the XmList of the given XmComboBox widget and makes it the first visible item in the list.</p>
<p>The <i>w</i> argument specifies the XmComboBox widget ID.</p>
<p>The <i>item</i> argument specifies the <b>XmString</b> for the item to be set in the XmComboBox. If the <i>item</i> is not found on the list, <b>XmComboBoxSetItem</b> notifies the user via the <b>XtWarning</b> function.</p> <h2>RETURN VALUE</h2>
<p>The <b>XmComboBoxSetItem</b> function returns no value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmcomboboxadditem/">XmComboBoxAddItem</a></b>(3), <b><a href="/docs/linux/man/3-xmcomboboxdeletepos/">XmComboBoxDeletePos</a></b>(3), <b><a href="/docs/linux/man/3-xmcomboboxselectitem/">XmComboBoxSelectItem</a></b>(3); <b><a href="/docs/linux/man/3-xtwarning/">XtWarning</a></b>(3). in the CAE Specification, Window Management: X Toolkit Intrinsics.</p>
