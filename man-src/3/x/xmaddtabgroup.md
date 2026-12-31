---
title: "xmaddtabgroup(3)"
name: "xmaddtabgroup"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmaddtabgroup/"
description: "XmAddTabGroup – A function that adds a manager or a primitive widget to the list of tab groups \"XmAddTabGroup\" \"VendorShell functions\" \"XmAddTabGroup\" \"protocols\""
---

<p><b>XmAddTabGroup</b> – A function that adds a manager or a primitive widget to the list of tab groups &quot;XmAddTabGroup&quot; &quot;VendorShell functions&quot; &quot;XmAddTabGroup&quot; &quot;protocols&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmAddTabGroup(
Widget tab_group);</code></pre><h2>DESCRIPTION</h2>
<p>This function is obsolete and its behavior is replaced by setting <b>XmNnavigationType</b> to <b>XmEXCLUSIVE_TAB_GROUP</b>. When the keyboard is used to traverse through a widget hierarchy, primitive or manager widgets are grouped together into what are known as <b>tab groups</b>. Any manager or primitive widget can be a tab group. Within a tab group, move the focus to the next widget in the tab group by using the arrow keys. To move to another tab group, use <b>KNextField</b> or <b>KPrevField</b>.</p>
<p>Tab groups are ordinarily specified by the <b>XmNnavigationType</b> resource. <b>XmAddTabGroup</b> is called to control the order of traversal of tab groups. The widget specified by <i>tab_group</i> is appended to the list of tab groups to be traversed, and the widget's <b>XmNnavigationType</b> is set to <b>XmEXCLUSIVE_TAB_GROUP</b>.</p>
<dl> 
<dt><i>tab_group</i></dt> 
<dd>Specifies the manager or primitive widget ID</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmanager/">XmManager</a></b>(3), <b><a href="/docs/linux/man/3-xmgettabgroup/">XmGetTabGroup</a></b>(3), <b><a href="/docs/linux/man/3-xmprimitive/">XmPrimitive</a></b>(3), and <b><a href="/docs/linux/man/3-xmremovetabgroup/">XmRemoveTabGroup</a></b>(3).</p>
