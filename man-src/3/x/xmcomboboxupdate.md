---
title: "xmcomboboxupdate(3)"
name: "xmcomboboxupdate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcomboboxupdate/"
description: "XmComboBoxUpdate – A ComboBox function that resynchronizes data"
---

<p><b>XmComboBoxUpdate</b> – A ComboBox function that resynchronizes data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ComboBox.h&gt;
void XmComboBoxUpdate(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmComboBoxUpdate</b> resynchronizes the internal data structures of a specified ComboBox widget. This function is useful when an application manipulates ComboBox's child widgets, possibly changing data structures. For example, you might want to use the <b>XmComboBoxUpdate</b> function after a ComboBox List child selection has been changed without notification.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ComboBox widget ID.</dd>
</dl> <h2>RELATED INFORMATION</h2>
<p><b><a href="/docs/linux/man/3-xmcombobox/">XmComboBox</a></b>(3).</p>
