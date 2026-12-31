---
title: "xmaddtopostfromlist(3)"
name: "xmaddtopostfromlist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmaddtopostfromlist/"
description: "XmAddToPostFromList – a RowColumn function that makes a menu accessible from more than one widget \"XmAddToPostFromList\" \"RowColumn functions\" \"XmAddToPostFromList\""
---

<p><b>XmAddToPostFromList</b> – a RowColumn function that makes a menu accessible from more than one widget &quot;XmAddToPostFromList&quot; &quot;RowColumn functions&quot; &quot;XmAddToPostFromList&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
void XmAddToPostFromList(
Widget menu,
Widget post_from_widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmAddToPostFromList</b> makes a menu accessible from more than one widget. After a menu is once created, this function may be used to make that menu accessible from a second widget. The process may be repeated indefinitely. In other words, where an application would use <b>XmCreatePopupMenu</b> or <b>XmCreatePulldownMenu</b> or their equivalent to create a new menu identical to one that already exists, it can use this function to reuse that earlier menu.</p>
<p>If <i>menu</i> refers to a Popup menu, then the <i>post_from_widget</i> widget can now pop up the specified menu. The actual posting of the menu occurs as it always does, either through an event handler, or the automatic popup menu support (see the <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3) reference page).</p>
<p>If <i>menu</i> refers to a Pulldown menu, its ID is placed in the <b>XmNsubMenuId</b> resource of the specified <i>post_from_widget</i>. In this case, the <i>post_from_widget</i> widget must be either a CascadeButton or a CascadeButtonGadget.</p>
<p>Note that this function manipulates the internal structures themselves, not a copy of them.</p>
<dl> 
<dt><i>menu</i></dt> 
<dd>Specifies the ID of the RowColumn widget containing the menu (Popup or Pulldown) to be made accessible from the widget.</dd> 
<dt><i>post_from_widget</i></dt> 
<dd>Specifies the widget ID of the widget which will now be able to post the menu specified by <i>menu</i>.</dd>
</dl>
<p>For a complete definition of RowColumn and its associated resources, see <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmgetpostedfromwidget/">XmGetPostedFromWidget</a></b>(3), <b><a href="/docs/linux/man/3-xmremovefrompostfromlist/">XmRemoveFromPostFromList</a></b>(3), and <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p>
