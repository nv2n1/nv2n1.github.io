---
title: "xmoptionlabelgadget(3)"
name: "xmoptionlabelgadget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmoptionlabelgadget/"
description: "XmOptionLabelGadget – A RowColumn function that obtains the widget ID for the LabelGadget in an OptionMenu \"XmOptionLabelGadget\" \"RowColumn functions\" \"XmOptionLabelGadget\""
---

<p><b>XmOptionLabelGadget</b> – A RowColumn function that obtains the widget ID for the LabelGadget in an OptionMenu &quot;XmOptionLabelGadget&quot; &quot;RowColumn functions&quot; &quot;XmOptionLabelGadget&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
Widget XmOptionLabelGadget(
Widget option_menu);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmOptionLabelGadget</b> provides the application with the means for obtaining the widget ID for the internally created LabelGadget. Once the application has obtained the widget ID, it can adjust the visuals for the LabelGadget, if desired.</p>
<dl> 
<dt><i>option_menu</i></dt> 
<dd>Specifies the OptionMenu widget ID</dd>
</dl>
<p>When an application creates an instance of the OptionMenu widget, the widget creates two internal gadgets. One is a LabelGadget that is used to display RowColumn's <b>XmNlabelString</b> resource. The other is a CascadeButtonGadget that displays the current selection and provides the means for posting the OptionMenu's submenu.</p>
<p>The user can specify resources in a resource file for the automatically created widgets and gadgets of an OptionMenu. The following list identifies the names of these widgets (or gadgets) and the associated OptionMenu areas.</p>
<dl> 
<dt>Option Menu Label Gadget</dt> 
<dd><b>OptionLabel</b></dd> 
<dt>Option Menu Cascade Button</dt> 
<dd><b>OptionButton</b></dd>
</dl>
<p>For a complete definition of RowColumn and its associated resources, see <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the widget ID for the internal label.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcreateoptionmenu/">XmCreateOptionMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmlabelgadget/">XmLabelGadget</a></b>(3), <b><a href="/docs/linux/man/3-xmoptionbuttongadget/">XmOptionButtonGadget</a></b>(3), and <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p>
