---
title: "xmlistupdateselectedlist(3)"
name: "xmlistupdateselectedlist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlistupdateselectedlist/"
description: "XmListUpdateSelectedList – A List function that updates the XmNselectedItems resource \"XmListUpdateSelectedList\" \"List functions\" \"XmListUpdateSelectedList\""
---

<p><b>XmListUpdateSelectedList</b> – A List function that updates the XmNselectedItems resource &quot;XmListUpdateSelectedList&quot; &quot;List functions&quot; &quot;XmListUpdateSelectedList&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
void XmListUpdateSelectedList(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmListUpdateSelectedList</b> frees the contents of the current <b>XmNselectedItems</b> list. The routine traverses the <b>XmNitems</b> list and adds each currently selected item to the <b>XmNselectedItems</b> list. For each selected item, there is a corresponding entry in the updated <b>XmNselectedItems</b> list.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the List widget to update</dd>
</dl>
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>
