---
title: "xmcontainercut(3)"
name: "xmcontainercut"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcontainercut/"
description: "XmContainerCut – Container widget function to move items to the clipboard \"XmContainerCut\" \"XmContainer\""
---

<p><b>XmContainerCut</b> – Container widget function to move items to the clipboard &quot;XmContainerCut&quot; &quot;XmContainer&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Container.h&gt;
Boolean XmContainerCut(
Widget container,
Time timestamp);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmContainerCut</b> cuts the primary selected items to the clipboard. This routine calls the <b>XmNconvertCallback</b> procedures, possibly multiple times, with the <i>selection</i> member of the <b>XmConvertCallbackStruct</b> set to <b>CLIPBOARD</b> and with the <i>parm</i> member set to <b>XmMOVE</b>. If the transfer is successful, this routine then calls the <b>XmNconvertCallback</b> procedures for the <b>CLIPBOARD</b> selection and the <b>DELETE</b> target.</p>
<dl> 
<dt><i>container</i></dt> 
<dd>Specifies the Container widget ID.</dd> 
<dt><i>timestamp</i></dt> 
<dd>Specifies the server time at which to modify the selection value.</dd>
</dl>
<p>For a complete definition of Container and its associated resources, see <b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3).</p> <h2>RETURN</h2>
<p>The function returns False in the following cases: if the primary selection is NULL, if the widget does not own the primary selection, or if the function is unable to gain ownership of the clipboard selection. Otherwise, it returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3).</p>
