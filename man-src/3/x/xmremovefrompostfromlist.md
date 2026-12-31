---
title: "xmremovefrompostfromlist(3)"
name: "xmremovefrompostfromlist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmremovefrompostfromlist/"
description: "XmRemoveFromPostFromList – a RowColumn function that disables a menu for a particular widget \"XmRemoveFromPostFromList\" \"RowColumn functions\" \"XmRemoveFromPostFromList\""
---

<p><b>XmRemoveFromPostFromList</b> – a RowColumn function that disables a menu for a particular widget &quot;XmRemoveFromPostFromList&quot; &quot;RowColumn functions&quot; &quot;XmRemoveFromPostFromList&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
void XmRemoveFromPostFromList(
Widget menu,
Widget post_from_widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRemoveFromPostFromList</b> makes a Popup or Pulldown menu no longer accessible from a widget. This function does not destroy a menu, or deallocate the memory associated with it. It simply removes the widget from the menu's list of widgets permitted to post that menu.</p>
<p>If the <i>menu</i> argument refers to a Popup menu, the event handlers are removed from the <i>post_from_widget</i> widget. If the argument refers to a Pulldown menu, its ID is removed from the <b>XmNsubMenuId</b> of the specified <i>post_from_widget</i>. Also, if the menu is a Pulldown menu, the <i>post_from_widget</i> widget must be either a CascadeButton or a CascadeButtonGadget.</p>
<dl> 
<dt><i>menu</i></dt> 
<dd>Specifies the widget ID of a the Popup or Pulldown menu to be made inaccessible from the <i>post_from_widget</i> widget.</dd> 
<dt><i>post_from_widget</i></dt> 
<dd>Specifies the widget ID of the widget which can no longer post the menu referred to by the <i>menu</i> argument..</dd>
</dl>
<p>For a complete definition of RowColumn and its associated resources, see <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmaddtopostfromlist/">XmAddToPostFromList</a></b>(3), <b><a href="/docs/linux/man/3-xmgetpostedfromwidget/">XmGetPostedFromWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p>
