---
title: "xmcomboboxadditem(3)"
name: "xmcomboboxadditem"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcomboboxadditem/"
description: "XmComboBoxAddItem – add an item to the ComboBox widget"
---

<p><b>XmComboBoxAddItem</b> – add an item to the ComboBox widget</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ComboBox.h&gt;
void XmComboBoxAddItem(
Widget w,
XmString item,
int pos,
Boolean unique);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>XmComboBoxAddItem</b> function adds the given item to the XmComboBox at the given position.</p>
<p>The <i>w</i> argument specifies the XmComboBox widget ID.</p>
<p>The <i>item</i> argument specifies the <b>XmString</b> for the new item.</p>
<p>The <i>pos</i> argument specifies the position of the new item.</p>
<p>The <i>unique</i> argument specifies if this item should duplicate an identical item or not.</p> <h2>RETURN VALUE</h2>
<p>The <b>XmComboBoxAddItem</b> function returns no value.</p> <h2>APPLICATION USAGE</h2>
<p>The functions <b>XmComboBoxAddItem</b> and <b>XmComboBoxDeletePos</b> have different naming conventions (Item versus Pos) because of the objects they are manipulating. The Item is a string to be added, the Pos is a numeric position number.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmcomboboxdeletepos/">XmComboBoxDeletePos</a></b>(3), <b><a href="/docs/linux/man/3-xmcomboboxsetitem/">XmComboBoxSetItem</a></b>(3), <b><a href="/docs/linux/man/3-xmcomboboxselectitem/">XmComboBoxSelectItem</a></b>(3).</p>
