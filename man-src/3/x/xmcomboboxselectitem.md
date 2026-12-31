---
title: "xmcomboboxselectitem(3)"
name: "xmcomboboxselectitem"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcomboboxselectitem/"
description: "XmComboBoxSelectItem – select a XmComboBox item"
---

<p><b>XmComboBoxSelectItem</b> – select a XmComboBox item</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ComboBox.h&gt;
void XmComboBoxSelectItem(
Widget w,
XmString item);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>XmComboBoxSelectItem</b> function selects an item in the XmList of the XmComboBox widget.</p>
<p>The <i>w</i> argument specifies the XmComboBox widget ID.</p>
<p>The <i>item</i> argument specifies the <b>XmString</b> of the item to be selected. If the <i>item</i> is not found on the list, <b>XmComboBoxSelectItem</b> notifies the user via the <b>XtWarning</b> function.</p> <h2>RETURN VALUE</h2>
<p>The <b>XmComboBoxSelectItem</b> function returns no value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmcomboboxadditem/">XmComboBoxAddItem</a></b>(3), <b><a href="/docs/linux/man/3-xmcomboboxdeletepos/">XmComboBoxDeletePos</a></b>(3), <b><a href="/docs/linux/man/3-xmcomboboxsetitem/">XmComboBoxSetItem</a></b>(3); <b><a href="/docs/linux/man/3-xtwarning/">XtWarning</a></b>(3). in the CAE Specification, Window Management: X Toolkit Intrinsics.</p>
