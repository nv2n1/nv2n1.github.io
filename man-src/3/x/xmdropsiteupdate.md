---
title: "xmdropsiteupdate(3)"
name: "xmdropsiteupdate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdropsiteupdate/"
description: "XmDropSiteUpdate – A Drag and Drop function that sets resource values for a drop site \"XmDropSiteUpdate\" \"Drag and Drop functions\" \"XmDropSiteUpdate\""
---

<p><b>XmDropSiteUpdate</b> – A Drag and Drop function that sets resource values for a drop site &quot;XmDropSiteUpdate&quot; &quot;Drag and Drop functions&quot; &quot;XmDropSiteUpdate&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragDrop.h&gt;
void XmDropSiteUpdate(
Widget widget,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDropSiteUpdate</b> modifies drop site resources associated with the specified widget. This routine updates the drop site resources specified in the <i>arglist</i>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget registered as a drop site</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>)</dd>
</dl>
<p>For a complete definition of DropSite and its associated resources, see <b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsiteendupdate/">XmDropSiteEndUpdate</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsiteregister/">XmDropSiteRegister</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsitestartupdate/">XmDropSiteStartUpdate</a></b>(3), and <b><a href="/docs/linux/man/3-xmdropsiteunregister/">XmDropSiteUnregister</a></b>(3).</p>
