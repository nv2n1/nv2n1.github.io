---
title: "xmcontainerpaste(3)"
name: "xmcontainerpaste"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcontainerpaste/"
description: "XmContainerPaste – Container widget function to insert items from the clipboard \"XmContainerPaste\" \"XmContainer\""
---

<p><b>XmContainerPaste</b> – Container widget function to insert items from the clipboard &quot;XmContainerPaste&quot; &quot;XmContainer&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Container.h&gt;
Boolean XmContainerPaste(
Widget container);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmContainerPaste</b> requests data transfer from the clipboard selection to the Container. This routine calls the widget's <b>XmNdestinationCallback</b> procedures with the <i>selection</i> member of the <b>XmDestinationCallbackStruct</b> set to <b>CLIPBOARD</b> and with the <i>operation</i> member set to <b>XmCOPY</b>. The Container widget itself performs no transfers; the <b>XmNdestinationCallback</b> procedures are responsible for inserting the clipboard selection and for taking any related actions.</p>
<dl> 
<dt><i>container</i></dt> 
<dd>Specifies the Container widget ID.</dd>
</dl>
<p>For a complete definition of Container and its associated resources, see <b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3).</p> <h2>RETURN</h2>
<p>The function returns False if no data transfer takes place. Otherwise, it returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3).</p>
