---
title: "xmcontainercopy(3)"
name: "xmcontainercopy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcontainercopy/"
description: "XmContainerCopy – Container widget function to copy primary selection to the clipboard \"XmContainerCopy\" \"XmContainer\""
---

<p><b>XmContainerCopy</b> – Container widget function to copy primary selection to the clipboard &quot;XmContainerCopy&quot; &quot;XmContainer&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Container.h&gt;
Boolean XmContainerCopy(
Widget container,
Time timestamp);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmContainerCopy</b> copies the primary selected container items to the clipboard. This routine calls the <b>XmNconvertCallback</b> procedures, possibly multiple times, with the <i>selection</i> member of the <b>XmConvertCallbackStruct</b> set to <b>CLIPBOARD</b> and with the <i>parm</i> member set to <b>XmCOPY</b>.</p>
<dl> 
<dt><i>container</i></dt> 
<dd>Specifies the Container widget ID.</dd> 
<dt><i>timestamp</i></dt> 
<dd>Specifies the server time at which to modify the selection value.</dd>
</dl>
<p>For a complete definition of Container and its associated resources, see <b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3).</p> <h2>RETURN</h2>
<p>The function returns False in the following cases: if the primary selection is NULL, if the widget does not own the primary selection, or if the function is unable to gain ownership of the clipboard selection. Otherwise, it returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3).</p>
