---
title: "xmlistsetaddmode(3)"
name: "xmlistsetaddmode"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistsetaddmode/"
description: "XmListSetAddMode – A List function that sets add mode in the list \"XmListSetAddMode\" \"List functions\" \"XmListSetAddMode\""
---

<p><b>XmListSetAddMode</b> – A List function that sets add mode in the list &quot;XmListSetAddMode&quot; &quot;List functions&quot; &quot;XmListSetAddMode&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListSetAddMode(
Widget widget,
Boolean state);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListSetAddMode</b> allows applications control over Add Mode in the extended selection model. This function ensures that the mode it sets is compatible with the selection policy (<b>XmNselectionPolicy</b>) of the widget. For example, it cannot put the widget into add mode when the value of <b>XmNselectionPolicy</b> is <b>XmBROWSE_SELECT</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget</dd> 
<dt><i>state</i></dt> 
<dd>Specifies whether to activate or deactivate Add Mode. If <i>state</i> is True, Add Mode is activated. If <i>state</i> is False, Add Mode is deactivated.</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>
