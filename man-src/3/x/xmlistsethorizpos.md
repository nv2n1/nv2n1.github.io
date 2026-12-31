---
title: "xmlistsethorizpos(3)"
name: "xmlistsethorizpos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistsethorizpos/"
description: "XmListSetHorizPos – A List function that scrolls to the specified position in the list \"XmListSetHorizPos\" \"List functions\" \"XmListSetHorizPos\""
---

<p><b>XmListSetHorizPos</b> – A List function that scrolls to the specified position in the list &quot;XmListSetHorizPos&quot; &quot;List functions&quot; &quot;XmListSetHorizPos&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListSetHorizPos(
Widget widget,
int position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListSetHorizPos</b> sets the <b>XmNvalue</b> resource of the horizontal ScrollBar to the specified position and updates the visible portion of the list with the new value if the List widget's <b>XmNlistSizePolicy</b> is set to <b>XmCONSTANT</b> or <b>XmRESIZE_IF_POSSIBLE</b> and the horizontal ScrollBar is currently visible. This is equivalent to moving the horizontal ScrollBar to the specified position.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the horizontal position</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>
