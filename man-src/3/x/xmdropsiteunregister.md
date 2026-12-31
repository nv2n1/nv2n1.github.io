---
title: "xmdropsiteunregister(3)"
name: "xmdropsiteunregister"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdropsiteunregister/"
description: "XmDropSiteUnregister – A Drag and Drop function that frees drop site information \"XmDropSiteUnregister\" \"Drag and Drop functions\" \"XmDropSiteUnregister\""
---

<p><b>XmDropSiteUnregister</b> – A Drag and Drop function that frees drop site information &quot;XmDropSiteUnregister&quot; &quot;Drag and Drop functions&quot; &quot;XmDropSiteUnregister&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragDrop.h&gt;
void XmDropSiteUnregister(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDropSiteUnregister</b> informs the toolkit that the specified widget is no longer a registered drop site. The function frees all associated drop site information.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget, registered as a drop site, that is to be unregistered</dd>
</dl>
<p>For a complete definition of DropSite and its associated resources, see <b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3) and <b><a href="/docs/linux/man/3-xmdropsiteregister/">XmDropSiteRegister</a></b>(3).</p>
