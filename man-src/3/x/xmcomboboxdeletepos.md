---
title: "xmcomboboxdeletepos(3)"
name: "xmcomboboxdeletepos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcomboboxdeletepos/"
description: "XmComboBoxDeletePos – Delete a XmComboBox item"
---

<p><b>XmComboBoxDeletePos</b> – Delete a XmComboBox item</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ComboBox.h&gt;
void XmComboBoxDeletePos(
Widget w,
int pos);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>XmComboBoxDeletePos</b> function deletes a specified item from a XmComboBox widget.</p>
<p>The <i>w</i> argument specifies the XmComboBox widget ID.</p>
<p>The <i>pos</i> argument specifies the position of the item to be deleted.</p> <h2>RETURN VALUE</h2>
<p>The <b>XmComboBoxDeletePos</b> function returns no value.</p> <h2>APPLICATION USAGE</h2>
<p>The functions <b>XmComboBoxAddItem</b> and <b>XmComboBoxDeletePos</b> have different naming conventions (Item versus Pos) because of the objects they are manipulating. The Item is a string to be added, the Pos is a numeric position number.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmcomboboxadditem/">XmComboBoxAddItem</a></b>(3), <b><a href="/docs/linux/man/3-xmcomboboxsetitem/">XmComboBoxSetItem</a></b>(3), <b><a href="/docs/linux/man/3-xmcomboboxselectitem/">XmComboBoxSelectItem</a></b>(3).</p>
