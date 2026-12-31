---
title: "xmremovetabgroup(3)"
name: "xmremovetabgroup"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmremovetabgroup/"
description: "XmRemoveTabGroup – A function that removes a tab group \"XmRemoveTabGroup\""
---

<p><b>XmRemoveTabGroup</b> – A function that removes a tab group &quot;XmRemoveTabGroup&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmRemoveTabGroup(
Widget tab_group);</code></pre><h2>DESCRIPTION</h2>
<p>This function is obsolete and its behavior is replaced by setting <b>XmNnavigationType</b> to <b>XmNONE</b>. <b>XmRemoveTabGroup</b> removes a widget from the list of tab groups associated with a particular widget hierarchy and sets the widget's <b>XmNnavigationType</b> to <b>XmNONE</b>.</p>
<dl> 
<dt><i>tab_group</i></dt> 
<dd>Specifies the widget ID</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmaddtabgroup/">XmAddTabGroup</a></b>(3), <b><a href="/docs/linux/man/3-xmmanager/">XmManager</a></b>(3), and <b><a href="/docs/linux/man/3-xmprimitive/">XmPrimitive</a></b>(3).</p>
