---
title: "xmcontainercopylink(3)"
name: "xmcontainercopylink"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcontainercopylink/"
description: "XmContainerCopyLink – Container widget function to copy links to the clipboard \"XmContainerCopyLink\" \"XmContainer\""
---

<p><b>XmContainerCopyLink</b> – Container widget function to copy links to the clipboard &quot;XmContainerCopyLink&quot; &quot;XmContainer&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Container.h&gt;
Boolean XmContainerCopyLink(
Widget container,
Time timestamp);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmContainerCopyLink</b> copies links to the primary selected items to the clipboard. This routine calls the <b>XmNconvertCallback</b> procedures, possibly multiple times, with the <i>selection</i> member of the <b>XmConvertCallbackStruct</b> set to <b>CLIPBOARD</b> and with the <i>parm</i> member set to <b>XmLINK</b>. The Container widget itself does not copy any links; <b>XmNconvertCallback</b> procedures are responsible for copying the link to the clipboard and for taking any related actions.</p>
<dl> 
<dt><i>container</i></dt> 
<dd>Specifies the Container widget ID.</dd> 
<dt><i>timestamp</i></dt> 
<dd>Specifies the server time at which to modify the selection value.</dd>
</dl>
<p>For a complete definition of Container and its associated resources, see <b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3).</p> <h2>RETURN</h2>
<p>The function returns False in the following cases: if the primary selection is NULL, if the widget does not own the primary selection, or if the function is unable to gain ownership of the clipboard selection. Otherwise, it returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3).</p>
