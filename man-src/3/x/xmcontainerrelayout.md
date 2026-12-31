---
title: "xmcontainerrelayout(3)"
name: "xmcontainerrelayout"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcontainerrelayout/"
description: "XmContainerRelayout – Container widget relayout function \"XmContainerRelayout\" \"XmContainer\""
---

<p><b>XmContainerRelayout</b> – Container widget relayout function &quot;XmContainerRelayout&quot; &quot;XmContainer&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Container.h&gt;
void XmContainerRelayout(
Widget container);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmContainerRelayout</b> forces a layout of all items in the Container using the <b>XmNpositionIndex</b> and <b>XmNentryParent</b> constraint resources associated with each item.</p>
<dl> 
<dt><i>container</i></dt> 
<dd>Specifies the Container widget ID.</dd>
</dl>
<p>For a complete definition of Container and its associated resources, see <b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3).</p>
