---
title: "xmoptionbuttongadget(3)"
name: "xmoptionbuttongadget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmoptionbuttongadget/"
description: "XmOptionButtonGadget – A RowColumn function that obtains the widget ID for the CascadeButtonGadget in an OptionMenu \"XmOptionButtonGadget\" \"RowColumn functions\" \"XmOptionButtonGadget\""
---

<p><b>XmOptionButtonGadget</b> – A RowColumn function that obtains the widget ID for the CascadeButtonGadget in an OptionMenu &quot;XmOptionButtonGadget&quot; &quot;RowColumn functions&quot; &quot;XmOptionButtonGadget&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
Widget XmOptionButtonGadget(
Widget option_menu);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmOptionButtonGadget</b> provides the application with the means for obtaining the widget ID for the internally created CascadeButtonGadget. Once the application has obtained the widget ID, it can adjust the visuals for the CascadeButtonGadget, if desired.</p>
<p>When an application creates an instance of the OptionMenu widget, the widget creates two internal gadgets. One is a LabelGadget that is used to display RowColumn's <b>XmNlabelString</b> resource. The other is a CascadeButtonGadget that displays the current selection and provides the means for posting the OptionMenu's submenu.</p>
<p>The user can specify resources in a resource file for the automatically created widgets and gadgets of an OptionMenu. The following list identifies the names of these widgets (or gadgets) and the associated OptionMenu areas.</p>
<dl> 
<dt>Option Menu Label Gadget</dt> 
<dd><b>OptionLabel</b></dd> 
<dt>Option Menu Cascade Button</dt> 
<dd><b>OptionButton</b></dd> 
<dt><i>option_menu</i></dt> 
<dd>Specifies the OptionMenu widget ID</dd>
</dl>
<p>For a complete definition of RowColumn and its associated resources, see <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the widget ID for the internal button.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcreateoptionmenu/">XmCreateOptionMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmcascadebuttongadget/">XmCascadeButtonGadget</a></b>(3), <b><a href="/docs/linux/man/3-xmoptionlabelgadget/">XmOptionLabelGadget</a></b>(3), and <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p>
